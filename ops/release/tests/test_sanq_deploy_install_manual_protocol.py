"""FI-MAC-1B9C: dual-end offline v2 fixtures; no live SSH or AWS."""
import copy
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import sys
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import install_minimal_executor as vm
import sanq_install_frames as frames
import sanq_install_evidence as evidence
import sanq_install_manual_admission as admission
import sanq_install_offhost as offhost
import sanq_install_live as live
from release_contract import ReleaseContractError
import test_sanq_deploy_install_manual_admission as admission_fixture
import test_sanq_deploy_install_evidence as ef
import test_sanq_deploy_install_frames as ff
import test_installation_snapshot_review_receipt as history_fixture


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def manual_reply(reply, witness_raw, decision_raw):
    value = copy.deepcopy(reply)
    content = value["evidence"]
    content["schemaVersion"] = 2
    witness = frames._frame(witness_raw, 16 * 1024)
    content["operatorVerification"].update(
        method=frames.MANUAL_METHOD, authenticatedAwsSession=False,
        availableObservedAt=witness["witnessedAtUtc"],
        operatorIamArn=witness["operatorIamArn"],
        witnessOriginal=witness_raw.decode("ascii"),
        manualAdmissionDecisionOriginal=decision_raw.decode("ascii"),
        witnessDigest=sha(witness_raw), manualAdmissionDecisionDigest=sha(decision_raw))
    return frames._canonical(value)


