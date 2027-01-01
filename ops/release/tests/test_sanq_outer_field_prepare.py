"""P6-A preparation regressions: offline fixtures, never live host operations."""
import contextlib
import copy
import datetime as dt
import io
import json
import os
from pathlib import Path
import stat
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, call, patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import sanq_outer_field_prepare as field
import sanq_outer_launch as launch
import sanq_outer_bound_entry as entry


START = "2027-02-01T00:00:00Z"
END = "2027-02-01T04:00:00Z"
ROUND = "a"*24
PROTECTION = "b"*64
PREWINDOW = "c"*64
SNAPSHOT = "d"*64
NOW = field.utc("2027-02-01T00:10:00Z")
NEXT = "Mon 2027-02-01 04:05:00 UTC"


def clock():
    return {"policies":{u:dict(field.POLICY) for u in field.TIMERS},
            "timers":{u:{"LoadState":"loaded","ActiveState":"active","SubState":"waiting",
                          "NextElapseUSecRealtime":NEXT} for u in field.TIMERS},
            "services":{u.replace(".timer",".service"):{"LoadState":"loaded","NeedDaemonReload":"no",
                         "ActiveState":"inactive","SubState":"dead","MainPID":"0","ControlPID":"0",
                         "Result":"success","ExecMainStatus":"0","ExecMainCode":"1"} for u in field.TIMERS},
            "queued":[]}


def prewindow():
    c = clock()
    checks = {k:{"pass":True} for k in field.CHECKS}
    checks["timerServiceBaseline"]["observation"] = {
        "clock":{"allThreeServicesIdle":True,"timers":c["timers"],"services":c["services"]},
        "jobsClear":True,"policies":c["policies"]}
    return {"outcome":"ROUND2_PREWINDOW_READONLY_OBSERVED","sourceSha":field.SOURCE,
            "retentionId":field.RETAIN,"kitSha256":field.KIT,"blockers":[],"checks":checks,
            "secondReadback":{k:{"pass":True} for k in field.CHECKS},
            "observedUtc":"2027-02-01T00:09:00Z",
            **{k:False for k in ("canExecute","startAuthorized","readyToInstall",
                "authorizedToMutateProduction","installationComplete","restoreProven",
                "outerIsolationPerformed","freshBackupExecutionPerformed")}}


class FieldPreparationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.uid = os.geteuid()
        self.plan = field.plan_value(ROUND,START,END)
        self.scope = field.scope_for(self.plan,PROTECTION)
        self.expected = entry._candidate_paths(self.scope)[0]
        self.protected = {"originalIngress":{"links":{"sanq-"+r+".conf":v
                                                     for r,v in self.expected.items()}}}

    def test_plan_and_budget_share_exact_exclusive_deadlines(self):
        self.assertEqual(self.plan["protectionStopUtc"],"2027-02-01T03:00:00Z")
        self.assertEqual(self.scope.window_end_utc,self.plan["protectionStopUtc"])
        self.assertEqual(self.scope.round_id,ROUND)
        self.assertFalse(self.plan["canExecute"])
        for stage,reserve in (("precheck",4560),("arm",4560),
                              ("materialize",2460),("preflight",1860)):
            cutoff = field.utc(self.plan["protectionStopUtc"])-dt.timedelta(seconds=reserve)
            with self.subTest(stage=stage):
                self.assertGreater(field.budget(self.plan,stage,now=cutoff-dt.timedelta(seconds=1)),0)
                with self.assertRaisesRegex(field.FieldRejected,"insufficient session budget"):
                    field.budget(self.plan,stage,now=cutoff)

    def test_no_replay_or_too_short_or_overlong_windows(self):
        for bad in field.CLOSED_ROUNDS:
            with self.assertRaisesRegex(field.FieldRejected,"closed"):
                field.plan_value(bad,START,END)
        for end in ("2027-02-01T02:00:00Z","2027-02-02T00:00:00Z"):
            with self.assertRaisesRegex(field.FieldRejected,"window"):
                field.plan_value(ROUND,START,end)
        with self.assertRaises(field.FieldRejected):
            field.plan_value(ROUND,START.replace("Z","+00:00"),END)
        with self.assertRaises(field.FieldRejected):
            field.budget(self.plan,"arm",now=field.utc(START)-dt.timedelta(seconds=1))

    def test_timer_natural_trigger_window_margin_and_idle(self):
        c = clock()
        self.assertEqual(field.active_clock(c),field.utc("2027-02-01T04:05:00Z"))
        with self.assertRaisesRegex(field.FieldRejected,"next natural Timer"):
            field.budget(self.plan,"precheck",now=NOW,trigger=field.utc("2027-02-01T04:01:59Z"))
        self.assertGreater(field.budget(self.plan,"arm",now=NOW,
                                       trigger=field.utc("2027-02-01T04:02:00Z")),0)
        for key in ("queued","policy","service","state"):
            c = clock()
            if key=="queued":
                c["queued"] = [field.TIMERS[0]]
            elif key=="policy":
                c["policies"][field.TIMERS[0]]["Persistent"] = "no"
            elif key=="service":
                c["services"][field.TIMERS[0].replace(".timer",".service")]["MainPID"] = "9"
            else:
                c["timers"][field.TIMERS[0]]["SubState"] = "running"
            with self.subTest(key=key),self.assertRaises(field.FieldRejected):
                field.active_clock(c)

    def test_arm_preserves_rclone_strict_prewindow_gate_and_freshness(self):
        p = prewindow()
        self.assertGreater(field.prewindow_budget(self.plan,p,NOW),0)
        for key in ("checks","secondReadback"):
            bad = copy.deepcopy(p); bad[key]["rclone"]["pass"] = False
            with self.assertRaisesRegex(field.FieldRejected,"prewindow check blocked"):
                field.prewindow_budget(self.plan,bad,NOW)
        with self.assertRaisesRegex(field.FieldRejected,"stale"):
            field.prewindow_budget(self.plan,p,NOW+dt.timedelta(minutes=15))
        with self.assertRaisesRegex(field.FieldRejected,"future"):
            field.prewindow_budget(self.plan,p,NOW-dt.timedelta(minutes=2))
        bad = dict(p,canExecute=True)
        with self.assertRaisesRegex(field.FieldRejected,"authority"):
            field.prewindow_budget(self.plan,bad,NOW)

    def test_canonical_original_no_normalization_or_duplicate_keys(self):
        raw = b'{"a":1}\n'
        self.assertEqual(field.reviewed_json(raw,field.sha(raw)),{"a":1})
        with self.assertRaisesRegex(field.FieldRejected,"digest differs"):
            field.reviewed_json(raw,"0"*64)
        for bad in (b'{"a": 1}\n',b'{"a":2,"a":1}\n'):
            with self.assertRaisesRegex(field.FieldRejected,"canonical"):
                field.reviewed_json(bad,field.sha(bad))

    def test_original_input_rejects_symlink_and_writable_file(self):
        f = self.root/"original"
        f.write_bytes(b"abc");f.chmod(0o600)
        self.assertEqual(field.input_bytes(f,self.uid,8,private=True),b"abc")
        link = self.root/"link";link.symlink_to(f)
        with self.assertRaises(OSError):
            field.input_bytes(link,self.uid,8)
        f.chmod(0o622)
        with self.assertRaisesRegex(field.FieldRejected,"metadata"):
            field.input_bytes(f,self.uid,8)

    def test_protection_binds_plan_and_both_independent_input_digests(self):
        p = {"kitSha256":field.KIT,"targetInputSha256":field.TARGET_INPUT,
             "windowStartUtc":START,"windowEndUtc":END,
             "protectionStopUtc":self.plan["protectionStopUtc"],"baselineEvidenceSha256":PREWINDOW,
             "snapshotEvidenceSha256":SNAPSHOT,"dbRemoteReadbackPolicy":"deferred",
             "dbRemoteReadbackStatus":"DEFERRED_BY_OPERATOR"}
        raw = field.canonical(p)
        s = field.scope_for(self.plan,field.sha(raw))
        with patch("sanq_outer_protection_binding.derive_protection",
                   return_value=SimpleNamespace(db_readback_deferred=True)) as derive:
            field.protection_value(self.plan,s,raw,PREWINDOW,SNAPSHOT)
            derive.assert_called_once_with(s,raw)
            for key,val in (("windowEndUtc",START),("baselineEvidenceSha256","0"*64),
                            ("snapshotEvidenceSha256","0"*64),("dbRemoteReadbackPolicy","required")):
                bad = field.canonical(dict(p,**{key:val}))
                with self.subTest(key=key),self.assertRaisesRegex(field.FieldRejected,"identity differs"):
                    field.protection_value(self.plan,field.scope_for(self.plan,field.sha(bad)),
                                           bad,PREWINDOW,SNAPSHOT)
            self.assertEqual(derive.call_count,1)

    def test_archive_is_reference_only_and_exact_candidate_digests(self):
        t = field.Trusted.__new__(field.Trusted)
        t.root,t.uid,t.read,t.directory = self.root/"entry",self.uid,launch.private_file,launch.directory
        t.ns = {"config_value":launch.config_value}
        archive = t.root.with_name(t.root.name+field.OLD_ARCHIVE_SUFFIX)
        archive.mkdir(mode=0o700);(archive/"round").mkdir(mode=0o700)
        candidates = {"api":b"api","web":b"web"}
        pins = {k:field.sha(v) for k,v in candidates.items()}
        oldscope = b"historic scope"
        cfg = field.config_value({p:"1"*64 for p in launch.SOURCE_PATHS},field.sha(oldscope))
        cfg["candidateSha256"] = pins
        oldcfg = field.canonical(cfg)
        for path,raw in ((archive/"config.json",oldcfg),(archive/"round/scope.json",oldscope),
                         *((archive/"round"/("candidate-"+r+".conf"),v) for r,v in candidates.items())):
            path.write_bytes(raw);path.chmod(0o600)
        with patch.multiple(field,OLD_CONFIG=field.sha(oldcfg),OLD_SCOPE=field.sha(oldscope),
                            CANDIDATE_SHA=pins):
            self.assertEqual(t.reference(),candidates)
            (archive/"round/candidate-web.conf").write_bytes(b"changed")
            with self.assertRaisesRegex(field.FieldRejected,"candidate bytes differ"):
                t.reference()

    def test_scope_and_config_exact_same_on_both_hosts(self):
        raw = b"evidence"
        candidates = {"api":b"api","web":b"web"}
        mac = field.material_bytes(self.scope,candidates,raw,False)
        vm = field.material_bytes(self.scope,candidates,raw,True)
        self.assertEqual(set(mac)-set(vm),{"protection.json"})
        self.assertEqual({k:mac[k] for k in vm},vm)
        self.assertEqual(field.sha(vm["scope.json"]),self.scope.sha256)
        pins = {p:"1"*64 for p in launch.SOURCE_PATHS}
        cfg = field.config_value(pins,self.scope.sha256)
        self.assertEqual(launch.config_value(field.canonical(cfg)),cfg)

    def test_create_only_config_published_last_and_no_overwrite(self):
        files = field.material_bytes(self.scope,{"api":b"api","web":b"web"},b"proof",True)
        cfg = b"config"
        published = []
        original = field._write_new
        def tracked(path,raw,read,uid):
            published.append(path.name)
            if path.name!="config.json":
                self.assertFalse((self.root/"config.json").exists())
            original(path,raw,read,uid)
        with patch.object(field,"_write_new",side_effect=tracked):
            field.write_materials(self.root,self.uid,launch.private_file,launch.directory,files,cfg)
        self.assertEqual(published[-1],"config.json")
        with self.assertRaisesRegex(field.FieldRejected,"already exists"):
            field.write_materials(self.root,self.uid,launch.private_file,launch.directory,files,b"new")
        self.assertEqual((self.root/"config.json").read_bytes(),cfg)

    def test_partial_material_is_preserved_without_publishing_config(self):
        files = field.material_bytes(self.scope,{"api":b"a","web":b"w"},b"proof",True)
        original = field._write_new
        def fail(path,raw,read,uid):
            if path.name=="candidate-web.conf":
                raise OSError("synthetic short write")
            original(path,raw,read,uid)
        with patch.object(field,"_write_new",side_effect=fail),self.assertRaises(OSError):
            field.write_materials(self.root,self.uid,launch.private_file,launch.directory,files,b"cfg")
        self.assertFalse((self.root/"config.json").exists())
        self.assertTrue((self.root/"round/scope.json").exists())

    def observation(self,**kw):
        value = dict(links=self.expected,effective_sha256=self.scope.original_effective_sha256,
                     candidate_hashes={},clover_running=True,original_writers_healthy=True,
                     no_formal_installation=True,timers_paused=True,timers_active=False)
        value.update(kw)
        return SimpleNamespace(**value)

    def test_historical_vhost_names_are_mapped_to_actual_live_roles(self):
        field.check_perimeter(self.observation(),self.scope,self.protected,self.expected)
        wrong = self.observation(links=self.protected["originalIngress"]["links"])
        with self.assertRaisesRegex(field.FieldRejected,"original Nginx links"):
            field.check_perimeter(wrong,self.scope,self.protected,self.expected)
        for key,val in (("candidate_hashes",{"unexpected":"x"}),("clover_running",False),
                        ("original_writers_healthy",False),("effective_sha256","wrong"),
                        ("no_formal_installation",False)):
            with self.subTest(key=key),self.assertRaises(field.FieldRejected):
                field.check_perimeter(self.observation(**{key:val}),self.scope,
                                      self.protected,self.expected)

    def test_recovery_only_announces_ready_after_paused_perimeter_and_clock(self):
        before = self.observation()
        after = self.observation(timers_active=True,timers_paused=False)
        probe,foundation,timer,guard = Mock(),Mock(),Mock(),Mock()
        probe.inspect.side_effect = [before,after]
        timer.paused_original.return_value = "paused"
        timer.wait_catch_up.return_value = {"beforeSha256":"paused","afterSha256":"after",
             "canExecute":False,"restoreProven":False,"stableIdle":True,
             "observations":{u:"NO_NEW_TRIGGER_OBSERVED" for u in field.TIMERS}}
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            result = field.recovery_observation(self.scope,self.protected,self.expected,
                                                probe,foundation,timer,guard)
        self.assertIn("TIMER_RESTORE_READY",stdout.getvalue())
        self.assertEqual(foundation.check.call_args_list,[call(before),call(after,restored=True)])
        self.assertFalse(result["restoreProven"])
        self.assertFalse(result["canExecute"])
        self.assertEqual(timer.wait_catch_up.call_count,1)
        # No prompt when original probe already sees active Timers.
        probe.inspect.side_effect = None;probe.inspect.return_value = after
        timer.reset_mock()
        with contextlib.redirect_stdout(io.StringIO()) as out,self.assertRaisesRegex(field.FieldRejected,"paused"):
            field.recovery_observation(self.scope,self.protected,self.expected,
                                       probe,foundation,timer,guard)
        self.assertNotIn("TIMER_RESTORE_READY",out.getvalue())
        timer.wait_catch_up.assert_not_called()
        probe.inspect.return_value = before
        timer.paused_original.side_effect = field.FieldRejected("clock drift")
        with contextlib.redirect_stdout(io.StringIO()) as out,self.assertRaisesRegex(field.FieldRejected,"clock drift"):
            field.recovery_observation(self.scope,self.protected,self.expected,
                                       probe,foundation,timer,guard)
        self.assertNotIn("TIMER_RESTORE_READY",out.getvalue())
        timer.wait_catch_up.assert_not_called()

    def test_independent_recover_uses_original_even_after_window_expires(self):
        t = Mock()
        args = SimpleNamespace(command="recover",protection_sha256=PROTECTION,
                               prewindow_sha256=PREWINDOW,snapshot_sha256=SNAPSHOT,
                               protection_file=None)
        with patch.object(field,"host",return_value=(self.root,0,True)), \
             patch.object(field,"Trusted",return_value=t), \
             patch.object(field,"protection_input",return_value=b"proof"), \
             patch.object(field,"protection_value",return_value=(self.protected,"pins")), \
             patch.object(field,"now_utc",return_value=field.utc(END)+dt.timedelta(hours=1)), \
             patch.object(field,"recover") as recovery, \
             patch.object(field,"budget") as budget,contextlib.redirect_stdout(io.StringIO()):
            field.run(args,self.plan)
            budget.assert_not_called()
            recovery.assert_called_once_with(t,self.scope,self.protected,"pins",b"proof")
            t.reference.assert_not_called()
            t.trust.assert_not_called()

    def test_partial_vm_entry_metadata_can_be_observed_never_loaded(self):
        def info(mode):
            return SimpleNamespace(st_dev=1,st_ino=2,st_mode=mode,st_uid=0,st_gid=0,
                                   st_nlink=1,st_size=0,st_mtime_ns=1,st_ctime_ns=1)
        root = Path("/synthetic-entry")
        def read_stat(path):
            if path==root/"round":
                return info(stat.S_IFDIR|0o700)
            if path==root/"round/scope.json":
                return info(stat.S_IFREG|0o600)
            raise FileNotFoundError
        with patch.object(Path,"lstat",read_stat),patch.object(field.os,"listdir",return_value=["scope.json"]):
            result = field.material_stamps(root,0)
            self.assertIsNone(result["config.json"])
            self.assertIn("scope.json",result)
        with patch.object(Path,"lstat",read_stat),patch.object(field.os,"listdir",return_value=["unknown"]):
            with self.assertRaisesRegex(field.FieldRejected,"unknown VM round member"):
                field.material_stamps(root,0)

    def test_mac_attempt_marker_create_only(self):
        (self.root/"receipts").mkdir(mode=0o700)
        field.marker(self.root,self.uid,launch.private_file,self.scope,"a"*64)
        leaf = next((self.root/"receipts").iterdir())
        self.assertFalse(json.loads(leaf.read_bytes())["canExecute"])
        with self.assertRaises(FileExistsError):
            field.marker(self.root,self.uid,launch.private_file,self.scope,"b"*64)

    def test_only_fixed_preflight_exec_after_peer_binding_and_budget(self):
        t = Mock()
        t.pins = {p:"1"*64 for p in launch.SOURCE_PATHS}
        t.reference.return_value = {"api":b"a","web":b"w"}
        t.ns = {"config_value":launch.config_value}
        cfg_sha = field.sha(field.canonical(field.config_value(t.pins,self.scope.sha256)))
        args = SimpleNamespace(command="preflight",protection_sha256=PROTECTION,
                               prewindow_sha256=PREWINDOW,snapshot_sha256=SNAPSHOT,
                               protection_file=None,peer_config_sha256=cfg_sha)
        with patch.object(field,"host",return_value=(self.root,self.uid,False)), \
             patch.object(field,"Trusted",return_value=t), \
             patch.object(field,"protection_input",return_value=b"proof"), \
             patch.object(field,"protection_value",return_value=({"observedUtc":START},None)), \
             patch.object(field,"verify_materials"),patch.object(field,"marker") as mark, \
             patch.object(field,"now_utc",return_value=NOW),patch.object(field.os,"execv") as execute, \
             patch.object(field.sys,"stdin",Mock(isatty=Mock(return_value=True))), \
             patch.object(field.sys,"stderr",Mock(isatty=Mock(return_value=True))), \
             contextlib.redirect_stdout(io.StringIO()):
            field.run(args,self.plan)
            mark.assert_called_once()
            execute.assert_called_once_with(str(field.MAC_PYTHON),[str(field.MAC_PYTHON),
                  "-I","-S","-B",str(self.root/"sanq_outer_launch.py"),"mac","preflight"])
            mark.reset_mock();execute.reset_mock()
            args.peer_config_sha256 = "0"*64
            with self.assertRaisesRegex(field.FieldRejected,"VM readback"):
                field.run(args,self.plan)
            mark.assert_not_called();execute.assert_not_called()
            args.peer_config_sha256 = cfg_sha
            with patch.object(field.sys.stdin,"isatty",return_value=False):
                with self.assertRaisesRegex(field.FieldRejected,"operator terminal"):
                    field.run(args,self.plan)
            mark.assert_not_called();execute.assert_not_called()


if __name__=="__main__":
    unittest.main()
