"""R4-P3-B bounded mutation adapter: synthetic state transitions only."""
import dataclasses
import datetime as dt
import hashlib
import hmac
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_outer_perimeter as outer
import sanq_outer_live_authority as auth
import sanq_outer_live_mutations as writer


def timestamp(when):
    return when.astimezone(dt.timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


class FakeSigner:
    def __init__(self):
        self.keys = {"mac": b"synthetic-operator", "approval": b"synthetic-operator",
                     "vm": b"synthetic-vm"}

    def sign(self, role, record):
        raw = outer.canonical(record)
        sig = hmac.new(self.keys[role], raw, hashlib.sha256).digest()
        return auth.SignedOriginal(raw, sig)

    def verify(self, role, raw, signature):
        wanted = hmac.new(self.keys[role], raw, hashlib.sha256).digest()
        if not hmac.compare_digest(wanted, signature):
            raise outer.PerimeterRejected("synthetic signature invalid")
        return None


class FakeLocks:
    def __init__(self):
        self.held = True

    def check(self):
        if not self.held:
            raise outer.PerimeterRejected("both original locks lost")
        return True


class FakeProbe:
    def __init__(self, scope):
        self.scope = scope
        self.links = {
            "api": "/etc/nginx/sites-available/sanq-api.conf",
            "web": "/etc/nginx/sites-available/sanq-web.conf",
        }
        self.files = {"sanq-fi-" + scope.source_sha[:8] + "-api.conf": "9"*64}
        self.clover = True
        self.timers_paused = True
        self.timers_active = False
        self.no_install = True
        self.writers = True

    def inspect(self):
        candidates = {role: "/etc/nginx/sites-available/" +
                      self.scope.candidate_names[role] for role in ("api", "web")}
        originals = {role: "/etc/nginx/sites-available/sanq-" + role + ".conf"
                     for role in ("api", "web")}
        if self.links == originals:
            effective = self.scope.original_effective_sha256
        elif self.links == candidates:
            effective = self.scope.maintenance_effective_sha256
        else:
            effective = "f"*64
        return outer.Observation(
            links=self.links.copy(), candidate_hashes=self.files.copy(),
            effective_sha256=effective,
            clover_container_id=self.scope.clover_container_id,
            clover_running=self.clover,
            locks_held=False, no_formal_installation=self.no_install,
            original_writers_healthy=self.writers,
            timers_paused=self.timers_paused,
            timers_active=self.timers_active)


class FakeOperations:
    def __init__(self, scope, probe):
        self.scope, self.probe = scope, probe
        self.invoked = []
        self.fail = None

    def _action(self, key):
        self.invoked.append(key)
        if self.fail == key:
            raise RuntimeError("injected unknown operation " + key)

    def create_candidate(self, leaf, raw):
        self._action("candidate-"+leaf)
        self.probe.files[leaf] = outer.digest(raw)

    def private_preview(self, scope, raw):
        self._action("private-preview")
        return scope.maintenance_effective_sha256

    def replace_link(self, role, target):
        self._action("link-"+role)
        self.probe.links[role] = target

    def nginx_syntax(self):
        self._action("syntax")

    def nginx_reload(self):
        self._action("reload")

    def verify_worker_drain(self):
        self._action("drain")
        return True

    def stop_clover(self, identity):
        self._action("stop")
        self.probe.clover = False

    def start_clover(self, identity):
        self._action("start")
        self.probe.clover = True

    def verify_origin(self):
        self._action("origin")
        return True

    def verify_public(self):
        self._action("public")
        return True


class ReadOnlyReviewer:
    """Separate read-only classifier; NEVER confers writer authority."""
    def __init__(self, scope, probe, locks):
        self.scope, self.probe, self.locks = scope, probe, locks

    def guard(self, scope):
        if scope != self.scope:
            raise outer.PerimeterRejected("review scope drift")
        self.locks.check()

    def observe(self):
        self.guard(self.scope)
        return dataclasses.replace(self.probe.inspect(), locks_held=True)


class ControlledOperationTests(unittest.TestCase):
    def setUp(self):
        self.now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
        self.scope = outer.Scope(
            source_sha="f8d971c54d2d68949d5a718adbd46fd0fc063688",
            retention_id="1"*64, round_id="a"*24,
            protection_sha256="2"*64,
            original_effective_sha256="3"*64,
            maintenance_effective_sha256="4"*64,
            clover_container_id="5"*64,
            window_start_utc=timestamp(self.now-dt.timedelta(minutes=3)),
            window_end_utc=timestamp(self.now+dt.timedelta(hours=2)))
        self.raw = {"api": b"server { return 503; }\n",
                    "web": b"server { return 503; }\n"}
        self.candidate_sha = {r: outer.digest(self.raw[r]) for r in self.raw}
        self.probe = FakeProbe(self.scope)
        self.operations = FakeOperations(self.scope, self.probe)
        self.locks = FakeLocks()
        self.signer = FakeSigner()
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.workspace = Path(self.temp.name)
        self.roundroot = self.workspace / "p2-round"

    def bound(self, action="isolate", review=None):
        stamp_now = timestamp(self.now-dt.timedelta(minutes=1))
        stamp_later = timestamp(self.now+dt.timedelta(minutes=10))
        mac_nonce = "c"*24
        mac = self.signer.sign("mac", {
            "kind": auth.KINDS["mac"], "scopeSha256": self.scope.sha256,
            "nonce": mac_nonce, "sourceSha": self.scope.source_sha,
            "retentionId": self.scope.retention_id,
            "protectionSha256": self.scope.protection_sha256,
            "createdUtc": stamp_now, "expiresUtc": stamp_later,
            "sshHostKeySha256": "6"*64,
            "startAuthorized": False, "canExecute": False})
        vm = self.signer.sign("vm", {
            "kind": auth.KINDS["vm"], "scopeSha256": self.scope.sha256,
            "nonce": mac_nonce, "macIntentSha256": outer.digest(mac.raw),
            "protectionSha256": self.scope.protection_sha256,
            "vmInstanceId": "Sanq-AWS",
            "vmEvidenceSha256": "7"*64,
            "cloverBaselineSha256": "8"*64,
            "candidateSha256": self.candidate_sha.copy(),
            "createdUtc": stamp_now, "expiresUtc": stamp_later,
            "startAuthorized": False, "canExecute": False})
        approval = self.signer.sign("approval", {
            "kind": auth.KINDS["approval"], "scopeSha256": self.scope.sha256,
            "nonce": ("d"*24 if action == "exit" else mac_nonce),
            "macIntentSha256": outer.digest(mac.raw),
            "vmWitnessSha256": outer.digest(vm.raw),
            "candidateSha256": self.candidate_sha.copy(), "action": action,
            "reviewSha256": outer.digest(outer.canonical(review)) if review else None,
            "createdUtc": stamp_now, "expiresUtc": stamp_later,
            "startAuthorized": False, "canExecute": False})
        grant = auth.bind_signed_round(
            self.scope, mac, vm, approval, self.signer,
            expected_ssh_host_key_sha256="6"*64,
            expected_vm_instance_id="Sanq-AWS", review=review, now=self.now)
        root = self.workspace / ("admission-"+action)
        auth.persist_admission(self.scope, grant, root)
        return grant, root

    def host(self, action="isolate", review=None):
        grant, original_root = self.bound(action, review)
        return writer.AuthorizedHost(self.scope, grant, self.locks,
                                     self.probe, self.operations, original_root)

    def originals(self):
        return {r: "/etc/nginx/sites-available/sanq-" + r + ".conf"
                for r in ("api", "web")}

    def candidates(self):
        return {r: "/etc/nginx/sites-available/" + self.scope.candidate_names[r]
                for r in ("api", "web")}

    def isolate(self, host):
        return outer.isolate(self.scope, self.roundroot, self.originals(),
                             self.candidates(), self.raw, host)

    def test_real_isolation_state_machine_with_bounded_synthetic_ops(self):
        host = self.host()
        output = self.isolate(host)
        self.assertEqual(output, host.observe().sha256)
        self.assertEqual(self.probe.links, self.candidates())
        self.assertFalse(self.probe.clover)
        self.assertTrue(host.observe().old_workers_drained)
        self.assertTrue(host.observe().origin_ok)
        self.assertTrue(host.observe().public_ok)
        self.assertFalse(writer.live_mutation_enabled(self.scope))
        with outer.Journal(self.roundroot) as journal:
            receipt = journal.read("isolation-complete.json")
            self.assertFalse(receipt["canExecute"])
            self.assertFalse(receipt["readyToInstall"])

    def test_unknown_mutation_is_consumed_even_if_operator_retries(self):
        host = self.host()
        self.operations.fail = "candidate-" + self.scope.candidate_names["api"]
        with self.assertRaises(RuntimeError):
            host.create_candidate(self.scope.candidate_names["api"], self.raw["api"])
        self.operations.fail = None
        with self.assertRaisesRegex(outer.PerimeterRejected, "consumed"):
            host.create_candidate(self.scope.candidate_names["api"], self.raw["api"])

    def test_wrong_candidate_digest_or_link_target_refused_before_ops(self):
        host = self.host()
        with self.assertRaisesRegex(outer.PerimeterRejected, "signed approval"):
            host.create_candidate(self.scope.candidate_names["api"], b"malicious\n")
        with self.assertRaisesRegex(outer.PerimeterRejected, "outside"):
            host.replace_link("api", self.originals()["api"])
        self.assertEqual(self.operations.invoked, [])

    def test_locks_loss_prevents_any_new_mutation(self):
        host = self.host()
        self.locks.held = False
        with self.assertRaisesRegex(outer.PerimeterRejected, "locks"):
            host.create_candidate(self.scope.candidate_names["api"], self.raw["api"])
        self.assertEqual(self.operations.invoked, [])

    def test_running_formal_install_or_timer_drift_prevents_isolation(self):
        host = self.host()
        self.probe.no_install = False
        with self.assertRaisesRegex(outer.PerimeterRejected, "baseline"):
            host.guard(self.scope)
        self.probe.no_install = True
        self.probe.timers_paused = False
        with self.assertRaisesRegex(outer.PerimeterRejected, "timers"):
            host.guard(self.scope)

    def test_signed_admission_receipt_drift_disables_writer(self):
        host = self.host()
        with outer.Journal(host.admission_root) as journal:
            journal.append("unexpected.json", {"bad": True})
        with self.assertRaises(outer.PerimeterRejected):
            host.guard(self.scope)

    def test_isolate_grant_cannot_start_clover_or_approve_exit(self):
        host = self.host()
        with self.assertRaises(outer.PerimeterRejected):
            host.start_clover(self.scope.clover_container_id)
        with self.assertRaises(outer.PerimeterRejected):
            auth.independent_exit_approval(host.grant,
                {"kind": "exit", "scopeSha256": self.scope.sha256})

    def test_independent_exit_is_bound_to_fresh_review_and_consumed_mac(self):
        isolator = self.host()
        self.isolate(isolator)
        reviewer = ReadOnlyReviewer(self.scope, self.probe, self.locks)
        with outer.Journal(self.roundroot) as journal:
            review = outer.review_exit(self.scope, journal, reviewer)
        self.assertEqual(review["classification"], "ISOLATED")
        exit_host = self.host(action="exit", review=review)
        signed_claim = auth.independent_exit_approval(exit_host.grant, review)
        with outer.Journal(self.roundroot) as journal:
            exit_root = outer.safe_exit(self.scope, journal, review,
                                        signed_claim, exit_host)
        self.assertEqual(self.probe.links, self.originals())
        self.assertTrue(self.probe.clover)
        with outer.Journal(exit_root) as receipt:
            self.assertFalse(receipt.read("perimeter-restored.json")["readyForBusiness"])
        with self.assertRaises(outer.PerimeterRejected):
            outer.verify_business(self.scope, exit_root, exit_host)
        self.probe.timers_paused = False
        self.probe.timers_active = True
        outer.verify_business(self.scope, exit_root, exit_host)
        with outer.Journal(exit_root) as receipt:
            self.assertEqual(receipt.read("business-verified.json")["outcome"],
                             "PERIMETER_BUSINESS_CHECKS_PASSED")
        self.assertEqual(self.operations.invoked.count("start"), 1)

    def test_live_posix_and_process_writer_is_hard_closed(self):
        grant, original_root = self.bound()
        fake_original_lease = object.__new__(writer.OriginalLockLease)
        candidate = writer.BoundedLinuxMutations(self.scope, grant,
                                                  fake_original_lease, original_root, self.roundroot)
        self.assertFalse(writer.live_mutation_enabled(self.scope))
        with self.assertRaisesRegex(outer.PerimeterRejected, "LIVE_WRITE_NOT_AUTHORIZED"):
            candidate.create_candidate(self.scope.candidate_names["api"], self.raw["api"])
        with self.assertRaisesRegex(outer.PerimeterRejected, "LIVE_WRITE_NOT_AUTHORIZED"):
            candidate.nginx_reload()
        with self.assertRaisesRegex(outer.PerimeterRejected, "LIVE_WRITE_NOT_AUTHORIZED"):
            candidate.stop_clover(self.scope.clover_container_id)
        for method in (candidate.verify_worker_drain, candidate.verify_origin,
                       candidate.verify_public):
            with self.assertRaisesRegex(outer.PerimeterRejected, "LIVE_WRITE_NOT_AUTHORIZED"):
                method()

    def test_full_nginx_private_preview_projection_is_exact_and_readonly(self):
        originals = {"api": b"server { return 200; }\\n",
                     "web": b"server { return 201; }\\n"}
        staged = {"api": b"server { return 503; }\\n",
                  "web": b"server { return 504; }\\n"}
        dump = b"# config api\\n" + originals["api"] + b"# config web\\n" + originals["web"]
        expected = dump.replace(originals["api"], staged["api"], 1).replace(
            originals["web"], staged["web"], 1)
        scope = dataclasses.replace(
            self.scope,
            original_effective_sha256=outer.digest(dump),
            maintenance_effective_sha256=outer.digest(expected))
        self.assertEqual(writer._predict_private_effective(scope, dump, originals, staged),
                         outer.digest(expected))
        with self.assertRaises(outer.PerimeterRejected):
            writer._predict_private_effective(scope, dump + originals["api"],
                                              originals, staged)
        with self.assertRaises(outer.PerimeterRejected):
            writer._predict_private_effective(scope, dump, originals,
                                              dict(staged, api=b"malicious\\n"))

    def test_exact_live_write_command_allowlist_never_targets_other_ids(self):
        exact_stop = (*writer.DOCKER, "stop", "-t", "30",
                      self.scope.clover_container_id)
        exact_start = (*writer.DOCKER, "start", self.scope.clover_container_id)
        self.assertTrue(writer._allowed_write_argv(self.scope, "isolate", exact_stop))
        self.assertTrue(writer._allowed_write_argv(self.scope, "exit", exact_start))
        self.assertFalse(writer._allowed_write_argv(self.scope, "exit", exact_stop))
        self.assertFalse(writer._allowed_write_argv(self.scope, "isolate", exact_start))
        for argv in ((*writer.DOCKER, "stop", "-t", "30", "f"*64),
                     (*writer.DOCKER, "rm", self.scope.clover_container_id),
                     ("/usr/bin/systemctl", "start", "nginx.service"),
                     ("/usr/sbin/nginx", "-s", "reload")):
            with self.subTest(argv=argv):
                self.assertFalse(writer._allowed_write_argv(self.scope, "isolate", argv))

    def test_real_writer_cannot_be_paired_with_fake_lock_or_probe(self):
        grant, admission_root = self.bound()
        fake_original_lease = object.__new__(writer.OriginalLockLease)
        linux = writer.BoundedLinuxMutations(
            self.scope, grant, fake_original_lease,
            admission_root, self.roundroot)
        with self.assertRaisesRegex(outer.PerimeterRejected, "identical"):
            writer.AuthorizedHost(self.scope, grant, self.locks, self.probe,
                                  linux, admission_root)

    def test_operations_stop_at_private_preview_when_live_backend_is_unreviewed(self):
        grant, root = self.bound()
        fake_original_lease = object.__new__(writer.OriginalLockLease)
        candidate = writer.BoundedLinuxMutations(self.scope, grant, fake_original_lease, root, self.roundroot)
        with self.assertRaisesRegex(outer.PerimeterRejected, "LIVE_WRITE_NOT_AUTHORIZED"):
            candidate.private_preview(self.scope, self.raw)


if __name__ == "__main__":
    unittest.main()
