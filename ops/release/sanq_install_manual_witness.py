"""Offline manual CloudShell witness *proposal* for one FI-MAC snapshot round.

The user authorized a bounded human-attestation *design*, NOT a live first
installation, privilege grant, AWS-origin authentication, or replacement of
the VM snapshot evidence protocol. Claimed CLI JSON and human declarations are
not authenticated API receipts. This module cannot create an installation
reply/ACK and is intentionally NOT imported by the public or private submitter.

No filesystem, AWS, CLI, SSH, sudo, credentials, network or timestamps from
the local machine. Only explicit untrusted input and in-memory review state.
"""
import datetime as dt
import hashlib

import sanq_install_aws_metadata as aws
import sanq_install_frames as frames


class ManualWitnessRejected(frames.FrameRejected):
    """A witness packet is missing, mismatched, already consumed or out of scope."""


def _need(value):
    if not value:
        raise ManualWitnessRejected("manual CloudShell witness is not a valid bound review")


def _utc(raw):
    frames._time(raw)  # canonical six-decimal UTC, not a trusted clock
    return dt.datetime.fromisoformat(raw.replace("Z", "+00:00"))


class ManualWitnessReview:
    """One in-memory record tied to the active VM's second-frame challenge.

    Even successful inspection is only a human claim + structural comparison.
    There is NO privileged output, no durable anti-replay or approved submit.
    """

    __slots__ = ("round", "finished", "failed")

    def __init__(self, review):
        _need(type(review) is frames.Review and review.phase == 2
              and not review.failed and not review.offhost_attempted
              and type(review.snap) is dict)
        self.round = review
        self.finished = False
        self.failed = False

    def inspect(self, witness_raw, *, sts_raw, instance_raw, snapshot_raw):
        _need(not self.finished and not self.failed
              and self.round.phase == 2
              and not self.round.failed and not self.round.offhost_attempted)
        try:
            witness = frames._frame(witness_raw, 16 * 1024)
            expected = {
                "schemaVersion", "kind", "method",
                "sourceSha", "retentionId", "installationId", "challenge",
                "targetInputSha256", "intentSha256", "writersSha256",
                "archiveSha256", "receiptSha256",
                "accountId", "region", "instanceName", "instanceArn",
                "snapshotName", "snapshotArn", "operatorIamArn",
                "windowStartUtc", "windowEndUtc", "witnessedAtUtc",
                "stsPayloadSha256", "instancePayloadSha256",
                "snapshotPayloadSha256",
                "operatorSawAwsConsole", "operatorSawCloudShell",
                "operatorConfirmedMfa", "operatorConfirmedExactSnapshot",
                "operatorConfirmedNoCredentialsExported",
                "operatorConfirmedSingleWindow",
            }
            _need(set(witness) == expected
                  and type(witness["schemaVersion"]) is int
                  and witness["schemaVersion"] == 1
                  and witness["kind"] == "sanq-fi-mac-manual-witness-review"
                  and witness["method"] == "aws-console-cloudshell-human-v1"
                  and all(witness[k] is True for k in (
                      "operatorSawAwsConsole", "operatorSawCloudShell",
                      "operatorConfirmedMfa", "operatorConfirmedExactSnapshot",
                      "operatorConfirmedNoCredentialsExported",
                      "operatorConfirmedSingleWindow")))
            review = self.round
            target = review.target
            snap = review.snap
            expected_identity = {
                "sourceSha": review.source,
                "retentionId": review.retention,
                "installationId": review.installation,
                "challenge": review.challenge,
                "targetInputSha256": review.target_sha,
                "accountId": target["accountId"],
                "region": target["region"],
                "instanceName": target["instanceName"],
                "instanceArn": target["instanceArn"],
                "snapshotName": "sanq-runtime-" + review.challenge,
            }
            for key, value in (
                ("intentSha256", snap["intentSha256"]),
                ("writersSha256", snap["writersSha256"]),
                ("archiveSha256", snap["archiveSha256"]),
                ("receiptSha256", snap["receiptSha256"]),
            ):
                expected_identity[key] = value
            _need(all(witness.get(k) == v for k, v in expected_identity.items()))

            operator_arn = ("arn:aws:iam::" + target["accountId"]
                            + ":user/sanq-operator")
            _need(witness["operatorIamArn"] == operator_arn)

            # This compares UNTRUSTED JSON only; no invented AWS-origin trust.
            comparison = aws.compare_metadata(
                review, sts_raw, instance_raw, snapshot_raw,
                observed_at=witness["witnessedAtUtc"])
            sts = aws._json_object(sts_raw)
            _need(sts.get("Arn") == operator_arn
                  and comparison["claimedSnapshotArn"] == witness["snapshotArn"]
                  and comparison["requestedSourceSha"] == review.source
                  and comparison["retentionId"] == review.retention
                  and comparison["installationId"] == review.installation
                  and comparison["challenge"] == review.challenge)
            for key in ("stsPayloadSha256", "instancePayloadSha256",
                        "snapshotPayloadSha256"):
                _need(witness[key] == comparison[key])

            started = _utc(witness["windowStartUtc"])
            finished = _utc(witness["windowEndUtc"])
            witnessed = _utc(witness["witnessedAtUtc"])
            challenge = _utc(snap["challengePreparedAt"])
            _need(started <= challenge < witnessed <= finished
                  and dt.timedelta(0) < finished - started <= dt.timedelta(hours=1))

            self.finished = True
            return {
                "schemaVersion": 1,
                "kind": "sanq-fi-mac-manual-witness-observation",
                "outcome": "MANUAL_WITNESS_CLAIM_STRUCTURALLY_REVIEWED",
                "sourceSha": review.source,
                "retentionId": review.retention,
                "installationId": review.installation,
                "challenge": review.challenge,
                "claimedSnapshotArn": witness["snapshotArn"],
                "witnessInputSha256": hashlib.sha256(witness_raw).hexdigest(),
                "stsPayloadSha256": comparison["stsPayloadSha256"],
                "instancePayloadSha256": comparison["instancePayloadSha256"],
                "snapshotPayloadSha256": comparison["snapshotPayloadSha256"],
                "manualWitnessClaimStructurallyMatched": True,
                "awsOriginAuthenticated": False,
                "operatorSessionAuthenticated": False,
                "manualAttestationAuthorizedForProduction": False,
                "snapshotAvailable": False,
                "offHostRetentionConfirmed": False,
                "readyToInstall": False,
                "canExecute": False,
                "installationComplete": False,
                "restoreProven": False,
                "remoteOperationPerformed": False,
            }
        except BaseException:
            self.failed = True
            self.round.failed = True  # a rejected session must never continue
            raise
