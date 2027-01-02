"""R4-P4-A synthetic capture/journal tests; never run Docker or host mutations."""
import dataclasses
import datetime as dt
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_outer_clover_generation as gen
import sanq_outer_live_authority as auth
import sanq_outer_live_probe as live
import sanq_outer_live_mutations as writer
import sanq_outer_perimeter as outer
from test_sanq_outer_live_admission import SyntheticVerifier, stamp
from test_sanq_outer_live_mutations import FakeLocks


class CloverHandoffTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.round = self.root / "round"
        self.now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
        self.scope = outer.Scope(
            "a"*40, "b"*64, "c"*24, "d"*64, "e"*64, "f"*64, "5"*64,
            stamp(self.now-dt.timedelta(minutes=3)),
            stamp(self.now+dt.timedelta(hours=1)))
        self.pin = live.ContainerPin("5"*64, "sha256:"+"a"*64,
                                    stamp(self.now-dt.timedelta(hours=1)), 0)
        self.pins = live.LivePins(self.scope.sha256, {"api":"1"*64, "web":"2"*64},
            {role: live.ContainerPin(str(i+1)*64, "sha256:"+"b"*64,
                                     self.pin.started_at, 0)
             for i, role in enumerate(live.ROLES)}, self.pin, 100, "a"*32)
        self.original_pins = dataclasses.asdict(self.pins)
        self.before = self.raw(True, self.pin.started_at, "0001-01-01T00:00:00Z", 200)
        self.stopped = self.raw(False, self.pin.started_at,
                                stamp(self.now).replace("Z", ".000000100Z"), 0)
        self.restarted = self.raw(True, stamp(self.now).replace("Z", ".000000101Z"),
                                  stamp(self.now).replace("Z", ".000000100Z"), 201)
        self.candidates = {"api":"3"*64, "web":"4"*64}
        self.locks = FakeLocks()
        self.signer = SyntheticVerifier()
        times = {"createdUtc":stamp(self.now-dt.timedelta(minutes=1)),
                 "expiresUtc":stamp(self.now+dt.timedelta(minutes=20)),
                 "startAuthorized":False, "canExecute":False}
        self.times = times
        self.mac = self.signer.sign("mac", dict(times,
            kind=auth.KINDS["mac"], scopeSha256=self.scope.sha256, nonce="a"*24,
            sourceSha=self.scope.source_sha, retentionId=self.scope.retention_id,
            protectionSha256=self.scope.protection_sha256, sshHostKeySha256="6"*64))
        self.vm = self.signer.sign("vm", dict(times,
            kind=auth.KINDS["vm"], scopeSha256=self.scope.sha256, nonce="a"*24,
            macIntentSha256=outer.digest(self.mac.raw),
            protectionSha256=self.scope.protection_sha256,
            vmInstanceId="Sanq-AWS", vmEvidenceSha256="7"*64,
            cloverBaselineSha256=gen.clover_baseline_sha256(self.scope, self.pin, self.before),
            candidateSha256=self.candidates))
        self.isolate_grant, self.isolate_admission = self.grant("isolate")
        self.isolator = gen.CloverGeneration(self.scope, self.pins, self.isolate_grant,
            self.locks, self.isolate_admission, self.round)
        with outer.Journal(self.round, create=True) as journal:
            journal.append("00-round.json", {
                "kind":"sanq-perimeter-round", "scope":dataclasses.asdict(self.scope),
                "originalLinks":{r:"/etc/nginx/sites-available/sanq-"+r+".conf"
                                 for r in ("api","web")},
                "candidateLinks":{r:"/etc/nginx/sites-available/"+name
                                  for r,name in self.scope.candidate_names.items()},
                "candidateSha256":self.candidates, "readyToInstall":False, "canExecute":False})
            for step in outer.ACTIONS:
                self.event(journal, step, "intent")
                if step == "clover-stop":
                    break
                self.event(journal, step, "ack")

    def raw(self, running, started, finished, pid):
        return outer.canonical({
            "Id":self.pin.container_id, "Image":self.pin.image_id,
            "Created":stamp(self.now-dt.timedelta(hours=2)), "Name":"/clover-test",
            "Config":{"Env":["SECRET=never-persist-this"]}, "HostConfig":{"NetworkMode":"none"},
            "RestartCount":0, "State":{"Running":running, "Restarting":False,
                "Dead":False, "Paused":False, "Status":"running" if running else "exited",
                "StartedAt":started, "FinishedAt":finished, "Pid":pid}})

    def grant(self, action, review=None, nonce=None):
        nonce = nonce or ("a"*24 if action=="isolate" else "b"*24)
        approval = self.signer.sign("approval", dict(self.times,
            kind=auth.KINDS["approval"], scopeSha256=self.scope.sha256,
            nonce=nonce, macIntentSha256=outer.digest(self.mac.raw),
            vmWitnessSha256=outer.digest(self.vm.raw), candidateSha256=self.candidates,
            action=action, reviewSha256=outer.digest(outer.canonical(review)) if review else None))
        grant = auth.bind_signed_round(self.scope, self.mac, self.vm, approval, self.signer,
            expected_ssh_host_key_sha256="6"*64, expected_vm_instance_id="Sanq-AWS",
            review=review, now=self.now)
        path = self.root / ("admission-"+nonce)
        auth.persist_admission(self.scope, grant, path)
        return grant, path

    def event(self, journal, step, phase):
        journal.append(step+"-"+phase+".json", {
            "kind":"sanq-perimeter-"+phase, "scopeSha256":self.scope.sha256, "step":step})

    def stop(self, ack=True):
        self.isolator.record_before(self.before)
        self.isolator.record_stopped(self.stopped)
        if ack:
            with outer.Journal(self.round) as journal:
                self.event(journal, "clover-stop", "ack")

    def exit(self, nonce=None):
        review = {"kind":"sanq-perimeter-exit-review","scopeSha256":self.scope.sha256,
                  "classification":"ISOLATED"}
        grant, admission = self.grant("exit", review, nonce)
        path = self.round / ("exit-"+grant.nonce)
        with outer.Journal(path, create=True) as journal:
            journal.append("00-exit.json", {
                "kind":"sanq-perimeter-independent-exit", "scopeSha256":self.scope.sha256,
                "reviewSha256":grant.review_sha256, "macIntentSha256":grant.mac_intent_sha256,
                "exitNonce":grant.nonce, "readyToInstall":False,"canExecute":False})
            self.event(journal, "clover-start", "intent")
        return gen.CloverGeneration(self.scope, self.pins, grant, self.locks, admission, path)

    def restart(self):
        self.stop()
        exit = self.exit()
        exit.prepare_start(self.stopped)
        exit.record_restarted(self.restarted)
        return exit

    def changed(self, raw, field, value, *, state=False):
        obj = json.loads(raw)
        (obj["State"] if state else obj)[field] = value
        return outer.canonical(obj)

    def test_adapter_orders_durable_captures_around_fixed_commands(self):
        # Every command and gate is mocked here; no Docker/host access.
        def adapter(generation):
            ops = object.__new__(writer.BoundedLinuxMutations)
            ops.scope, ops.grant = self.scope, generation.grant
            ops.journal_root = generation.action_root
            ops._clover_generation = generation
            ops._probe = object()
            return ops

        ops = adapter(self.isolator)
        def stopped_command(argv, timeout):
            self.assertEqual(argv, (*writer.DOCKER, "stop", "-t", "30", self.pin.container_id))
            self.assertEqual(timeout, 45)
            self.assertTrue((self.isolator.root / gen.BEFORE).exists())
            self.assertFalse((self.isolator.root / gen.STOPPED).exists())
        with patch.object(ops, "_gate"), patch.object(ops, "_capture_clover",
                side_effect=[self.before, self.stopped]), patch.object(
                ops, "_run", side_effect=stopped_command):
            ops.stop_clover(self.pin.container_id)
        with outer.Journal(self.round) as journal:
            self.event(journal, "clover-stop", "ack")
        exit = self.exit()
        ops = adapter(exit)
        def started_command(argv, timeout):
            self.assertEqual(argv, (*writer.DOCKER, "start", self.pin.container_id))
            self.assertEqual(timeout, 45)
            self.assertTrue((exit.root / gen.PREPARED).exists())
            self.assertFalse((exit.root / gen.RESTARTED).exists())
        with patch.object(ops, "_gate"), patch.object(ops, "_capture_clover",
                side_effect=[self.stopped, self.restarted]), patch.object(
                ops, "_run", side_effect=started_command), patch.object(
                writer, "wait_clover_listener") as wait:
            ops.start_clover(self.pin.container_id)
            wait.assert_called_once_with(ops._probe, self.pin.container_id, ops._gate)
        self.assertTrue(exit.current(self.restarted)["State"]["Running"])
        self.assertFalse(writer.live_mutation_enabled(self.scope))

    def test_exact_handoff_reopened_and_original_pin_unchanged(self):
        self.assertTrue(self.isolator.current(self.before)["State"]["Running"])
        exit = self.restart()
        self.assertTrue(exit.current(self.restarted)["State"]["Running"])
        with outer.Journal(exit.action_root) as journal:
            self.event(journal, "clover-start", "ack")
        reopened = gen.CloverGeneration(self.scope, self.pins, exit.grant,
            self.locks, exit.admission_root, exit.action_root)
        self.assertTrue(reopened.current(self.restarted)["State"]["Running"])
        self.assertEqual(dataclasses.asdict(self.pins), self.original_pins)
        with self.assertRaises(outer.PerimeterRejected):
            live._docker(self.restarted, self.pin)
        with outer.Journal(exit.root) as journal:
            self.assertEqual(journal.names(), {gen.BEFORE,gen.STOPPED,gen.PREPARED,gen.RESTARTED})
            receipt = journal.read(gen.RESTARTED)
            self.assertFalse(receipt["canExecute"])
            self.assertFalse(receipt["restoreProven"])
            self.assertEqual(receipt["rawSha256"], outer.digest(self.restarted))
            self.assertEqual(receipt["exitNonce"], exit.grant.nonce)
        self.assertNotIn(b"never-persist-this", b"".join(p.read_bytes() for p in exit.root.iterdir()))

    def test_new_process_cannot_read_unacknowledged_restart_as_admitted(self):
        exit = self.restart()
        reopened = gen.CloverGeneration(self.scope, self.pins, exit.grant,
            self.locks, exit.admission_root, exit.action_root)
        with self.assertRaisesRegex(outer.PerimeterRejected, "acknowledgement"):
            reopened.current(self.restarted)
        self.assertTrue(exit.current(self.restarted)["State"]["Running"])

    def test_signed_baseline_guard_precedes_other_perimeter_actions(self):
        bad = self.changed(self.before, "Config", {})
        with self.assertRaisesRegex(outer.PerimeterRejected, "signed baseline"):
            self.isolator.current(bad)

    def test_initial_config_drift_rejected_before_receipt(self):
        bad = self.changed(self.before, "Config", {})
        with self.assertRaisesRegex(outer.PerimeterRejected, "signed baseline"):
            self.isolator.record_before(bad)
        self.assertFalse(self.isolator.root.exists())

    def test_stop_preserves_signed_original_identity(self):
        self.isolator.record_before(self.before)
        bad = self.changed(self.stopped, "Image", "sha256:"+"c"*64)
        with self.assertRaisesRegex(outer.PerimeterRejected, "configuration drift"):
            self.isolator.record_stopped(bad)
        with self.assertRaises(FileExistsError):
            self.isolator.record_before(self.before)

    def test_new_process_cannot_ack_unknown_stop(self):
        self.isolator.record_before(self.before)
        reopened = gen.CloverGeneration(self.scope, self.pins, self.isolate_grant,
            self.locks, self.isolate_admission, self.round)
        with self.assertRaisesRegex(outer.PerimeterRejected, "same-process"):
            reopened.record_stopped(self.stopped)
        self.assertFalse((self.isolator.root / gen.STOPPED).exists())

    def test_exit_requires_stop_ack_and_durable_capture(self):
        self.stop(ack=False)
        exit = self.exit()
        with self.assertRaises(outer.PerimeterRejected):
            exit.prepare_start(self.stopped)

    def test_prepared_start_cannot_replay_after_crash_or_new_process(self):
        self.stop()
        exit = self.exit()
        exit.prepare_start(self.stopped)
        another = gen.CloverGeneration(self.scope, self.pins, exit.grant,
            self.locks, exit.admission_root, exit.action_root)
        with self.assertRaises(outer.PerimeterRejected):
            another.prepare_start(self.stopped)
        with self.assertRaisesRegex(outer.PerimeterRejected, "same-process"):
            another.record_restarted(self.restarted)
        with self.assertRaises(outer.PerimeterRejected):
            another.current(self.restarted)

    def test_restart_requires_later_generation_and_config(self):
        self.stop()
        exit = self.exit()
        exit.prepare_start(self.stopped)
        bad = self.changed(self.restarted, "StartedAt", self.pin.started_at, state=True)
        with self.assertRaisesRegex(outer.PerimeterRejected, "new generation"):
            exit.record_restarted(bad)
        self.assertFalse((exit.root / gen.RESTARTED).exists())

    def test_current_receipt_rejects_rollback_and_configuration_drift(self):
        exit = self.restart()
        for raw in (self.before, self.changed(self.restarted, "Config", {}),
                    self.changed(self.restarted, "Paused", True, state=True),
                    self.changed(self.restarted, "Pid", 202, state=True),
                    self.changed(self.restarted, "RestartCount", 1)):
            with self.subTest(raw=outer.digest(raw)), self.assertRaises(outer.PerimeterRejected):
                exit.current(raw)

    def test_other_exit_nonce_cannot_consume_existing_handoff(self):
        self.restart()
        other = self.exit(nonce="c"*24)
        with self.assertRaises(outer.PerimeterRejected):
            other.current(self.restarted)

    def test_missing_or_tampered_chain_fails_closed(self):
        exit = self.restart()
        path = exit.root / gen.STOPPED
        row = json.loads(path.read_bytes())
        row["rawSha256"] = "0"*64
        path.write_bytes(outer.canonical(row))
        with self.assertRaises(outer.PerimeterRejected):
            exit.current(self.restarted)

    def test_lost_original_locks_reject_read_and_prepare(self):
        self.stop()
        exit = self.exit()
        self.locks.held = False
        with self.assertRaises(outer.PerimeterRejected):
            exit.prepare_start(self.stopped)
        with self.assertRaises(outer.PerimeterRejected):
            exit.current(self.stopped)

    def test_unrecorded_stop_cannot_be_used_by_exit(self):
        exit = self.exit()
        with self.assertRaises(outer.PerimeterRejected):
            exit.current(self.stopped)
        with self.assertRaises(outer.PerimeterRejected):
            exit.current(self.restarted)


if __name__ == "__main__":
    unittest.main()
