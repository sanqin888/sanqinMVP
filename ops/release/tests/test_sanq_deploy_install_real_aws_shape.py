"""D3-B2-R1: sanitized real Lightsail shape and cross-end acceptance parity.

Names, account/ARN, timestamps for challenge and SSH identity are fixtures,
not actual credentials or proof of a live AWS session. No network/host writes.
"""
import copy
import hashlib
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import install_minimal_executor as vm
from release_contract import ReleaseContractError
import sanq_install as mac
import sanq_install_aws_metadata as aws
import sanq_install_evidence as evidence
import sanq_install_frames as frames
import test_sanq_deploy_install_frames as ff
import test_sanq_deploy_install_evidence as ef


class ObservedAwsShapeTests(unittest.TestCase):
    def setUp(self):
        self.target = ff.target()
        self.name = self.target["instanceName"]
        self.profile = {"host": self.target["sshTarget"],
                        "fingerprint": self.target["sshHostKeySha256"]}
        self.disk = ff.observed_disk(self.name)
        self.target["instance"]["hardware"]["disks"] = [self.disk]

    def round(self, target=None):
        raw = frames._canonical(self.target if target is None else target)
        review = frames.Review(ff.SRC, ff.RET, raw)
        review.inspect(frames._canonical(ff.first()))
        review.inspect(frames._canonical(ff.second(review.target_sha)))
        return review

    @staticmethod
    def aws_raw(value):
        return (json.dumps(value, indent=4) + "\n").encode("utf-8")

    def snapshot(self, review):
        # The actual AWS receipt has these additional fields and a UTC offset.
        # Challenge name and timestamp are synthetic for a positive new round.
        value = ef.reply(review)["evidence"]["instanceSnapshot"]
        value.update(createdAt="2026-10-31T15:02:02.844000+00:00",
                     supportCode="fixture/ami-example",
                     tags=[{"key": "Project", "value": "SanQ"},
                           {"key": "Purpose", "value": "G3-PreReinit-Recovery"}],
                     fromBlueprintId="ubuntu_22_04", fromBundleId="small_3_0")
        return value

    def compare(self, review, instance=None, snapshot=None):
        sts = {"Account": self.target["accountId"],
               "Arn": "arn:aws:iam::" + self.target["accountId"] + ":user/sanq-operator",
               "UserId": "AIDAEXAMPLE"}
        raws = (self.aws_raw(sts),
                self.aws_raw({"instance": self.target["instance"] if instance is None else instance}),
                self.aws_raw({"instanceSnapshot": self.snapshot(review) if snapshot is None else snapshot}))
        return aws.compare_metadata(review, *raws, observed_at=ef.OBSERVED), raws

    def test_observed_shape_matches_both_target_parsers_without_mutating_bytes(self):
        raw = frames._canonical(self.target)
        digest = hashlib.sha256(raw).hexdigest()
        mac_value = mac._target_value(raw, self.profile)
        vm_value = vm._installation_snapshot_target(raw)
        self.assertEqual(mac_value["targetInputSha256"], digest)
        self.assertEqual(vm_value["targetInputSha256"], digest)
        self.assertEqual(vm_value["cloudSystemDiskPath"], "/dev/sda1")
        self.assertEqual(vm_value["linuxSystemDisk"], "/dev/sda")
        self.assertEqual(vm_value["cloudSystemDiskSizeInGb"], 60)
        self.assertEqual(frames._canonical(self.target), raw)
        self.assertNotIn("isAttached", self.disk)
        for value in (mac_value, vm_value):
            self.assertIs(value["awsOriginAuthenticated"], False)

    def test_observed_shape_and_snapshot_metadata_match_with_original_digests(self):
        review = self.round()
        before = frames._canonical(review.target)
        value, raws = self.compare(review)
        for key, raw in zip(("stsPayloadSha256", "instancePayloadSha256",
                             "snapshotPayloadSha256"), raws):
            self.assertEqual(value[key], hashlib.sha256(raw).hexdigest())
        self.assertEqual(frames._canonical(review.target), before)
        self.assertIs(value["metadataCompared"], True)
        for key in ("awsOriginAuthenticated", "operatorSessionAuthenticated",
                    "snapshotAvailable", "readyToInstall", "canExecute", "restoreProven"):
            self.assertIs(value[key], False)
        self.assertNotIn("isAttached", json.loads(raws[1])["instance"]["hardware"]["disks"][0])

    def test_legacy_and_observed_attachment_shapes_can_compare_in_either_direction(self):
        legacy = ff.target()
        legacy["instance"]["hardware"]["disks"][0]["path"] = "/dev/sda1"
        for target, instance in ((legacy, self.target["instance"]),
                                 (self.target, legacy["instance"]),
                                 (legacy, legacy["instance"])):
            with self.subTest(target=target["instance"]["hardware"]["disks"],
                              instance=instance["hardware"]["disks"]):
                value, _ = self.compare(self.round(target), instance=instance)
                self.assertTrue(value["metadataCompared"])
                self.assertFalse(value["canExecute"])

    def test_old_snapshot_receipt_is_not_current_challenge_evidence(self):
        review = self.round()
        actual_shape = self.snapshot(review)
        actual_shape.update(name="SanQ-G3-SUDO-READY-20261205",
                            createdAt="2026-12-05T16:46:51.844000+00:00")
        with self.assertRaises(aws.AwsMetadataRejected):
            self.compare(review, snapshot=actual_shape)
        # The correct name still cannot make a snapshot predating the challenge valid.
        actual_shape.update(name="sanq-runtime-" + review.challenge,
                            createdAt="2026-10-30T16:46:51.844000+00:00")
        with self.assertRaises(aws.AwsMetadataRejected):
            self.compare(review, snapshot=actual_shape)

    def test_evidence_review_preserves_legacy_protocol_checks_for_observed_disk(self):
        review = self.round()
        raw = frames._canonical(ef.reply(review))
        result = evidence.EvidenceReview(review).inspect(
            raw, request_sent_at=ef.SENT, reply_received_at=ef.RECEIVED)
        self.assertIs(result["canExecute"], False)
        self.assertIs(result["snapshotAvailable"], False)

    def invalid_disks(self):
        original = self.disk
        for key in ("attachmentState", "attachedTo"):
            yield {k: v for k, v in original.items() if k != key}
        for change in ({"isAttached": False}, {"isAttached": None}, {"isAttached": 1},
                       {"isAttached": "true"}, {"attachmentState": "detached"},
                       {"attachmentState": "attaching"}, {"attachmentState": "ATTACHED"},
                       {"attachmentState": None}, {"attachedTo": ""},
                       {"attachedTo": None}, {"attachedTo": "wrong-instance"},
                       {"isSystemDisk": False}, {"isSystemDisk": 1},
                       {"resourceType": "DiskSnapshot"},
                       {"location": {"regionName": "us-east-1", "availabilityZone": "us-east-1a"}},
                       {"location": None},
                       {"isAttached": True, "attachmentState": "detached"},
                       {"isAttached": True, "attachedTo": "wrong-instance"},
                       {"sizeInGb": True}, {"sizeInGb": 0}):
            yield {**original, **change}

    def test_conflicting_or_incomplete_attachment_rejected_at_every_boundary(self):
        for disk in self.invalid_disks():
            target = copy.deepcopy(self.target)
            target["instance"]["hardware"]["disks"] = [disk]
            raw = frames._canonical(target)
            with self.subTest(disk=disk):
                with self.assertRaises(mac.transport.ClientError):
                    mac._target_value(raw, self.profile)
                with self.assertRaises(ReleaseContractError):
                    vm._installation_snapshot_target(raw)
                with self.assertRaises(frames.FrameRejected):
                    evidence.EvidenceReview(self.round(target))
                with self.assertRaises(aws.AwsMetadataRejected):
                    self.compare(self.round(target))
                with self.assertRaises(aws.AwsMetadataRejected):
                    self.compare(self.round(), instance=target["instance"])

    def test_extra_disk_rejected_on_all_paths(self):
        target = copy.deepcopy(self.target)
        target["instance"]["hardware"]["disks"].append(dict(self.disk))
        raw = frames._canonical(target)
        with self.assertRaises(mac.transport.ClientError):
            mac._target_value(raw, self.profile)
        with self.assertRaises(ReleaseContractError):
            vm._installation_snapshot_target(raw)
        with self.assertRaises(frames.FrameRejected):
            evidence.EvidenceReview(self.round(target))
        with self.assertRaises(aws.AwsMetadataRejected):
            self.compare(self.round(), instance=target["instance"])

    def test_existing_true_boolean_without_deprecated_fields_remains_valid(self):
        target = ff.target()
        raw = frames._canonical(target)
        self.assertEqual(mac._target_value(raw, self.profile)["targetInputSha256"],
                         vm._installation_snapshot_target(raw)["targetInputSha256"])
        evidence.EvidenceReview(self.round(target))


if __name__ == "__main__":
    unittest.main()
