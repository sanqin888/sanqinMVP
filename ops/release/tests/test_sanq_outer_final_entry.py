"""P4 final entry synthetic regressions; no production SSH, Docker or timer writes."""
import copy
import datetime as dt
import hashlib
import hmac
import json
import os
from pathlib import Path
import queue
import sys
import tempfile
import threading
import time
import unittest
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import sanq_outer_launch as launch
import sanq_outer_session_cli as cli
import sanq_outer_timer_exit as timer
import sanq_outer_history as history
import sanq_outer_live_authority as auth
import sanq_outer_perimeter as outer
import sanq_outer_bound_entry as entry
import sanq_outer_public_exchange as exchange
import sanq_outer_clover_generation as clover
import sanq_outer_nginx_drain as drain
import test_sanq_outer_bound_entry as bound_fixture
from test_sanq_outer_perimeter import Host
from test_sanq_outer_live_admission import SyntheticVerifier, stamp
from test_sanq_outer_live_mutations import FakeLocks
from test_sanq_outer_nginx_http_evidence import snapshot as nginx_snapshot, public_raw


class FinalEntryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_source_complete_pins_before_import_and_reject_drift(self):
        root = self.root/"source"
        root.mkdir(mode=0o700)
        pins = {}
        for name in launch.SOURCE_PATHS:
            path = root/name
            for parent in reversed(path.parents):
                if root in parent.parents and not parent.exists():
                    parent.mkdir(mode=0o700)
            raw = ("marker = "+repr(name)+"\n").encode()
            path.write_bytes(raw)
            path.chmod(0o600)
            pins[name] = launch.sha(raw)
        loader = launch.SourceLoader(root,os.geteuid(),pins)
        self.assertIsNone(loader.find_spec("not_a_reviewed_module"))
        self.assertEqual(loader.sources["sanq_outer_session_cli"][1],
                         (root/"ops/release/sanq_outer_session_cli.py").read_bytes())
        extra = root/"ops/release/unknown.py"
        extra.write_text("raise Exception('never load')")
        with self.assertRaises(launch.LaunchRejected):
            loader.check()
        extra.unlink()
        (root/launch.SOURCE_PATHS[0]).write_text("changed")
        with self.assertRaises(launch.LaunchRejected):
            loader.check()

    def test_vm_supervisor_disconnect_terminates_owned_group(self):
        with patch.object(launch.os,"fork",return_value=4321), patch.object(
                launch.os,"waitpid",side_effect=[(0,0),(4321,1)]), patch.object(
                launch.select,"poll") as poll, patch.object(launch,"_budget"), patch.object(
                launch.signal,"setitimer"), patch.object(launch,"_kill_group") as kill:
            poll.return_value.poll.return_value = [(0,launch.select.POLLHUP)]
            with self.assertRaisesRegex(launch.LaunchRejected,"disconnected"):
                launch.supervise_vm(lambda:None,time.monotonic()+15)
            kill.assert_called_once_with(4321)

    def test_historical_archive_requires_current_exact_bytes_and_inventory(self):
        root = self.root/"archive"
        root.mkdir(mode=0o700)
        raw = b"synthetic historical original"
        leaf = root/"intent.json"
        leaf.write_bytes(raw)
        leaf.chmod(0o600)
        fd = os.open(root,os.O_RDONLY|os.O_DIRECTORY)
        self.addCleanup(os.close,fd)
        # Never request root on CI. The unprivileged case must also reject.
        with patch.object(history,"FAILED_TRANSACTION",{"intent.json":outer.digest(raw)}):
            if os.geteuid() == 0:
                self.assertEqual(history.record_inventory_fd(fd)["intent.json"]["sha256"],outer.digest(raw))
            leaf.write_bytes(b"different")
            with self.assertRaises(outer.PerimeterRejected):
                history.record_inventory_fd(fd)

    def test_manifest_requires_exact_keys_and_all_source_pins(self):
        cfg = {"kind":"sanq-r4-perimeter-entry-v1","sourceCommit":"1"*40,
               "sourceFiles":{p:"2"*64 for p in launch.SOURCE_PATHS},
               "scopeSha256":"3"*64,"candidateSha256":{"api":"4"*64,"web":"5"*64},
               "sshHostKeySha256":"6"*64,"targetHost":"example.invalid",
               "operatorAllowedSignersSha256":"7"*64,"vmAllowedSignersSha256":"8"*64}
        self.assertEqual(launch.config_value(launch.canonical(cfg)),cfg)
        for bad in (dict(cfg,sourceFiles={}),dict(cfg,allowLive=True),
                    dict(cfg,vmAllowedSignersSha256=cfg["operatorAllowedSignersSha256"])):
            with self.assertRaises(launch.LaunchRejected):
                launch.config_value(launch.canonical(bad))

    def test_fixed_ssh_and_closed_live_gate(self):
        self.assertIn("sudo -k -S -p SANQ_R4_SUDO_PASSWORD:",cli.REMOTE)
        self.assertNotIn("sudo -n",cli.REMOTE)
        self.assertNotIn("-c ",cli.REMOTE)
        self.assertFalse(cli.writer.live_mutation_enabled(None))

    def test_wire_session_replay_is_rejected(self):
        a,b = os.pipe()
        c,d = os.pipe()
        for fd in (a,b,c,d):
            self.addCleanup(os.close,fd)
        verifier = SyntheticVerifier()
        sign = lambda role:lambda raw:hmac.new(verifier.keys[role],raw,hashlib.sha256).digest()
        common = {"scopeSha256":"1"*64,"configSha256":"2"*64,"phase":"preflight",
                  "vmNonce":"3"*24,"sessionNonce":"4"*24}
        mac = cli.Wire(exchange.PipeFrames(a,d),verifier,sign("mac"),common,
                       time.monotonic()+5,lambda:None,"mac")
        vm = cli.Wire(exchange.PipeFrames(c,b),verifier,sign("vm"),common,
                      time.monotonic()+5,lambda:None,"vm")
        mac.send("request",{})
        self.assertEqual(vm.receive("request"),{})
        vm.send("hello",{"liveMutationEnabled":False})
        self.assertEqual(mac.receive("hello"),{"liveMutationEnabled":False})
        vm.common = dict(common,vmNonce="5"*24)
        vm.send("hello",{"liveMutationEnabled":False})
        with self.assertRaises(outer.PerimeterRejected):
            mac.receive("hello")

    def test_full_budget_cannot_be_extended_by_a_later_grant(self):
        w = cli.Wire(None,None,None,{},time.monotonic()+1700,lambda:None,"mac")
        grant = SimpleNamespace(action="isolate",expires_utc=stamp(
                                 dt.datetime.now(dt.timezone.utc)+dt.timedelta(minutes=29)))
        with patch.object(cli.signal,"getitimer",return_value=(10,0)), patch.object(
                cli.signal,"setitimer") as alarm:
            with self.assertRaisesRegex(outer.PerimeterRejected,"budget"):
                w.bind_grant(grant)
            alarm.assert_not_called()

    def test_independent_signed_originals_are_create_only_and_config_bound(self):
        root = self.root/"bundle"
        a = auth.SignedOriginal(b"mac",b"sig")
        b = auth.SignedOriginal(b"vm",b"sig")
        cli._save_bundle(root,a,b,b"evidence","1"*64)
        self.assertEqual(cli._bundle(root,"1"*64),(a,b,b"evidence"))
        with self.assertRaises(outer.PerimeterRejected):
            cli._bundle(root,"2"*64)
        with self.assertRaises(FileExistsError):
            cli._save_bundle(root,a,b,b"evidence","1"*64)

    def clocks(self):
        before = {"policies":{t:{"Persistent":"yes"} for t in timer.TIMERS},
                  "timers":{t:{"LoadState":"loaded","ActiveState":"inactive","SubState":"dead",
                               "LastTriggerUSec":"old","NextElapseUSecRealtime":"n/a",
                               "NextElapseUSecMonotonic":"n/a"} for t in timer.TIMERS},
                  "services":{s:{"LoadState":"loaded","ActiveState":"inactive","SubState":"dead",
                                  "NeedDaemonReload":"no","ExecMainCode":"1","ExecMainStatus":"0",
                                  "Result":"success","MainPID":"0","ControlPID":"0",
                                  "ExecMainStartTimestamp":"old-start","ExecMainExitTimestamp":"old-end"}
                              for s in timer.SERVICES},"queued":[]}
        after = copy.deepcopy(before)
        for t in timer.TIMERS:
            after["timers"][t].update(ActiveState="active",SubState="waiting",NextElapseUSecRealtime="next")
        return before,after

    def test_timer_catchup_needs_corresponding_execution_not_just_waiting(self):
        before,after = self.clocks()
        self.assertEqual(set(timer.compare(before,after).values()),{"NO_NEW_TRIGGER_OBSERVED"})
        t,s = timer.TIMERS[0],timer.SERVICES[0]
        after["timers"][t]["LastTriggerUSec"] = "new"
        self.assertIsNone(timer.compare(before,after))
        after["services"][s].update(ExecMainStartTimestamp="new-start",ExecMainExitTimestamp="new-end")
        self.assertEqual(timer.compare(before,after)[t],"CATCH_UP_EXECUTION_OBSERVED")
        after["queued"] = [s]
        self.assertIsNone(timer.compare(before,after))
        after["queued"] = []
        after["services"][s]["Result"] = "exit-code"
        with self.assertRaises(outer.PerimeterRejected):
            timer.compare(before,after)

    def test_timer_requires_stable_idle_readback_and_never_starts_unit(self):
        before,after = self.clocks()
        now = [0]
        with patch.object(timer,"snapshot",return_value=after), patch.object(
                timer.time,"monotonic",side_effect=lambda:now[0]), patch.object(
                timer.time,"sleep",side_effect=lambda sec:now.__setitem__(0,now[0]+sec)):
            result = timer.wait_catch_up(before,10,lambda:None)
        self.assertTrue(result["stableIdle"])
        self.assertGreaterEqual(now[0],5)
        self.assertFalse(result["canExecute"])

    def test_isolation_grant_ends_at_earliest_original_expiry(self):
        fixture = bound_fixture.BoundEntryTests("test_original_projection_binds_existing_roles_cert_and_deferred_status")
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        m = json.loads(fixture.mac.raw)
        m["expiresUtc"] = stamp(fixture.now+dt.timedelta(minutes=10))
        mac = fixture.signer.sign("mac",m)
        v = dict(json.loads(fixture.vm.raw),macIntentSha256=outer.digest(mac.raw))
        vm = fixture.signer.sign("vm",v)
        a = dict(json.loads(fixture.approval.raw),macIntentSha256=outer.digest(mac.raw),
                 vmWitnessSha256=outer.digest(vm.raw))
        approval = fixture.signer.sign("approval",a)
        grant = auth.bind_signed_round(fixture.scope,mac,vm,approval,fixture.signer,
                 expected_ssh_host_key_sha256=fixture.ssh,expected_vm_instance_id="Sanq-AWS")
        self.assertEqual(grant.expires_utc,m["expiresUtc"])


