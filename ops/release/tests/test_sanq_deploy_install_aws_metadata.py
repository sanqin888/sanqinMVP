"""Offline AWS metadata cross-check fixtures: no CLI, network or credentials."""
import copy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_install_aws_metadata as aws
import sanq_install_frames as frames
import test_sanq_deploy_install_evidence as evidence_fixture
import test_sanq_deploy_install_frames as fixture


_DEFAULT_OBSERVED = object()


class AwsMetadataContractTests(unittest.TestCase):
    def setUp(self):
        self.review = evidence_fixture.request_round()
        target = fixture.target()
        self.sts = {"Account": target["accountId"],
                    "Arn": "arn:aws:sts::" + target["accountId"]
                           + ":assumed-role/operator/session",
                    "UserId": "AROATEST:session"}
        self.instance = {"instance": copy.deepcopy(target["instance"])}
        self.snapshot = {
            "instanceSnapshot": copy.deepcopy(
                evidence_fixture.reply(self.review)["evidence"]["instanceSnapshot"])
        }
        self.seen = evidence_fixture.OBSERVED

    @staticmethod
    def raw(value):
        # AWS CLI pretty JSON, not SanQ canonical; do not claim a signed receipt.
        return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode("utf-8")

    def compare(self, *, sts=None, instance=None, snapshot=None,
                observed_at=_DEFAULT_OBSERVED):
        return aws.compare_metadata(
            self.review,
            self.raw(self.sts if sts is None else sts),
            self.raw(self.instance if instance is None else instance),
            self.raw(self.snapshot if snapshot is None else snapshot),
            observed_at=(self.seen if observed_at is _DEFAULT_OBSERVED
                         else observed_at))

    def test_matching_claims_are_observations_not_aws_authentication(self):
        output = self.compare()
        self.assertEqual(output["outcome"], "CLAIMED_AWS_METADATA_STRUCTURALLY_MATCHED")
        self.assertEqual(output["installationId"], fixture.INSTALL)
        self.assertEqual(output["retentionId"], fixture.RET)
        self.assertEqual(output["claimedSnapshotArn"], fixture.SNAP_ARN)
        self.assertIs(output["metadataCompared"], True)
        for name in ("awsOriginAuthenticated", "operatorSessionAuthenticated",
                     "snapshotAvailable", "offHostRetentionConfirmed",
                     "readyToInstall", "installationComplete", "canExecute",
                     "restoreProven"):
            self.assertIs(output[name], False)
        self.assertNotIn("UserId", output)
        self.assertNotIn("principal", output)

    def test_sts_account_and_principal_identity_mismatches_rejected(self):
        for key, invalid in (
            ("Account", "000000000000"),
            ("Account", 123456789012),
            ("Arn", "arn:aws:iam::000000000000:user/wrong"),
            ("Arn", "arn:aws:s3::" + self.sts["Account"] + ":bucket/x"),
            ("Arn", "not-an-arn"),
            ("UserId", ""),
            ("UserId", None),
        ):
            item = copy.deepcopy(self.sts)
            item[key] = invalid
            with self.subTest(key=key, invalid=invalid), self.assertRaises(
                    aws.AwsMetadataRejected):
                self.compare(sts=item)

    def test_instance_and_system_disk_mismatch_rejected(self):
        for apply in (
            lambda x: x.update(arn="other"),
            lambda x: x.update(name="other"),
            lambda x: x["location"].update(regionName="us-east-1"),
            lambda x: x["hardware"].update(disks=[]),
            lambda x: x["hardware"]["disks"][0].update(isSystemDisk=False),
            lambda x: x["hardware"]["disks"][0].update(isAttached=False),
            lambda x: x["hardware"]["disks"][0].update(sizeInGb=True),
            lambda x: x["hardware"]["disks"][0].update(path="/dev/sdb"),
        ):
            value = copy.deepcopy(self.instance)
            apply(value["instance"])
            with self.subTest(apply=apply), self.assertRaises(aws.AwsMetadataRejected):
                self.compare(instance=value)

    def test_snapshot_auto_pending_identity_and_disk_mismatch_rejected(self):
        for key, invalid in (
            ("arn", fixture.SNAP_ARN.replace("ca-central-1", "us-east-1")),
            ("name", "sanq-runtime-" + "f" * 64),
            ("fromInstanceArn", "other"),
            ("fromInstanceName", "other"),
            ("isFromAutoSnapshot", True),
            ("state", "pending"),
            ("state", True),
            ("sizeInGb", 60.0),
            ("sizeInGb", True),
            ("fromAttachedDisks", [{}]),
            ("resourceType", "DiskSnapshot"),
            ("createdAt", fixture.STAMP),
            ("createdAt", "2026-02-30T15:02:02+00:00"),
        ):
            value = copy.deepcopy(self.snapshot)
            value["instanceSnapshot"][key] = invalid
            with self.subTest(key=key, invalid=invalid), self.assertRaises(
                    aws.AwsMetadataRejected):
                self.compare(snapshot=value)

    def test_observation_must_follow_snapshot_creation_and_challenge(self):
        for when in ("2026-10-31T15:02:00.000000Z",
                     "2026-10-31T15:02:01.000000Z",
                     "not-time", 100, None):
            with self.subTest(when=when), self.assertRaises(aws.AwsMetadataRejected):
                self.compare(observed_at=when)
        self.assertIs(self.compare(observed_at="2026-10-31T15:03:00+00:00")
                      ["awsOriginAuthenticated"], False)

    def test_duplicate_keys_oversize_nan_and_nonobject_rejected(self):
        valid = [self.raw(self.sts), self.raw(self.instance), self.raw(self.snapshot)]
        cases = (
            b'{"Account":"123456789012","Account":"123456789012"}',
            b'{"x":NaN}',
            b'[]',
            b"not-json",
            b'{"padding":"' + b"x" * (256 * 1024) + b'"}',
        )
        for raw in cases:
            for position in range(3):
                values = list(valid)
                values[position] = raw
                with self.subTest(size=len(raw), position=position), self.assertRaises(
                        aws.AwsMetadataRejected):
                    aws.compare_metadata(self.review, *values, observed_at=self.seen)

    def test_prohibits_out_of_order_or_failed_install_session(self):
        early = frames.Review(fixture.SRC, fixture.RET, frames._canonical(fixture.target()))
        original = self.review
        self.review = early
        with self.assertRaises(aws.AwsMetadataRejected):
            self.compare()
        self.review = original
        self.review.failed = True
        with self.assertRaises(aws.AwsMetadataRejected):
            self.compare()

    def test_incomplete_review_target_refused_without_indexing_error(self):
        broken = fixture.target()
        broken["instance"]["hardware"]["disks"] = []
        session = frames.Review(fixture.SRC, fixture.RET, frames._canonical(broken))
        session.inspect(frames._canonical(fixture.first()))
        session.inspect(frames._canonical(fixture.second(session.target_sha)))
        self.review = session
        with self.assertRaises(aws.AwsMetadataRejected):
            self.compare()

    def test_not_wired_to_public_cli_or_live_peer(self):
        import sanq_install
        import sanq_install_peer
        self.assertFalse(hasattr(aws, "open_live"))
        self.assertFalse(hasattr(aws, "main"))
        self.assertFalse(hasattr(aws, "authenticate_aws"))
        self.assertFalse(hasattr(aws, "create_snapshot"))
        self.assertNotIn("sanq_install_aws_metadata",
                         Path(sanq_install.__file__).read_text())
        self.assertNotIn("sanq_install_aws_metadata",
                         Path(sanq_install_peer.__file__).read_text())


if __name__ == "__main__":
    unittest.main()