@unittest.skipIf(os.geteuid() == 0, "Mac storage requires an unprivileged user")
class ManualProtocolTests(unittest.TestCase):
    def setUp(self):
        self.local = admission_fixture.ManualAdmissionTests()
        self.local.setUp()
        self.addCleanup(self.local.doCleanups)
        self.review = frames.Review(ff.SRC, ff.RET, frames._canonical(ff.target()), manual_protocol=True)
        self.review.inspect(frames._canonical(ff.first()))
        self.request = ff.second(self.review.target_sha)
        self.review.inspect(frames._canonical(self.request))
        self.local.review = self.review
        target = self.review.target
        self.storage = {"localSystemDiskCoverageObserved": True, "defaultTablespacesOnly": True,
                        "observationSha256": self.request["targetStorageSha256"],
                        "target": {**self.request["expectedTarget"],
                                   "targetInputSha256": self.review.target_sha,
                                   "availabilityZone": target["instance"]["location"]["availabilityZone"],
                                   "cloudSystemDiskSizeInGb": 60}}
        self.sent = ef.SENT
        self.received = "2026-10-31T15:03:01.000000Z"

    def approve(self):
        result = self.local.retain()
        self.assertTrue(result["localDecisionDurable"])
        self.assertFalse(self.review.failed)
        return manual_reply(ef.reply(self.review), self.local.raw, self.local.leaf.read_bytes())

    def vm_check(self, raw, **changes):
        args = dict(request_sent_at=self.sent, reply_received_at=self.received,
                    manual_identity=(ff.SRC, ff.RET))
        args.update(changes)
        return vm._installation_snapshot_content_value(raw, self.request, self.storage, **args)

    def mac_check(self, raw):
        claim = evidence.EvidenceReview(self.review)
        with mock.patch.object(admission.dt, "datetime", wraps=dt.datetime) as clock:
            clock.now.return_value = self.local.now
            result = claim.inspect(raw, request_sent_at=self.sent, reply_received_at=self.received)
        self.assertFalse(result["canExecute"])
        return claim

    def transfer(self, raw):
        result = self.vm_check(raw)
        transfer = ff.third(self.request)
        transfer["index"].update(schemaVersion=2,
            **{key: result[key] for key in (*frames.MANUAL_INDEX_FIELDS, "requestSha256", "replySha256",
                                            "evidenceSha256", "createdAt", "availableObservedAt")})
        return ff.reseal(transfer)

    def test_approved_original_matches_both_ends_and_third_frame(self):
        raw = self.approve()
        self.assertLessEqual(len(raw), 64 * 1024)
        result = self.vm_check(raw)
        for key in ("awsOriginAuthenticated", "trustedTimeProven", "canExecute", "snapshotAvailable",
                    "recoveryReady", "restoreProven"):
            self.assertIs(result[key], False)
        claim = self.mac_check(raw)
        transfer = self.transfer(raw)
        encoded = frames._canonical(transfer)
        self.assertEqual(vm._snapshot_index_transfer_value(encoded), transfer)
        self.review.inspect(encoded)
        ack = offhost.retain_index(self.review, claim, encoded, self.local.directory,
                                   operator_confirmed_off_host=True)
        self.assertEqual(vm._snapshot_index_ack_value(ack, encoded)["canExecute"], False)
        self.assertEqual((Path(self.local.directory) / ("snapshot-index-" + ff.INSTALL + ".json")).read_bytes(),
                         frames._canonical(transfer["index"]))

    def test_real_aws_shape_manual_approval_and_index_preserve_original_digests(self):
        target = ff.target()
        target["instance"]["hardware"]["disks"] = [ff.observed_disk(target["instanceName"])]
        raw_target = frames._canonical(target)
        self.review = frames.Review(ff.SRC, ff.RET, raw_target, manual_protocol=True)
        self.review.inspect(frames._canonical(ff.first()))
        self.request = ff.second(self.review.target_sha)
        self.review.inspect(frames._canonical(self.request))
        self.storage["target"]["targetInputSha256"] = self.review.target_sha
        self.local.review = self.review
        self.local.fixture.review = self.review
        self.local.fixture.instance = {"instance": copy.deepcopy(target["instance"])}
        self.local.fixture.snapshot["instanceSnapshot"].update(
            supportCode="fixture/ami-example", tags=[{"key": "Project", "value": "SanQ"}],
            fromBlueprintId="ubuntu_22_04", fromBundleId="small_3_0",
            createdAt="2026-10-31T15:02:02.844000+00:00")
        # Build the packet from the exact original AWS bytes. Wire snapshot
        # contains only the established projection, not the extra AWS fields.
        self.local.raw = frames._canonical(self.local.fixture.packet())
        result = self.local.retain()
        self.assertTrue(result["localDecisionDurable"])
        wire = ef.reply(self.review)
        wire["evidence"]["instanceSnapshot"]["createdAt"] = (
            self.local.fixture.snapshot["instanceSnapshot"]["createdAt"])
        raw = manual_reply(wire, self.local.raw, self.local.leaf.read_bytes())
        result = self.vm_check(raw)
        self.assertFalse(result["canExecute"])
        claim = self.mac_check(raw)
        transfer = self.transfer(raw)
        encoded = frames._canonical(transfer)
        self.review.inspect(encoded)
        ack = offhost.retain_index(self.review, claim, encoded, self.local.directory,
                                   operator_confirmed_off_host=True)
        self.assertFalse(vm._snapshot_index_ack_value(ack, encoded)["canExecute"])
        decision = frames._frame(self.local.leaf.read_bytes(), 16 * 1024)
        for key, original in zip(("stsPayloadSha256", "instancePayloadSha256", "snapshotPayloadSha256"),
                                 self.local.fixture.raw_aws()):
            self.assertEqual(decision[key], sha(original))
        self.assertEqual(self.review.target_sha, sha(raw_target))
        self.assertNotIn("isAttached", self.review.target["instance"]["hardware"]["disks"][0])

    def test_default_vm_and_mac_old_mode_reject_manual_content(self):
        raw = self.approve()
        with self.assertRaises(ReleaseContractError):
            self.vm_check(raw, manual_identity=None)
        old = ef.request_round()
        with self.assertRaises(frames.FrameRejected):
            evidence.EvidenceReview(old).inspect(raw, request_sent_at=self.sent, reply_received_at=self.received)
        offline = frames.Review(ff.SRC, ff.RET, frames._canonical(ff.target()), manual_protocol=True)
        target = {"host": offline.target["sshTarget"], "fingerprint": offline.target["sshHostKeySha256"]}
        with self.assertRaises(frames.FrameRejected):
            live.LiveChannel(mock.Mock(), target, offline)
        with (mock.patch.object(live.sys, "platform", "darwin"),
              mock.patch.object(live.subprocess, "Popen") as launch):
            with self.assertRaises(frames.FrameRejected), live.open_live(target, ff.SRC, ff.RET, offline):
                self.fail("offline mode must not open a channel")
            launch.assert_not_called()

    def test_missing_approval_and_legacy_method_cannot_continue_manual_mode(self):
        raw = frames._canonical(ef.reply(self.review))
        with self.assertRaises(frames.FrameRejected):
            self.mac_check(raw)
        self.assertTrue(self.review.failed)

    def test_approve_cannot_be_repeated_or_changed(self):
        self.approve()
        with self.assertRaises(frames.FrameRejected):
            self.local.retain(decision="REJECT")
        self.assertTrue(self.review.failed)

    def test_rejection_terminates_round(self):
        self.local.retain(decision="REJECT")
        self.assertTrue(self.review.failed)
        self.assertIsNone(self.review.manual_original)
        with self.assertRaises(frames.FrameRejected):
            evidence.EvidenceReview(self.review)

    def test_valid_wire_original_does_not_replace_local_approval_state(self):
        raw = self.approve()
        self.review = frames.Review(ff.SRC, ff.RET, frames._canonical(ff.target()), manual_protocol=True)
        self.review.inspect(frames._canonical(ff.first()))
        self.review.inspect(frames._canonical(self.request))
        with self.assertRaises(frames.FrameRejected):
            self.mac_check(raw)
        self.assertTrue(self.review.failed)

    def test_original_changed_after_approval_cannot_be_used(self):
        raw = self.approve()
        self.local.leaf.write_bytes(b"changed")
        with self.assertRaises((frames.FrameRejected, OSError)):
            self.mac_check(raw)
        self.assertTrue(self.review.failed)

    def test_missing_digest_only_or_fake_authentication_and_expired_reply(self):
        raw = self.approve()
        for key, value in (("witnessOriginal", ""), ("manualAdmissionDecisionOriginal", ""),
                           ("authenticatedAwsSession", True), ("operatorIamArn", "other"),
                           ("manualAdmissionDecisionDigest", "f" * 64)):
            broken = json.loads(raw)
            broken["evidence"]["operatorVerification"][key] = value
            with self.subTest(key=key), self.assertRaises(ReleaseContractError):
                self.vm_check(frames._canonical(broken))
        with self.assertRaises(ReleaseContractError):
            self.vm_check(raw, manual_identity=("f" * 40, ff.RET))
        with self.assertRaises(ReleaseContractError):
            self.vm_check(raw, reply_received_at="2026-10-31T15:20:00.000000Z")

    def test_local_clock_expiry_even_with_claimed_timely_reply_is_rejected(self):
        raw = self.approve()
        self.local.now = self.local.now.replace(minute=20)
        with self.assertRaises(frames.FrameRejected):
            self.mac_check(raw)
        self.assertTrue(self.review.failed)

    def test_missing_approval_original_cannot_be_replaced_by_digest(self):
        raw = self.approve()
        self.local.leaf.unlink()
        with self.assertRaises((frames.FrameRejected, OSError)):
            self.mac_check(raw)
        self.assertTrue(self.review.failed)

    def test_resealed_third_frame_with_wrong_decision_digest_is_rejected(self):
        raw = self.approve()
        self.mac_check(raw)
        transfer = self.transfer(raw)
        transfer["index"]["manualAdmissionDecisionDigest"] = "f" * 64
        with self.assertRaises(frames.FrameRejected):
            self.review.inspect(frames._canonical(ff.reseal(transfer)))
        self.assertTrue(self.review.failed)

    def test_evidence_review_is_one_use_even_with_another_object(self):
        raw = self.approve()
        self.mac_check(raw)
        with self.assertRaises(frames.FrameRejected):
            self.mac_check(raw)
        self.assertTrue(self.review.failed)

    def test_offhost_retention_rereads_original_before_ack(self):
        raw = self.approve()
        claim = self.mac_check(raw)
        encoded = frames._canonical(self.transfer(raw))
        self.review.inspect(encoded)
        self.local.leaf.write_bytes(b"changed after evidence")
        with self.assertRaises((frames.FrameRejected, OSError)):
            offhost.retain_index(self.review, claim, encoded, self.local.directory,
                                 operator_confirmed_off_host=True)
        self.assertTrue(self.review.failed)
        self.assertIsNone(self.review.offhost_ack_sha)
        self.assertFalse((Path(self.local.directory) / ("snapshot-index-" + ff.INSTALL + ".json")).exists())

    def test_manual_index_rejected_in_legacy_mode(self):
        raw = self.approve()
        old = ef.request_round()
        with self.assertRaises(frames.FrameRejected):
            old.inspect(frames._canonical(self.transfer(raw)))

    def test_reply_budget_is_not_expanded(self):
        raw = self.approve()
        self.assertLess(len(raw), 64 * 1024)
        oversized = raw + b" " * (64 * 1024)
        with self.assertRaises(ReleaseContractError):
            self.vm_check(oversized)
        with self.assertRaises(frames.FrameRejected):
            self.mac_check(oversized)

    def test_legacy_index_rejected_in_manual_mode(self):
        raw = self.approve()
        self.mac_check(raw)
        with self.assertRaises(frames.FrameRejected):
            self.review.inspect(frames._canonical(ff.third(self.request)))


