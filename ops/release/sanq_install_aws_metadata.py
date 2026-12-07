"""Offline-only comparison of three UNTRUSTED AWS CLI JSON payloads.

The caller must independently authenticate the AWS session and provenance of
STS GetCallerIdentity, Lightsail GetInstance and GetInstanceSnapshot. JSON bytes
are NOT signed receipts: matching them cannot authenticate an AWS API call.

No AWS CLI, SDK, shell, SSH, subprocess, credentials or network in this module.
Never use this result as installation approval or as a live peer supplier.
"""
import datetime
import hashlib
import json
import re

import sanq_install_frames as frames
from sanq_install import _system_disk_attachment_matches


class AwsMetadataRejected(frames.FrameRejected):
    """A purported AWS observation is incomplete or conflicts with this session."""


def _need(value):
    if not value:
        raise AwsMetadataRejected("AWS metadata disagrees with the fixed installation session")


def _pairs(items):
    result = {}
    for key, value in items:
        _need(key not in result)
        result[key] = value
    return result


def _json_object(raw):
    _need(type(raw) is bytes and 0 < len(raw) <= 256 * 1024)
    try:
        value = json.loads(raw.decode("utf-8"), object_pairs_hook=_pairs,
                           parse_constant=lambda _: _need(False))
    except (ValueError, UnicodeError, TypeError, RecursionError):
        raise AwsMetadataRejected("AWS metadata JSON is invalid") from None
    _need(type(value) is dict)
    return value


def _timestamp(value):
    _need(type(value) is str and len(value) <= 64)
    try:
        moment = datetime.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        raise AwsMetadataRejected("AWS metadata timestamp is invalid") from None
    _need(moment.tzinfo is not None and moment.utcoffset() == datetime.timedelta(0))
    return moment


def compare_metadata(review, sts_raw, instance_raw, snapshot_raw, *, observed_at):
    """Compare independently supplied STS/Lightsail metadata with a VM challenge.

    Does NOT acquire the three payloads, does not bind them to a transport or
    authenticated AWS session, and does not send a snapshot evidence reply.
    Returns only non-authorizing structural observations.
    """
    _need(type(review) is frames.Review and review.phase == 2 and not review.failed
          and not review.offhost_attempted and type(review.target) is dict
          and type(review.snap) is dict)
    sts = _json_object(sts_raw)
    instance_response = _json_object(instance_raw)
    snapshot_response = _json_object(snapshot_raw)
    target = review.target
    _need(type(target.get("accountId")) is str
          and re.fullmatch(r"[0-9]{12}", target["accountId"]) is not None
          and type(target.get("region")) is str
          and type(target.get("instance")) is dict
          and type(target["instance"].get("location")) is dict
          and type(target["instance"].get("hardware")) is dict
          and type(target["instance"]["hardware"].get("disks")) is list
          and len(target["instance"]["hardware"]["disks"]) == 1
          and type(target["instance"]["hardware"]["disks"][0]) is dict)
    reference = target["instance"]["hardware"]["disks"][0]
    _need(_system_disk_attachment_matches(reference, target["instanceName"],
          target["region"], target["instance"]["location"].get("availabilityZone"))
          and type(reference.get("sizeInGb")) is int
          and reference["sizeInGb"] > 0
          and type(reference.get("path")) is str)
    identity = sts.get("Account")
    principal = sts.get("Arn")
    _need(type(identity) is str and identity == target["accountId"]
          and type(principal) is str and 20 <= len(principal) <= 2048
          and re.fullmatch(r"arn:aws:(?:iam|sts)::" + re.escape(identity)
                           + r":[A-Za-z0-9_+=,.@/:-]{1,2000}", principal) is not None
          and type(sts.get("UserId")) is str and 0 < len(sts["UserId"]) <= 512)
    _need(type(instance_response.get("instance")) is dict)
    instance = instance_response["instance"]
    _need(instance.get("name") == target["instanceName"]
          and instance.get("arn") == target["instanceArn"]
          and type(instance.get("location")) is dict
          and instance["location"].get("regionName") == target["region"]
          and instance["location"].get("availabilityZone")
              == target["instance"]["location"]["availabilityZone"]
          and type(instance.get("hardware")) is dict
          and type(instance["hardware"].get("disks")) is list
          and len(instance["hardware"]["disks"]) == 1)
    disk = instance["hardware"]["disks"][0]
    _need(_system_disk_attachment_matches(disk, target["instanceName"],
          target["region"], instance["location"].get("availabilityZone"))
          and type(disk.get("sizeInGb")) is int
          and disk["sizeInGb"] == reference["sizeInGb"]
          and disk.get("path") == reference["path"])
    _need(type(snapshot_response.get("instanceSnapshot")) is dict)
    snapshot = snapshot_response["instanceSnapshot"]
    expected_name = "sanq-runtime-" + review.challenge
    arn_prefix = ("arn:aws:lightsail:" + target["region"] + ":"
                  + target["accountId"] + ":InstanceSnapshot/")
    _need(snapshot.get("name") == expected_name
          and type(snapshot.get("arn")) is str
          and snapshot["arn"].startswith(arn_prefix)
          and re.fullmatch(r"[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}",
                           snapshot["arn"][len(arn_prefix):]) is not None
          and snapshot.get("resourceType") == "InstanceSnapshot"
          and snapshot.get("fromInstanceArn") == target["instanceArn"]
          and snapshot.get("fromInstanceName") == target["instanceName"]
          and snapshot.get("isFromAutoSnapshot") is False
          and snapshot.get("state") == "available"
          and type(snapshot.get("sizeInGb")) is int
          and snapshot["sizeInGb"] == reference["sizeInGb"]
          and type(snapshot.get("location")) is dict
          and snapshot["location"].get("regionName") == target["region"]
          and snapshot["location"].get("availabilityZone") in
              ("all", target["instance"]["location"]["availabilityZone"])
          and snapshot.get("fromAttachedDisks") == [])
    prepared = _timestamp(review.snap["challengePreparedAt"])
    created = _timestamp(snapshot.get("createdAt"))
    seen = _timestamp(observed_at)
    _need(prepared < created <= seen)
    return {
        "schemaVersion": 1,
        "kind": "sanq-mac-aws-metadata-offline-crosscheck",
        "outcome": "CLAIMED_AWS_METADATA_STRUCTURALLY_MATCHED",
        "requestedSourceSha": review.source,
        "retentionId": review.retention,
        "installationId": review.installation,
        "challenge": review.challenge,
        "claimedSnapshotArn": snapshot["arn"],
        "stsPayloadSha256": hashlib.sha256(sts_raw).hexdigest(),
        "instancePayloadSha256": hashlib.sha256(instance_raw).hexdigest(),
        "snapshotPayloadSha256": hashlib.sha256(snapshot_raw).hexdigest(),
        "metadataCompared": True,
        "awsOriginAuthenticated": False,
        "operatorSessionAuthenticated": False,
        "snapshotAvailable": False,
        "offHostRetentionConfirmed": False,
        "readyToInstall": False,
        "installationComplete": False,
        "canExecute": False,
        "restoreProven": False,
    }
