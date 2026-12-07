"""Offline decision originals: no live transport, AWS or privileged actions."""
import datetime as dt
import hashlib
import os
from pathlib import Path
import stat
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_install_manual_admission as admission
import sanq_install_frames as frames
import test_sanq_deploy_install_manual_witness as fixture
import test_sanq_deploy_install_evidence as evidence_fixture


@unittest.skipIf(os.geteuid() == 0, "Mac decision storage must run unprivileged")
class ManualAdmissionTests(unittest.TestCase):
    def setUp(self):
        self.fixture = fixture.ManualWitnessReviewTests()
        self.fixture.setUp()
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.directory = str(Path(self.temp.name).resolve())
        self.review = self.fixture.review
        self.raw = frames._canonical(self.fixture.packet())
        self.leaf = Path(self.directory) / ("manual-admission-" + self.review.installation + ".json")
        self.now = dt.datetime(2026, 10, 31, 15, 3, tzinfo=dt.timezone.utc)

    def retain(self, **changes):
        sts, instance, snapshot = self.fixture.raw_aws()
        args = dict(sts_raw=sts, instance_raw=instance, snapshot_raw=snapshot,
                    directory=self.directory, decision="APPROVE",
                    confirmed_witness_sha256=hashlib.sha256(self.raw).hexdigest(),
                    operator_confirmed_off_host=True)
        args.update(changes)
        # Patch only now(), preserving the real datetime parser used by witness.
        with mock.patch.object(admission.dt, "datetime", wraps=dt.datetime) as clock:
            clock.now.return_value = self.now
            return admission.retain_decision(self.review, self.raw, **args)

    def test_exact_original_and_observation_never_authorize(self):
        result = self.retain()
        raw = self.leaf.read_bytes()
        record = frames._frame(raw, 16 * 1024)
        self.assertEqual(record["decision"], "APPROVE")
        self.assertEqual(record["witnessInputSha256"], hashlib.sha256(self.raw).hexdigest())
        for key in ("sourceSha", "retentionId", "installationId", "challenge",
                    "instanceArn", "operatorIamArn", "stsPayloadSha256",
                    "instancePayloadSha256", "snapshotPayloadSha256"):
            self.assertEqual(record[key], self.fixture.packet()[key])
        self.assertEqual(result["manualAdmissionDecisionDigest"], hashlib.sha256(raw).hexdigest())
        self.assertEqual(stat.S_IMODE(self.leaf.stat().st_mode), 0o600)
        self.assertTrue(result["localDecisionDurable"])
        self.assertTrue(self.review.failed)
        for key in ("awsOriginAuthenticated", "operatorSessionAuthenticated",
                    "manualAttestationAuthorizedForProduction", "snapshotAvailable",
                    "offHostRetentionConfirmed", "readyToInstall", "canExecute",
                    "installationComplete", "restoreProven", "remoteOperationPerformed",
                    "trustedTimeProven"):
            self.assertIs(result[key], False)
        with self.assertRaises(frames.FrameRejected):
            self.retain()
        self.review = evidence_fixture.request_round()
        with self.assertRaises(FileExistsError):
            self.retain(decision="REJECT")
        self.assertEqual(self.leaf.read_bytes(), raw)

    def test_reject_is_durable_and_cannot_be_changed_to_approve(self):
        self.assertEqual(self.retain(decision="REJECT")["decision"], "REJECT")
        raw = self.leaf.read_bytes()
        self.review = evidence_fixture.request_round()
        with self.assertRaises(FileExistsError):
            self.retain()
        self.assertEqual(self.leaf.read_bytes(), raw)

    def test_invalid_decision_confirmation_and_raw_payload(self):
        for args in ({"decision": True}, {"decision": None},
                     {"confirmed_witness_sha256": "f" * 64},
                     {"operator_confirmed_off_host": 1}, {"sts_raw": b"{}"}):
            with self.subTest(args=args):
                self.review = evidence_fixture.request_round()
                with self.assertRaises(frames.FrameRejected):
                    self.retain(**args)
                self.assertTrue(self.review.failed)
                self.assertFalse(self.leaf.exists())

    def test_expired_or_future_decision_is_rejected(self):
        for hour, minute in ((15, 1), (15, 20), (15, 33)):
            self.review = evidence_fixture.request_round()
            self.now = self.now.replace(hour=hour, minute=minute)
            with self.assertRaises(frames.FrameRejected):
                self.retain()
            self.assertFalse(self.leaf.exists())

    def test_one_hour_claim_does_not_extend_1800_seconds(self):
        packet = self.fixture.packet()
        packet["windowEndUtc"] = "2026-10-31T16:00:00.000000Z"
        self.raw = frames._canonical(packet)
        self.now = self.now.replace(minute=33)
        with self.assertRaises(frames.FrameRejected):
            self.retain()
        self.assertFalse(self.leaf.exists())

    def test_private_directory_and_existing_symlink(self):
        os.chmod(self.directory, 0o755)
        with self.assertRaises(frames.FrameRejected):
            self.retain()
        os.chmod(self.directory, 0o700)
        self.review = evidence_fixture.request_round()
        target = Path(self.directory) / "prior"
        target.write_bytes(b"prior")
        self.leaf.symlink_to(target)
        with self.assertRaises(FileExistsError):
            self.retain()
        self.assertEqual(target.read_bytes(), b"prior")

    def test_write_sync_readback_failures_never_allow_retry(self):
        for owner, attr in ((admission.os, "write"), (admission.os, "fsync"),
                            (admission, "_readback")):
            with self.subTest(attr=attr), tempfile.TemporaryDirectory() as directory:
                self.directory = str(Path(directory).resolve())
                self.review = evidence_fixture.request_round()
                with mock.patch.object(owner, attr, side_effect=OSError("injected")):
                    with self.assertRaises(OSError):
                        self.retain()
                self.assertTrue(self.review.failed)
                leaves = list(Path(self.directory).iterdir())
                self.assertEqual(len(leaves), 1)
                original = leaves[0].read_bytes()
                self.review = evidence_fixture.request_round()
                with self.assertRaises(FileExistsError):
                    self.retain()
                self.assertEqual(leaves[0].read_bytes(), original)

    def test_darwin_fullsync_failure_is_not_durable_success(self):
        with (mock.patch.object(admission.sys, "platform", "darwin"),
              mock.patch.object(admission.fcntl, "F_FULLFSYNC", 51, create=True),
              mock.patch.object(admission.fcntl, "fcntl", side_effect=OSError("sync"))):
            with self.assertRaises(OSError):
                self.retain()
        self.assertTrue(self.leaf.exists())
        self.assertTrue(self.review.failed)

    def test_no_live_or_public_consumer(self):
        import sanq_install
        import sanq_install_peer
        import sanq_install_live
        for module in (sanq_install, sanq_install_peer, sanq_install_live):
            self.assertNotIn("sanq_install_manual_admission",
                             Path(module.__file__).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
