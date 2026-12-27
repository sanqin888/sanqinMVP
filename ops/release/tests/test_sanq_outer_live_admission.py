"""R4-P3-B signed Mac/VM/approval binding: synthetic signer only, no production keys."""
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


def stamp(when):
    return when.astimezone(dt.timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


class SyntheticVerifier:
    """Synthetic only: distinct test secrets deliberately never deployed."""
    keys = {"mac": b"test-mac", "vm": b"test-vm", "approval": b"test-mac"}

    def sign(self, role, value):
        raw = outer.canonical(value)
        sig = hmac.new(self.keys[role], raw, hashlib.sha256).digest()
        return auth.SignedOriginal(raw, sig)

    def verify(self, role, raw, signature):
        wanted = hmac.new(self.keys[role], raw, hashlib.sha256).digest()
        if not hmac.compare_digest(wanted, signature):
            raise outer.PerimeterRejected("independent signer invalid")
        return None


class IndependentAdmissionTests(unittest.TestCase):
    def setUp(self):
        self.now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
        self.scope = outer.Scope(
            source_sha="f8d971c54d2d68949d5a718adbd46fd0fc063688",
            retention_id="1" * 64, round_id="2"*24,
            protection_sha256="3"*64, original_effective_sha256="4"*64,
            maintenance_effective_sha256="5"*64,
            clover_container_id="6"*64,
            window_start_utc=stamp(self.now - dt.timedelta(minutes=5)),
            window_end_utc=stamp(self.now + dt.timedelta(hours=2)))
        self.verifier = SyntheticVerifier()
        self.host_key = "7"*64
        self.candidates = {"api": "8"*64, "web": "9"*64}
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.receipt = Path(self.temp.name) / "original-admission"

    def create(self, action="isolate", review=None, *,
               mac_nonce=None, approval_nonce=None):
        mac_nonce = mac_nonce or "a"*24
        approval_nonce = approval_nonce or (mac_nonce if action == "isolate" else "b"*24)
        created, expires = stamp(self.now - dt.timedelta(minutes=1)), stamp(self.now + dt.timedelta(minutes=15))
        m = {"kind": auth.KINDS["mac"], "scopeSha256": self.scope.sha256,
             "nonce": mac_nonce, "sourceSha": self.scope.source_sha,
             "retentionId": self.scope.retention_id,
             "protectionSha256": self.scope.protection_sha256,
             "sshHostKeySha256": self.host_key,
             "createdUtc": created, "expiresUtc": expires,
             "startAuthorized": False, "canExecute": False}
        ms = self.verifier.sign("mac", m)
        v = {"kind": auth.KINDS["vm"], "scopeSha256": self.scope.sha256,
             "nonce": mac_nonce, "macIntentSha256": outer.digest(ms.raw),
             "protectionSha256": self.scope.protection_sha256,
             "vmInstanceId": "Sanq-AWS", "vmEvidenceSha256": "c"*64,
             "cloverBaselineSha256": "d"*64,
             "candidateSha256": self.candidates.copy(),
             "createdUtc": created, "expiresUtc": expires,
             "startAuthorized": False, "canExecute": False}
        vs = self.verifier.sign("vm", v)
        a = {"kind": auth.KINDS["approval"],
             "scopeSha256": self.scope.sha256, "nonce": approval_nonce,
             "macIntentSha256": outer.digest(ms.raw),
             "vmWitnessSha256": outer.digest(vs.raw),
             "candidateSha256": self.candidates.copy(), "action": action,
             "reviewSha256": outer.digest(outer.canonical(review)) if review else None,
             "createdUtc": created, "expiresUtc": expires,
             "startAuthorized": False, "canExecute": False}
        aps = self.verifier.sign("approval", a)
        return [ms, vs, aps]

    def bind(self, parts, review=None, *, verifier=None, now=None):
        return auth.bind_signed_round(
            self.scope, *parts, verifier or self.verifier,
            expected_ssh_host_key_sha256=self.host_key,
            expected_vm_instance_id="Sanq-AWS", review=review,
            now=now or self.now)

    def test_signed_source_mac_vm_and_operator_bind_to_one_round(self):
        grant = self.bind(self.create())
        self.assertEqual(grant.action, "isolate")
        self.assertEqual(grant.candidate_sha256, self.candidates)
        self.assertEqual(grant.clover_baseline_sha256, "d"*64)
        self.assertEqual(grant.nonce, "a"*24)
        self.assertIsNone(grant.review_sha256)
        self.assertTrue(auth.recheck_grant(self.scope, grant, "isolate", now=self.now) is None)

    def test_untrusted_duplicate_key_or_false_install_flags_block(self):
        parts = self.create()
        raw = parts[0].raw.replace(b'"nonce":', b'"nonce":"wrong","nonce":')
        with self.assertRaises(outer.PerimeterRejected):
            self.bind([self.verifier.sign("mac", {"bad": True}), *parts[1:]])
        with self.assertRaises(outer.PerimeterRejected):
            self.bind([auth.SignedOriginal(raw, parts[0].signature), *parts[1:]])
        altered = outer.canonical(dict(__import__("json").loads(parts[0].raw),
                                        startAuthorized=True))
        with self.assertRaises(outer.PerimeterRejected):
            self.bind([auth.SignedOriginal(altered, parts[0].signature), *parts[1:]])

    def test_broken_signature_or_cross_role_signature_fails(self):
        parts = self.create()
        tampered = auth.SignedOriginal(parts[0].raw, b"bad-signature")
        with self.assertRaisesRegex(outer.PerimeterRejected, "signer"):
            self.bind([tampered, *parts[1:]])
        tampered = self.verifier.sign("vm", __import__("json").loads(parts[0].raw))
        with self.assertRaisesRegex(outer.PerimeterRejected, "signer"):
            self.bind([tampered, *parts[1:]])

    def test_mac_vm_nonce_or_vm_witness_hash_mismatch(self):
        parts = self.create()
        v = __import__("json").loads(parts[1].raw)
        v["nonce"] = "d"*24
        with self.assertRaisesRegex(outer.PerimeterRejected, "nonce"):
            self.bind([parts[0], self.verifier.sign("vm", v), parts[2]])
        v["nonce"] = "a"*24
        v["macIntentSha256"] = "0"*64
        with self.assertRaisesRegex(outer.PerimeterRejected, "Mac original"):
            self.bind([parts[0], self.verifier.sign("vm", v), parts[2]])

    def test_tampered_candidate_digests_are_rejected(self):
        parts = self.create()
        vm = __import__("json").loads(parts[1].raw)
        vm["candidateSha256"]["api"] = "0"*64
        with self.assertRaisesRegex(outer.PerimeterRejected, "candidate"):
            self.bind([parts[0], self.verifier.sign("vm", vm), parts[2]])

    def test_vm_signature_must_bind_clover_baseline(self):
        for value in (None, "short", "z"*64):
            parts = self.create()
            vm = __import__("json").loads(parts[1].raw)
            if value is None:
                del vm["cloverBaselineSha256"]
            else:
                vm["cloverBaselineSha256"] = value
            parts[1] = self.verifier.sign("vm", vm)
            approval = __import__("json").loads(parts[2].raw)
            approval["vmWitnessSha256"] = outer.digest(parts[1].raw)
            parts[2] = self.verifier.sign("approval", approval)
            with self.subTest(value=value), self.assertRaises(outer.PerimeterRejected):
                self.bind(parts)

    def test_expired_operator_approval_or_window_blocks(self):
        parts = self.create()
        with self.assertRaises(outer.PerimeterRejected):
            self.bind(parts, now=self.now + dt.timedelta(hours=3))
        with self.assertRaises(outer.PerimeterRejected):
            auth.recheck_grant(self.scope, self.bind(parts), "isolate",
                               now=self.now + dt.timedelta(hours=3))

    def test_signed_exit_must_have_distinct_nonce_and_review_hash(self):
        review = {"kind": "sanq-perimeter-exit-review",
                  "scopeSha256": self.scope.sha256, "classification": "LINK_PARTIAL"}
        parts = self.create(action="exit", review=review)
        grant = self.bind(parts, review)
        self.assertEqual(grant.action, "exit")
        approval = auth.independent_exit_approval(grant, review)
        self.assertEqual(approval["exitNonce"], "b"*24)
        self.assertTrue(approval["approvedForSafeExit"])
        with self.assertRaises(outer.PerimeterRejected):
            self.bind(parts, dict(review, classification="UNKNOWN"))
        bad = self.create(action="exit", review=review,
                          approval_nonce="a"*24)
        with self.assertRaisesRegex(outer.PerimeterRejected, "new independent"):
            self.bind(bad, review)

    def test_admission_record_is_create_only_and_exact_on_readback(self):
        grant = self.bind(self.create())
        auth.persist_admission(self.scope, grant, self.receipt)
        self.assertTrue(auth.verify_admission_receipt(self.scope, grant, self.receipt))
        with self.assertRaises(FileExistsError):
            auth.persist_admission(self.scope, grant, self.receipt)
        with outer.Journal(self.receipt) as journal:
            journal.append("unknown.json", {"present": True})
        with self.assertRaises(outer.PerimeterRejected):
            auth.verify_admission_receipt(self.scope, grant, self.receipt)

    def test_forged_grant_without_verifier_seal_is_rejected(self):
        grant = self.bind(self.create())
        values = dataclasses.asdict(grant)
        values.pop("_seal")
        with self.assertRaises(outer.PerimeterRejected):
            auth.BoundGrant(**values)

    def test_independent_exit_review_does_not_mint_install_authority(self):
        review = {"kind": "sanq-perimeter-exit-review",
                  "scopeSha256": self.scope.sha256, "classification": "ISOLATED"}
        grant = self.bind(self.create(action="exit", review=review), review)
        root = Path(self.temp.name) / "exit-admission"
        auth.persist_admission(self.scope, grant, root)
        self.assertTrue(auth.verify_admission_receipt(self.scope, grant, root))
        for wrong in ("isolate", "install", "start"):
            with self.assertRaises(outer.PerimeterRejected):
                auth.recheck_grant(self.scope, grant, wrong, now=self.now)


if __name__ == "__main__":
    unittest.main()
