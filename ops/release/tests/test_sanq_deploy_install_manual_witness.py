"""FI-MAC-1B8 human CloudShell witness: offline-only, zero privileged execution."""
import copy
import hashlib
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_install_manual_witness as manual
import sanq_install_frames as frames
import test_sanq_deploy_install_frames as fixture
import test_sanq_deploy_install_evidence as evidence_fixture


class ManualWitnessReviewTests(unittest.TestCase):
    def setUp(self):
        self.review = evidence_fixture.request_round()
        target = fixture.target()
        self.sts = {
            "Account": target["accountId"],
            "Arn": "arn:aws:iam::" + target["accountId"] + ":user/sanq-operator",
            "UserId": "AIDAEXAMPLE",
        }
        self.instance = {"instance": copy.deepcopy(target["instance"])}
        self.snapshot = {
            "instanceSnapshot": copy.deepcopy(
                evidence_fixture.reply(self.review)["evidence"]["instanceSnapshot"])
        }
        self.window_start = "2026-10-31T15:00:00.000000Z"
        self.window_end = "2026-10-31T15:20:00.000000Z"
        self.observed_at = evidence_fixture.OBSERVED

    @staticmethod
    def raw(value):
        return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode("utf-8")

    def raw_aws(self):
        return (self.raw(self.sts), self.raw(self.instance), self.raw(self.snapshot))

    def packet(self):
        sts, instance, snapshot = self.raw_aws()
        fields = {key: self.review.snap[key] for key in (
            "intentSha256", "writersSha256", "archiveSha256", "receiptSha256")}
        return {
            "schemaVersion": 1,
            "kind": "sanq-fi-mac-manual-witness-review",
            "method": "aws-console-cloudshell-human-v1",
            "sourceSha": fixture.SRC,
            "retentionId": fixture.RET,
            "installationId": fixture.INSTALL,
            "challenge": fixture.CHALLENGE,
            "targetInputSha256": self.review.target_sha,
            **fields,
            "accountId": self.review.target["accountId"],
            "region": self.review.target["region"],
            "instanceName": self.review.target["instanceName"],
            "instanceArn": self.review.target["instanceArn"],
            "snapshotName": "sanq-runtime-" + fixture.CHALLENGE,
            "snapshotArn": fixture.SNAP_ARN,
            "operatorIamArn": self.sts["Arn"],
            "windowStartUtc": self.window_start,
            "windowEndUtc": self.window_end,
            "witnessedAtUtc": self.observed_at,
            "stsPayloadSha256": hashlib.sha256(sts).hexdigest(),
            "instancePayloadSha256": hashlib.sha256(instance).hexdigest(),
            "snapshotPayloadSha256": hashlib.sha256(snapshot).hexdigest(),
            "operatorSawAwsConsole": True,
            "operatorSawCloudShell": True,
            "operatorConfirmedMfa": True,
            "operatorConfirmedExactSnapshot": True,
            "operatorConfirmedNoCredentialsExported": True,
            "operatorConfirmedSingleWindow": True,
        }

    def inspect(self, packet=None, *, change=None, aws_parts=None):
        record = self.packet() if packet is None else packet
        if change is not None:
            record = copy.deepcopy(record)
            change(record)
        # Each subtest gets a distinct one-shot VM review; a failed round is
        # never reused simply to obtain a second expected exception.
        reviewer = manual.ManualWitnessReview(evidence_fixture.request_round())
        parts = self.raw_aws() if aws_parts is None else aws_parts
        return reviewer, reviewer.inspect(
            frames._canonical(record),
            sts_raw=parts[0], instance_raw=parts[1], snapshot_raw=parts[2])

    def test_matching_packet_only_reports_claim_never_authorizes(self):
        reviewer, response = self.inspect()
        self.assertTrue(reviewer.finished)
        self.assertEqual(response["outcome"], "MANUAL_WITNESS_CLAIM_STRUCTURALLY_REVIEWED")
        self.assertEqual(response["challenge"], fixture.CHALLENGE)
        self.assertEqual(response["installationId"], fixture.INSTALL)
        self.assertEqual(response["retentionId"], fixture.RET)
        self.assertEqual(response["claimedSnapshotArn"], fixture.SNAP_ARN)
        self.assertTrue(response["manualWitnessClaimStructurallyMatched"])
        for key in ("awsOriginAuthenticated", "operatorSessionAuthenticated",
                    "manualAttestationAuthorizedForProduction", "snapshotAvailable",
                    "offHostRetentionConfirmed", "readyToInstall", "canExecute",
                    "installationComplete", "restoreProven", "remoteOperationPerformed"):
            self.assertIs(response[key], False)
        self.assertNotIn("UserId", response)

    def test_replay_rejected_in_same_review_and_no_automatic_next_attempt(self):
        reviewer = manual.ManualWitnessReview(self.review)
        packet = frames._canonical(self.packet())
        values = self.raw_aws()
        reviewer.inspect(packet, sts_raw=values[0], instance_raw=values[1],
                         snapshot_raw=values[2])
        with self.assertRaises(manual.ManualWitnessRejected):
            reviewer.inspect(packet, sts_raw=values[0], instance_raw=values[1],
                             snapshot_raw=values[2])

    def test_wrong_exact_transaction_target_source_and_hash_fail_closed(self):
        invalid = (
            ("sourceSha", "f" * 40),
            ("retentionId", "f" * 64),
            ("installationId", "f" * 64),
            ("challenge", "f" * 64),
            ("targetInputSha256", "f" * 64),
            ("intentSha256", "f" * 64),
            ("writersSha256", "f" * 64),
            ("archiveSha256", "f" * 64),
            ("receiptSha256", "f" * 64),
            ("accountId", "999999999999"),
            ("region", "us-east-1"),
            ("instanceName", "not-this-vm"),
            ("instanceArn", "arn:aws:lightsail:ca-central-1:123456789012:Instance/other"),
            ("snapshotName", "Sanq-AWS-1795323254"),
            ("snapshotArn", "arn:aws:lightsail:ca-central-1:123456789012:InstanceSnapshot/wrong"),
            ("operatorIamArn", "arn:aws:iam::123456789012:root"),
            ("stsPayloadSha256", "f" * 64),
            ("instancePayloadSha256", "f" * 64),
            ("snapshotPayloadSha256", "f" * 64),
            ("kind", "other"),
            ("method", "some-shell"),
            ("schemaVersion", True),
        )
        for key, wrong in invalid:
            with self.subTest(field=key):
                fresh = evidence_fixture.request_round()
                packet = self.packet()
                packet[key] = wrong
                reviewer = manual.ManualWitnessReview(fresh)
                values = self.raw_aws()
                with self.assertRaises(frames.FrameRejected):
                    reviewer.inspect(frames._canonical(packet), sts_raw=values[0],
                                     instance_raw=values[1], snapshot_raw=values[2])
                self.assertTrue(reviewer.failed)
                self.assertTrue(fresh.failed)

    def test_empty_false_and_numeric_witness_confirmation_rejected(self):
        for name in (
            "operatorSawAwsConsole", "operatorSawCloudShell",
            "operatorConfirmedMfa", "operatorConfirmedExactSnapshot",
            "operatorConfirmedNoCredentialsExported", "operatorConfirmedSingleWindow",
        ):
            for value in (False, 1, "true", None):
                with self.subTest(key=name, value=value):
                    packet = self.packet()
                    packet[name] = value
                    with self.assertRaises(frames.FrameRejected):
                        self.inspect(packet=packet)

    def test_no_extra_authority_or_missing_required_fields(self):
        record = self.packet()
        for key in ("awsOriginAuthenticated", "readyToInstall",
                    "canExecute", "signedAwsReceipt", "manualApprovedForProduction"):
            with self.subTest(extra=key):
                packet = copy.deepcopy(record)
                packet[key] = True
                with self.assertRaises(frames.FrameRejected):
                    self.inspect(packet=packet)
        for key in ("operatorConfirmedMfa", "snapshotArn", "windowStartUtc"):
            with self.subTest(missing=key):
                packet = copy.deepcopy(record)
                packet.pop(key)
                with self.assertRaises(frames.FrameRejected):
                    self.inspect(packet=packet)

    def test_sts_principal_does_not_match_expressly_reviewed_operator(self):
        source = self.raw_aws()
        for other in (
            "arn:aws:iam::123456789012:user/other-user",
            "arn:aws:iam::123456789012:root",
            "arn:aws:sts::123456789012:assumed-role/admin/some-session",
        ):
            with self.subTest(arn=other):
                sts = copy.deepcopy(self.sts)
                sts["Arn"] = other
                values = (self.raw(sts), source[1], source[2])
                packet = self.packet()
                packet["stsPayloadSha256"] = hashlib.sha256(values[0]).hexdigest()
                with self.assertRaises(frames.FrameRejected):
                    self.inspect(packet=packet, aws_parts=values)

    def test_snapshot_content_is_not_old_auto_pending_or_other_instance(self):
        for change in (
            lambda x: x.update(name="Sanq-AWS-1795323254"),
            lambda x: x.update(isFromAutoSnapshot=True),
            lambda x: x.update(state="pending"),
            lambda x: x.update(fromInstanceName="SanQ-G3-LAB-20261205"),
            lambda x: x.update(createdAt="2026-10-31T14:59:59.000000Z"),
        ):
            with self.subTest(change=change):
                snapshot = copy.deepcopy(self.snapshot)
                change(snapshot["instanceSnapshot"])
                values = (self.raw(self.sts), self.raw(self.instance), self.raw(snapshot))
                packet = self.packet()
                packet["snapshotPayloadSha256"] = hashlib.sha256(values[2]).hexdigest()
                with self.assertRaises(frames.FrameRejected):
                    self.inspect(packet=packet, aws_parts=values)

    def test_utc_window_is_bounded_and_cannot_precede_challenge(self):
        for field, bad in (
            ("windowStartUtc", "2026-10-31T15:03:00.000000Z"),
            ("windowStartUtc", "2026-10-31T10:00:00.000000Z"),
            ("windowEndUtc", "2026-10-31T15:02:02.000000Z"),
            ("windowEndUtc", "2026-10-31T16:01:00.000000Z"),
            ("windowEndUtc", "2026-10-31T14:59:00.000000Z"),
            ("witnessedAtUtc", "2026-10-31T15:01:00.000000Z"),
            ("windowEndUtc", "2026-10-31T15:05:00.000000+02:00"),
        ):
            with self.subTest(field=field, bad=bad):
                value = self.packet()
                value[field] = bad
                with self.assertRaises(frames.FrameRejected):
                    self.inspect(packet=value)

    def test_noncanonical_duplicate_oversize_or_missing_aws_is_rejected(self):
        values = self.raw_aws()
        valid = frames._canonical(self.packet())
        bad = (valid.rstrip(b"\n"), b"[]\n", b'{"schemaVersion":1,"schemaVersion":1}\n',
               b'{"schemaVersion":NaN}\n', b"x" * (16 * 1024 + 1))
        for v in bad:
            with self.subTest(length=len(v)):
                fresh = evidence_fixture.request_round()
                reviewer = manual.ManualWitnessReview(fresh)
                with self.assertRaises(frames.FrameRejected):
                    reviewer.inspect(v, sts_raw=values[0], instance_raw=values[1],
                                     snapshot_raw=values[2])
                self.assertTrue(fresh.failed)
        for i in range(3):
            aws_values = list(values)
            aws_values[i] = b'{}\n'
            with self.subTest(aws_index=i), self.assertRaises(frames.FrameRejected):
                self.inspect(aws_parts=aws_values)

    def test_out_of_order_or_failed_review_does_not_create_manual_authority(self):
        early = frames.Review(fixture.SRC, fixture.RET, frames._canonical(fixture.target()))
        with self.assertRaises(manual.ManualWitnessRejected):
            manual.ManualWitnessReview(early)
        self.review.failed = True
        with self.assertRaises(manual.ManualWitnessRejected):
            manual.ManualWitnessReview(self.review)

    def test_not_exposed_to_any_live_or_public_submitter(self):
        import sanq_install
        import sanq_install_peer
        import sanq_install_live
        self.assertFalse(hasattr(manual, "main"))
        self.assertFalse(hasattr(manual, "open_live"))
        self.assertFalse(hasattr(manual, "submit"))
        for module in (sanq_install, sanq_install_peer, sanq_install_live):
            self.assertNotIn("sanq_install_manual_witness",
                             Path(module.__file__).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
