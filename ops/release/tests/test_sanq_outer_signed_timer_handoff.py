"""R4-P7-B: actual signed timer helpers on local pipes, never a live session.

Only new disposable Ed25519 keys, public-byte verifiers, private temporary
journals, synthetic Protection/exit context, virtual observer clock and TTY.
No SSH connection, root trust, production host adapter, systemctl or live gate.
"""
import copy
import datetime as dt
import io
import json
import os
from pathlib import Path
import queue
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_outer_live_authority as authority
import sanq_outer_live_signatures as signatures
import sanq_outer_perimeter as perimeter
import sanq_outer_public_exchange as exchange
import sanq_outer_session_cli as cli
import sanq_outer_timer_exit as timer


KEYGEN = "/usr/bin/ssh-keygen"
RETAINED = {"request.json", "approval.json"}
COMPLETE = RETAINED | {"catch-up.json"}
MANUAL_PROMPT = "Independently authorized manual operation ONLY:"


def stamp(value):
    return value.isoformat().replace("+00:00", "Z")


class Terminal(io.StringIO):
    """A deterministic test TTY; the real confirmation parser still runs."""
    def __init__(self, value="", *, on_read=None, on_write=None):
        super().__init__(value)
        self.on_read, self.on_write = on_read, on_write

    def isatty(self):
        return True

    def readline(self, size=-1):
        if self.on_read is not None:
            self.on_read()
        return super().readline(size)

    def write(self, value):
        if self.on_write is not None:
            self.on_write(value)
        return super().write(value)


class ObserverClock:
    """Only the observer's clock is virtual; Wire and grant clocks stay real."""
    def __init__(self, ready):
        self.now = time.monotonic()
        self.ready = ready
        self.sleeps = []

    def monotonic(self):
        return self.now

    def sleep(self, seconds):
        # Do not advance through a valid human handoff before the other peer
        # has processed the signed ACK. A failed peer also releases this wait.
        if not self.ready.wait(5):
            raise AssertionError("fixture peer did not reach manual handoff")
        self.sleeps.append(seconds)
        self.now += seconds