class CombinedPerimeterTests(unittest.TestCase):
    """Actual P2 journal + P4-A companion + P4-B drain + signed P4-C pipe.
    Host operations, process observations and HTTP results are synthetic.
    """
    def test_isolate_exit_and_fresh_public_exchange(self):
        f = bound_fixture.BoundEntryTests("test_original_projection_binds_existing_roles_cert_and_deferred_status")
        f.setUp()
        self.addCleanup(f.doCleanups)
        scope,locks = f.scope,FakeLocks()
        raw = {"api":b"api maintenance","web":b"web maintenance"}
        candidates = {r:outer.digest(v) for r,v in raw.items()}
        vm = f.signer.sign("vm",dict(json.loads(f.vm.raw),candidateSha256=candidates))
        def approve(action,review=None):
            a = dict(json.loads(f.approval.raw),vmWitnessSha256=outer.digest(vm.raw),
                     candidateSha256=candidates,action=action,
                     nonce="a"*24 if action=="isolate" else "d"*24,
                     reviewSha256=None if review is None else outer.digest(outer.canonical(review)))
            approval = f.signer.sign("approval",a)
            grant,_ = entry.bind_originals(scope,f.raw,f.evidence,f.mac,vm,approval,f.signer,
                                           ssh_pin=f.ssh,review=review)
            path = f.root/("admission-"+grant.nonce)
            auth.persist_admission(scope,grant,path)
            return grant,path
        round_root = f.root/"round"
        stopped = json.loads(f.clover)
        stopped["State"].update(Running=False,Status="exited",Pid=0,
                                FinishedAt=stamp(f.now).replace("Z",".000000100Z"))
        restarted = copy.deepcopy(stopped)
        restarted["State"].update(Running=True,Status="running",Pid=201,
                                  StartedAt=stamp(f.now).replace("Z",".000000101Z"))
        stopped_raw,restarted_raw = outer.canonical(stopped),outer.canonical(restarted)
        host = Host(scope)
        receipts = {}
        def bind_host(grant,admission,action_root):
            generation = clover.CloverGeneration(scope,f.original.pins,grant,locks,admission,action_root)
            effective = scope.maintenance_effective_sha256 if grant.action=="isolate" else scope.original_effective_sha256
            worker = drain.WorkerDrain(scope,grant,f.original.pins,object(),action_root,lambda:None,lambda:effective)
            before,after = nginx_snapshot(),nginx_snapshot(21,201)
            def reload():
                with patch.object(worker,"_snapshot",return_value=before):
                    worker.prepare()
                worker.reload_returned()
                Host.nginx_reload(host)
            def worker_drain():
                with patch.object(worker,"_snapshot",return_value=after), patch.object(
                        drain,"_read_proc",side_effect=FileNotFoundError):
                    self.assertTrue(worker.wait())
                    self.assertTrue(worker.current())
                Host.verify_worker_drain(host)
            def stop(identity):
                generation.record_before(f.clover)
                generation.record_stopped(stopped_raw)
                Host.stop_clover(host,identity)
            def start(identity):
                generation.prepare_start(stopped_raw)
                generation.record_restarted(restarted_raw)
                Host.start_clover(host,identity)
            def public():
                vm_channel,mac_channel = f.channels()
                vm_peer = exchange.VMExchange(scope,grant,vm_channel,f.signer,
                                              lambda r:f.sign("vm",r),lambda:None)
                mac_peer = exchange.MacPeer(scope,grant,mac_channel,f.signer,
                                            lambda r:f.sign("mac",r),lambda:None,f.root)
                ch = {"scopeSha256":scope.sha256,"action":grant.action,"grantNonce":grant.nonce,
                      "probeNonce":"b"*24,"originReceiptSha256":"c"*64}
                outcomes = queue.Queue()
                def serve():
                    try:
                        outcomes.put(mac_peer.serve(timeout=10))
                    except BaseException as exc:
                        outcomes.put(exc)
                with patch.object(exchange,"collect_public",side_effect=lambda c,g:public_raw(c)):
                    thread = threading.Thread(target=serve,daemon=True)
                    thread.start()
                    try:
                        receipts[grant.action] = outer.digest(vm_peer(ch,timeout=10))
                    finally:
                        thread.join(12)
                self.assertFalse(thread.is_alive())
                self.assertEqual(outcomes.get_nowait(),receipts[grant.action])
                Host.verify_public(host)
            host.nginx_reload,host.verify_worker_drain = reload,worker_drain
            host.stop_clover,host.start_clover,host.verify_public = stop,start,public
            return generation
        grant,admission = approve("isolate")
        gen = bind_host(grant,admission,round_root)
        session = entry.BoundSession(scope,grant,host,round_root,locks,None)
        session.isolate(raw)
        self.assertFalse(gen.current(stopped_raw)["State"]["Running"])
        with outer.Journal(round_root) as journal:
            review = outer.review_exit(scope,journal,host)
        self.assertEqual(review["classification"],"ISOLATED")
        grant,admission = approve("exit",review)
        gen = bind_host(grant,admission,round_root/("exit-"+grant.nonce))
        session = entry.BoundSession(scope,grant,host,round_root,locks,review)
        session.exit()
        self.assertTrue(gen.current(restarted_raw)["State"]["Running"])
        with self.assertRaises(outer.PerimeterRejected):
            session.verify_business()
        host.timers,host.paused,host.origin,host.public = True,False,False,False
        session.verify_business()
        self.assertNotEqual(receipts["isolate"],receipts["exit"])
        with outer.Journal(session.exit_root) as journal:
            self.assertEqual(journal.read("business-verified.json")["outcome"],
                             "PERIMETER_BUSINESS_CHECKS_PASSED")
        self.assertFalse(cli.writer.live_mutation_enabled(scope))


if __name__ == "__main__":
    unittest.main()