class HistoricalManualProtocolTests(unittest.TestCase):
    def test_active_owned_vm_flow_rejects_manual_mode_before_content_validator(self):
        history = history_fixture.SnapshotReviewRetentionTests()
        history.setUp()
        self.addCleanup(history.doCleanups)
        def respond(request):
            reply = json.loads(history.flow.reply(request))
            reply["evidence"]["schemaVersion"] = 2
            reply["evidence"]["operatorVerification"]["method"] = frames.MANUAL_METHOD
            return vm._json(reply)
        with mock.patch.object(vm, "_installation_snapshot_content_value") as validator:
            with self.assertRaisesRegex(ReleaseContractError, "FENCE_UNCONFIRMED"):
                history.flow.observe(respond=respond)
            validator.assert_not_called()
        self.assertFalse(history.record_path().exists())
        history.flow.wait.assert_retained_fence()

    def test_historical_v1_unchanged_and_manual_version_recomputable(self):
        history = history_fixture.SnapshotReviewRetentionTests()
        history.setUp()
        self.addCleanup(history.doCleanups)
        history.observe()
        old_raw = history.record_path().read_bytes()
        old = history.validate(old_raw)
        self.assertEqual(vm._json(old), old_raw)
        request = old["request"]
        reply = json.loads(old["replyOriginal"])
        intent, writers, identity = history.base.originals()
        recorded = vm._installation_record_value(intent, identity)
        source, retention = recorded["targetSourceSha"], recorded["retentionId"]
        target = request["expectedTarget"]
        snapshot = reply["evidence"]["instanceSnapshot"]
        sent = vm._snapshot_timestamp(old["requestSentAt"])
        prepared = vm._snapshot_timestamp(request["challengePreparedAt"])
        def stamp(moment):
            return moment.strftime("%Y-%m-%dT%H:%M:%S.%fZ")
        snapshot["createdAt"] = stamp(sent + dt.timedelta(seconds=1))
        observed = stamp(sent + dt.timedelta(seconds=2))
        decided = stamp(sent + dt.timedelta(seconds=3))
        received = stamp(sent + dt.timedelta(seconds=4))
        deadline = stamp(prepared + dt.timedelta(seconds=1800))
        # Independent structural fixture: raw AWS bytes remain Mac-side.
        witness = {"schemaVersion": 1, "kind": "sanq-fi-mac-manual-witness-review",
                   "method": "aws-console-cloudshell-human-v1", "sourceSha": source, "retentionId": retention,
                   **{key: request[key] for key in ("installationId", "challenge", "targetInputSha256",
                       "intentSha256", "writersSha256", "archiveSha256", "receiptSha256")},
                   **target, "snapshotName": snapshot["name"], "snapshotArn": snapshot["arn"],
                   "operatorIamArn": "arn:aws:iam::" + target["accountId"] + ":user/sanq-operator",
                   "windowStartUtc": stamp(prepared), "windowEndUtc": deadline, "witnessedAtUtc": observed,
                   "stsPayloadSha256": "a" * 64, "instancePayloadSha256": "b" * 64,
                   "snapshotPayloadSha256": "c" * 64}
        witness.update({key: True for key in ("operatorSawAwsConsole", "operatorSawCloudShell",
            "operatorConfirmedMfa", "operatorConfirmedExactSnapshot", "operatorConfirmedNoCredentialsExported",
            "operatorConfirmedSingleWindow")})
        witness_raw = frames._canonical(witness)
        observation = {"schemaVersion": 1, "kind": "sanq-fi-mac-manual-witness-observation",
            "outcome": "MANUAL_WITNESS_CLAIM_STRUCTURALLY_REVIEWED",
            **{key: witness[key] for key in ("sourceSha", "retentionId", "installationId", "challenge",
                "stsPayloadSha256", "instancePayloadSha256", "snapshotPayloadSha256")},
            "claimedSnapshotArn": snapshot["arn"], "witnessInputSha256": sha(witness_raw),
            "manualWitnessClaimStructurallyMatched": True,
            **{key: False for key in ("awsOriginAuthenticated", "operatorSessionAuthenticated",
                "manualAttestationAuthorizedForProduction", "snapshotAvailable", "offHostRetentionConfirmed",
                "readyToInstall", "canExecute", "installationComplete", "restoreProven", "remoteOperationPerformed")}}
        decision = {**observation, "kind": "sanq-fi-mac-manual-admission-decision",
            "outcome": "MANUAL_DECISION_RECORDED", "decision": "APPROVE",
            "decidedAtUtc": decided, "decisionDeadlineUtc": deadline,
            "witnessObservationSha256": sha(frames._canonical(observation)), "trustedTimeProven": False,
            **{key: witness[key] for key in ("targetInputSha256", "intentSha256", "writersSha256", "archiveSha256",
                "receiptSha256", "accountId", "region", "instanceName", "instanceArn", "snapshotName",
                "operatorIamArn", "windowStartUtc", "windowEndUtc", "witnessedAtUtc")}}
        raw = manual_reply(reply, witness_raw, frames._canonical(decision))
        payload, receipt = history.base.payload(), history.base.receipt()
        storage_raw = vm._installation_recovery_members(payload)[vm.RECOVERY_STORAGE_MEMBER]
        storage_value = json.loads(storage_raw)
        storage = vm._installation_recovery_storage_value(storage_raw,
            storage_value["originalObservation"]["docker"], recorded)["facts"]
        review_raw = vm._snapshot_review_bytes(request, raw, storage,
            request_sent_at=old["requestSentAt"], reply_received_at=received,
            manual_identity=(source, retention))
        self.assertEqual(vm._json(history.validate(review_raw)), review_raw)
        index = vm._snapshot_offhost_index(review_raw, payload, receipt, intent, writers, identity)
        self.assertEqual(index["schemaVersion"], 2)
        self.assertEqual(index["manualAdmissionDecisionDigest"], sha(frames._canonical(decision)))
        changed = json.loads(review_raw)
        changed["result"]["manualAdmissionDecisionDigest"] = "f" * 64
        with self.assertRaises(ReleaseContractError):
            history.validate(vm._json(changed))
        decision["decision"] = "REJECT"
        rejected = manual_reply(reply, witness_raw, frames._canonical(decision))
        with self.assertRaises(ReleaseContractError):
            vm._snapshot_review_bytes(request, rejected, storage,
                request_sent_at=old["requestSentAt"], reply_received_at=received,
                manual_identity=(source, retention))


if __name__ == "__main__":
    unittest.main()