class SignedTimerHandoffTests(unittest.TestCase):
    def setUp(self):
        self.assertIs(cli.writer.live_mutation_enabled(None), False)
        folder = tempfile.TemporaryDirectory(prefix="r4-p7b-test-")
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.env = {"LC_ALL":"C", "PATH":"/usr/bin:/bin", "HOME":str(self.root)}
        self.keys = {}
        originals = {}
        for role in ("mac", "vm"):
            key = self.root / ("fixture-" + role)
            subprocess.run([KEYGEN, "-q", "-t", "ed25519", "-N", "", "-C",
                            "r4-p7b-disposable", "-f", str(key)],
                           stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE, cwd=str(self.root), env=self.env,
                           check=True, timeout=10)
            self.keys[role] = key
            public = key.with_suffix(".pub").read_bytes().split()
            self.assertEqual(public[0], b"ssh-ed25519")
            originals[role] = (signatures.TRUST_PRINCIPALS[role].encode("ascii")
                               + b" " + b" ".join(public[:2]) + b"\n")
        # Both peers intentionally use the unprivileged public-byte verifier;
        # the production VM-specific trust-file reader is not entered.
        self.verifiers = [
            signatures.PinnedMacOpenSSHVerifier(
                originals["mac"], originals["vm"],
                operator_allowed_signers_sha256=perimeter.digest(originals["mac"]),
                vm_allowed_signers_sha256=perimeter.digest(originals["vm"]))
            for _ in range(2)]
        self.before, self.after = self.clocks()
        self.protection = perimeter.canonical({
            "timerPolicies":self.before["policies"],
            "finalTimerClock":{"timers":self.before["timers"],
                               "services":self.before["services"]}})
        self.protection_path = self.root / "fixture-protection.json"
        self.protection_path.write_bytes(self.protection)
        self.protection_path.chmod(0o600)
        now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
        self.scope = perimeter.Scope(
            "a"*40,"b"*64,"c"*24,perimeter.digest(self.protection),
            "d"*64,"e"*64,"f"*64,stamp(now-dt.timedelta(minutes=5)),
            stamp(now+dt.timedelta(minutes=25)))
        self.config_sha = "1"*64
        self.grant, self.context = self.bound_context(now)
        self.roots = {}
        self.exit_root = self.root / "fixture-restored"
        # Only a simulated already-restored perimeter boundary, not execution.
        self.restored = {"kind":"fixture-perimeter-restored",
                         "scopeSha256":self.scope.sha256,
                         "canExecute":False,"restoreProven":False}
        cli._save(self.exit_root, {"perimeter-restored.json":self.restored})
        for peer in ("mac","vm"):
            private = self.root / peer
            private.mkdir(mode=0o700)
            self.roots[peer] = cli._roots(private, self.scope)
            mac, vm, approval, evidence = self.context
            cli._save_bundle(self.roots[peer]["bundle"],mac,vm,evidence,self.config_sha)
            cli._save(self.roots[peer]["exit-approval"],{"approval.json":cli._signed(approval)})
        self.original_files = self.files()
        self.request = {
            "scopeSha256":self.scope.sha256,"nonce":self.grant.nonce,
            "approvalSha256":self.grant.approval_sha256,
            "perimeterRestoredSha256":perimeter.digest(perimeter.canonical(self.restored)),
            "pausedClockSha256":perimeter.digest(perimeter.canonical(self.before)),
            "timers":list(timer.TIMERS),"canExecute":False,"restoreProven":False}

    def sign(self, role, raw):
        key = self.keys["vm" if role == "vm" else "mac"]
        result = subprocess.run([KEYGEN, "-Y", "sign", "-f", str(key),
                                 "-n", signatures.NAMESPACE],
                                input=raw, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                cwd=str(self.root), env=self.env, check=True, timeout=10)
        self.assertLessEqual(len(result.stdout),8192)
        return result.stdout

    def original(self, role, row):
        raw = perimeter.canonical(row)
        return authority.SignedOriginal(raw,self.sign(role,raw))

    def bound_context(self, now):
        scope = self.scope
        times = {"createdUtc":stamp(now-dt.timedelta(seconds=1)),
                 "expiresUtc":stamp(now+dt.timedelta(minutes=20)),
                 "startAuthorized":False,"canExecute":False}
        mac = self.original("mac",dict(times,kind=authority.KINDS["mac"],
            scopeSha256=scope.sha256,nonce="a"*24,sourceSha=scope.source_sha,
            retentionId=scope.retention_id,protectionSha256=scope.protection_sha256,
            sshHostKeySha256="7"*64))
        evidence = perimeter.canonical({"kind":"fixture-witness-evidence","canExecute":False})
        candidates = {"api":"3"*64,"web":"4"*64}
        vm = self.original("vm",dict(times,kind=authority.KINDS["vm"],
            scopeSha256=scope.sha256,nonce="a"*24,macIntentSha256=perimeter.digest(mac.raw),
            protectionSha256=scope.protection_sha256,vmInstanceId="Sanq-AWS",
            vmEvidenceSha256=perimeter.digest(evidence),cloverBaselineSha256="8"*64,
            candidateSha256=candidates))
        review = {"scopeSha256":scope.sha256,"classification":"ISOLATED"}
        approval = self.original("approval",dict(times,kind=authority.KINDS["approval"],
            scopeSha256=scope.sha256,nonce="b"*24,macIntentSha256=perimeter.digest(mac.raw),
            vmWitnessSha256=perimeter.digest(vm.raw),candidateSha256=candidates,action="exit",
            reviewSha256=perimeter.digest(perimeter.canonical(review))))
        grants = [authority.bind_signed_round(
            scope,mac,vm,approval,verifier,expected_ssh_host_key_sha256="7"*64,
            expected_vm_instance_id="Sanq-AWS",review=review,now=now)
            for verifier in self.verifiers]
        self.assertEqual(grants[0],grants[1])
        return grants[0], (mac,vm,approval,evidence)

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
        for row in after["timers"].values():
            row.update(ActiveState="active",SubState="waiting",NextElapseUSecRealtime="next")
        return before, after

    def files(self):
        # Only immutable evidence, never ephemeral key bytes.
        return {p.relative_to(self.root):p.read_bytes()
                for p in self.root.rglob("*.json")}

    def names(self, peer):
        root = self.roots[peer]["timer"]
        if not root.exists():
            return set()
        with perimeter.Journal(root) as journal:
            return journal.names()

    def read(self, peer, name):
        with perimeter.Journal(self.roots[peer]["timer"]) as journal:
            return journal.read(name)

    def check_retained(self, peer, expected_names):
        self.assertEqual(self.names(peer),expected_names)
        if expected_names:
            self.assertEqual(self.read(peer,"request.json"),self.request)
            approved = cli._original_from(self.read(peer,"approval.json"))
            self.assertEqual(approved.raw,perimeter.canonical(
                dict(self.request,kind="sanq-r4-manual-timer-approval")))
            self.verifiers[0].verify("approval",approved.raw,approved.signature)
            return approved
        return None

    def run_case(self, mode):
        mac_read, vm_write = os.pipe()
        vm_read, mac_write = os.pipe()
        fds = {mac_read,vm_write,vm_read,mac_write}
        fd_lock = threading.Lock()

        def close(fd):
            with fd_lock:
                if fd in fds:
                    os.close(fd)
                    fds.remove(fd)

        self.addCleanup(lambda: [close(fd) for fd in tuple(fds)])
        common = {"scopeSha256":self.scope.sha256,"configSha256":self.config_sha,
                  "phase":"exit","vmNonce":"2"*24,"sessionNonce":"3"*24}
        deadline = time.monotonic()+20
        mac = cli.Wire(exchange.PipeFrames(mac_read,mac_write),self.verifiers[0],
                       lambda raw:self.sign("mac",raw),common.copy(),deadline,lambda:None,"mac")
        vm = cli.Wire(exchange.PipeFrames(vm_read,vm_write),self.verifiers[1],
                      lambda raw:self.sign("vm",raw),common.copy(),deadline,lambda:None,"vm")
        sent = {"mac":[],"vm":[]}
        manual = []
        ready = threading.Event()
        clock = ObserverClock(ready)
        current = copy.deepcopy(self.before)
        after = copy.deepcopy(self.after)
        transition = []
        if mode == "catch-up":
            t,s = timer.TIMERS[0],timer.SERVICES[0]
            after["timers"][t]["LastTriggerUSec"] = "new"
            after["services"][s].update(ExecMainStartTimestamp="new-start",
                                        ExecMainExitTimestamp="new-end")
            queued = copy.deepcopy(after)
            queued["queued"] = [s]
            incomplete = copy.deepcopy(after)
            incomplete["services"][s]["ExecMainExitTimestamp"] = "old-end"
            transition = [queued,incomplete]
        state = {"resumed":False,"reads":0,"host_reads":0,"prompts":0}

        def host_observe():
            state["host_reads"] += 1
            return SimpleNamespace(timers_paused=not state["resumed"])

        def paused_snapshot():
            return copy.deepcopy(current)

        def observer_snapshot():
            state["reads"] += 1
            if not state["resumed"]:
                return copy.deepcopy(current)
            if transition:
                return transition.pop(0)
            return copy.deepcopy(after)

        def protection_read(scope):
            self.assertEqual(scope,self.scope)
            return self.protection_path.read_bytes()

        # Every state change is confined to this fixture's Python data.
        def input_read():
            self.assertEqual(self.names("vm"),set())
            self.assertEqual(self.names("mac"),set())
            if mode == "early-timer":
                state["resumed"] = True
            elif mode == "paused-drift":
                current["timers"][timer.TIMERS[0]]["LastTriggerUSec"] = "unexpected"

        def output_write(value):
            if MANUAL_PROMPT not in value:
                return
            state["prompts"] += 1
            self.assertEqual(state["prompts"],1)
            a = self.check_retained("mac",RETAINED)
            b = self.check_retained("vm",RETAINED)
            self.assertEqual(a,b)
            self.assertEqual(sent["vm"][-1],("timer-authorized",
                                            {"approvalSha256":perimeter.digest(a.raw)}))
            self.assertFalse(state["resumed"])
            if mode == "disconnect":
                close(mac_write)
            elif mode != "timeout":
                manual.append("fixture-only")
                state["resumed"] = True
            ready.set()

        def tap(wire):
            send = wire.send
            def recorded(kind,payload):
                if kind == "timer-approval" and mode == "wrong-approval":
                    original = cli._original_from(payload)
                    row = json.loads(original.raw)
                    row["pausedClockSha256"] = "0"*64
                    payload = cli._signed(self.original("approval",row))
                elif kind == "timer-approval" and mode == "wrong-signer":
                    original = cli._original_from(payload)
                    payload = cli._signed(authority.SignedOriginal(
                        original.raw,self.sign("vm",original.raw)))
                elif kind == "timer-authorized":
                    self.check_retained("vm",RETAINED)
                    if mode == "bad-authorized":
                        payload = {"approvalSha256":"0"*64}
                elif kind == "timer-observed":
                    self.assertEqual(self.names("vm"),COMPLETE)
                    self.assertEqual(self.read("vm","catch-up.json"),payload)
                    self.assertEqual(self.names("mac"),RETAINED)
                    if mode == "bad-observation":
                        payload = dict(payload,canExecute=True)
                elif kind == "timer-observed-ack":
                    self.assertEqual(self.names("mac"),COMPLETE)
                    if mode == "bad-final-ack":
                        payload = {"evidenceSha256":"0"*64}
                sent[wire.role].append((kind,copy.deepcopy(payload)))
                return send(kind,payload)
            wire.send = recorded

        tap(mac)
        tap(vm)
        session = SimpleNamespace(scope=self.scope,grant=self.grant,exit_root=self.exit_root,
                                  host=SimpleNamespace(observe=host_observe),
                                  locks=SimpleNamespace(check=lambda:not (
                                      mode == "lock-drift" and state["resumed"])))
        outcomes = queue.Queue()

        def serve():
            try:
                cli._vm_timers(session,vm,self.roots["vm"],self.protection)
            except BaseException as exc:
                outcomes.put(exc)
            else:
                outcomes.put(None)
            finally:
                close(vm_write)

        stream = Terminal(on_write=output_write)
        with patch.object(cli,"snapshot",side_effect=paused_snapshot), \
             patch.object(timer,"snapshot",side_effect=observer_snapshot), \
             patch.object(timer,"time",clock), \
             patch.object(cli,"read_protection",side_effect=protection_read), \
             patch.object(timer,"_run",side_effect=AssertionError("live clock read forbidden")), \
             patch.object(timer,"_show_values",side_effect=AssertionError("live unit read forbidden")), \
             patch.object(sys,"stdin",Terminal("RESTORE TIMERS "+self.grant.nonce+"\n",
                                                on_read=input_read)), \
             patch.object(sys,"stderr",stream):
            thread = threading.Thread(target=serve,daemon=True)
            thread.start()
            try:
                cli._mac_timers(self.scope,self.grant,mac,self.roots["mac"])
            except BaseException as exc:
                mac_error = exc
            else:
                mac_error = None
            finally:
                close(mac_write)
                ready.set()
                thread.join(45)
                self.assertFalse(thread.is_alive(),"timer peer failed to terminate")
            vm_error = outcomes.get_nowait()

        self.assertIs(cli.writer.live_mutation_enabled(self.scope),False)
        for name,raw in self.original_files.items():
            self.assertEqual((self.root/name).read_bytes(),raw)
        return SimpleNamespace(mac=mac_error,vm=vm_error,sent=sent,manual=manual,
                               state=state,clock=clock,after=after,stream=stream)

    def check_success(self, mode):
        result = self.run_case(mode)
        self.assertIsNone(result.mac)
        self.assertIsNone(result.vm)
        self.assertEqual(result.manual,["fixture-only"])
        self.assertEqual(result.state["host_reads"],3)
        self.assertGreaterEqual(sum(result.clock.sleeps),5)
        self.assertEqual([kind for kind,_ in result.sent["vm"]],
                         ["timer-review","timer-authorized","timer-observed"])
        self.assertEqual([kind for kind,_ in result.sent["mac"]],
                         ["timer-approval","timer-observed-ack"])
        self.assertEqual(self.check_retained("mac",COMPLETE),self.check_retained("vm",COMPLETE))
        evidence = self.read("vm","catch-up.json")
        expected = {t:"NO_NEW_TRIGGER_OBSERVED" for t in timer.TIMERS}
        if mode == "catch-up":
            expected[timer.TIMERS[0]] = "CATCH_UP_EXECUTION_OBSERVED"
            self.assertGreaterEqual(sum(result.clock.sleeps),7)
        self.assertEqual(evidence,{"beforeSha256":self.request["pausedClockSha256"],
                    "afterSha256":perimeter.digest(perimeter.canonical(result.after)),
                    "observations":expected,"stableIdle":True,
                    "canExecute":False,"restoreProven":False})
        self.assertEqual(self.read("mac","catch-up.json"),evidence)
        self.assertEqual(result.sent["mac"][-1][1],
                         {"evidenceSha256":perimeter.digest(perimeter.canonical(evidence))})

    def check_failure(self, mode, *, vm_reason=None, mac_reason=None,
                      vm_names=RETAINED, mac_names=RETAINED, prompts=0, manual=0):
        result = self.run_case(mode)
        for error,reason in ((result.vm,vm_reason),(result.mac,mac_reason)):
            if reason is None:
                self.assertIsNone(error)
            else:
                self.assertIsInstance(error,perimeter.PerimeterRejected)
                self.assertIn(reason,str(error))
        self.assertEqual(result.state["prompts"],prompts)
        self.assertEqual(len(result.manual),manual)
        vm_original = self.check_retained("vm",vm_names)
        mac_original = self.check_retained("mac",mac_names)
        if vm_original is not None and mac_original is not None:
            self.assertEqual(vm_original,mac_original)
        if COMPLETE == vm_names and COMPLETE == mac_names:
            self.assertEqual(self.read("mac","catch-up.json"),self.read("vm","catch-up.json"))
        return result

    def test_no_new_trigger_signed_handoff(self):
        self.check_success("normal")

    def test_paired_catch_up_signed_handoff(self):
        self.check_success("catch-up")

    def test_wrong_signed_approval_is_rejected_before_durable_vm_ack(self):
        self.check_failure("wrong-approval",vm_reason="independent timer approval differs",
                           mac_reason="disconnected",vm_names=set())

    def test_wrong_approval_signer_is_rejected_before_durable_vm_ack(self):
        self.check_failure("wrong-signer",vm_reason="independent signature verification failed",
                           mac_reason="disconnected",vm_names=set())

    def test_early_manual_start_is_rejected_before_durable_vm_ack(self):
        self.check_failure("early-timer",vm_reason="timer state changed during approval",
                           mac_reason="disconnected",vm_names=set())

    def test_paused_clock_drift_is_rejected_before_durable_vm_ack(self):
        self.check_failure("paused-drift",vm_reason="timer baseline differs",
                           mac_reason="disconnected",vm_names=set())

    def test_bad_durable_ack_does_not_prompt_for_start(self):
        self.check_failure("bad-authorized",vm_reason="disconnected",
                           mac_reason="timer authorization not durably acknowledged")

    def test_bad_observation_never_persists_mac_success_or_acks(self):
        self.check_failure("bad-observation",vm_reason="disconnected",
                           mac_reason="timer observation differs",vm_names=COMPLETE,
                           prompts=1,manual=1)

    def test_bad_final_ack_keeps_both_originals_but_vm_rejects_completion(self):
        self.check_failure("bad-final-ack",vm_reason="timer observation not acknowledged",
                           vm_names=COMPLETE,mac_names=COMPLETE,prompts=1,manual=1)

    def test_disconnect_after_durable_ack_preserves_approval_without_success(self):
        self.check_failure("disconnect",vm_reason="disconnected",mac_reason="disconnected",
                           prompts=1)

    def test_timeout_without_manual_start_keeps_approval_without_success(self):
        self.check_failure("timeout",vm_reason="timer restoration/catch-up UNKNOWN",
                           mac_reason="disconnected",prompts=1)

    def test_original_lock_drift_after_manual_start_prevents_success(self):
        self.check_failure("lock-drift",vm_reason="original timer recovery guard changed",
                           mac_reason="disconnected",prompts=1,manual=1)


if __name__ == "__main__":
    unittest.main()
