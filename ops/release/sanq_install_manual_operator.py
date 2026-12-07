"""Private FI-MAC-1B9D1 offline operator workflow.

No CLI, subprocess, SSH, AWS API, credentials or installation authority.
The caller supplies an already-reviewed offline round and local text streams.
Human input is a claim, not authenticated identity. A separately reviewed
private live caller MUST supply bounded terminal IO and a monotonic guard.
"""
import datetime as dt
import hashlib
import os
import sys

import sanq_install_aws_metadata as aws
import sanq_install_evidence as evidence
import sanq_install_frames as frames
import sanq_install_manual_admission as admission
import sanq_install_manual_witness as manual
from sanq_install_offhost import _private_directory, _readback


INPUTS = ("sts.json", "instance.json", "snapshot.json")
MAX_AWS = 256 * 1024
CLAIMS = ("operatorSawAwsConsole", "operatorSawCloudShell", "operatorConfirmedMfa",
          "operatorConfirmedExactSnapshot", "operatorConfirmedNoCredentialsExported",
          "operatorConfirmedSingleWindow")


def _sha(raw):
    return hashlib.sha256(raw).hexdigest()


def _stamp(moment):
    return moment.isoformat(timespec="microseconds").replace("+00:00", "Z")


def _load_inputs(directory, uid):
    with _private_directory(directory, uid) as root:
        result = []
        for name in INPUTS:
            size = os.stat(name, dir_fd=root, follow_symlinks=False).st_size
            frames._need(0 < size <= MAX_AWS)
            result.append(_readback(root, name, uid, size))
        return tuple(result)


def _reply(review):
    decision_raw, witness_raw, snapshot = admission.approved_original(review)
    decision = frames._frame(decision_raw, 16 * 1024)
    fields = ("arn", "name", "createdAt", "resourceType", "state",
              "fromAttachedDisks", "fromInstanceArn", "fromInstanceName",
              "isFromAutoSnapshot", "sizeInGb")
    projected = {key: snapshot[key] for key in fields}
    projected["location"] = {key: snapshot["location"][key]
                             for key in ("regionName", "availabilityZone")}
    operator = {"method": frames.MANUAL_METHOD, "authenticatedAwsSession": False,
                "createdAfterChallenge": True,
                **{key: decision[key] for key in ("accountId", "region", "instanceArn", "operatorIamArn")},
                "snapshotArn": projected["arn"], "availableObservedAt": decision["witnessedAtUtc"],
                "witnessOriginal": witness_raw.decode("ascii"), "witnessDigest": _sha(witness_raw),
                "manualAdmissionDecisionOriginal": decision_raw.decode("ascii"),
                "manualAdmissionDecisionDigest": _sha(decision_raw)}
    bound = ("installationId", "intentSha256", "writersSha256", "archiveSha256", "receiptSha256", "challenge")
    raw = frames._canonical({"schemaVersion": 1, "kind": "sanq-minimal-snapshot-evidence-reply",
        **{key: review.snap[key] for key in bound},
        "evidence": {"schemaVersion": 2, "kind": "sanq-minimal-manual-snapshot-content",
                     "instanceSnapshot": projected, "operatorVerification": operator}})
    frames._frame(raw, 64 * 1024)
    return raw


def _prompt(reader, writer, message, choices):
    message += "\n"
    frames._need(writer.write(message) == len(message))
    writer.flush()
    line = reader.readline(128)
    frames._need(type(line) is str and line in choices)
    return line


def review_and_build(review, directory, *, window_start_utc, window_end_utc,
                     witnessed_at_utc, request_sent_at, reader, writer, budget_check=None, live_context=False):
    """One offline human review; retain exact inputs before durable decision.

    Directory is an explicitly confirmed private local directory with the three
    fixed 0600 input files. Create-only copies and the witness are retained in
    the same directory as the existing approval and index. Unknown effects are
    never deleted. A refusal returns no reply. Times model an offline session;
    constructedAt is NOT a VM receipt timestamp. A live private caller may
    supply a monotonic guard and a bounded terminal adapter; the request time
    then represents local observation, not VM send. No SSH IO occurs here.
    """
    frames._need(type(review) is frames.Review)
    try:
        frames._need(type(live_context) is bool and (budget_check is None or callable(budget_check))
                     and (not live_context or callable(budget_check)))
        if budget_check is not None:
            budget_check()
        frames._need(review.manual_protocol and review.phase == 2 and not review.failed
                     and not review.manual_attempted and review.manual_materials is None
                     and review.manual_binding is None and not review.offhost_attempted)
        uid = os.geteuid()
        frames._need(uid > 0 and sys.platform in ("linux", "darwin"))
        fullsync = getattr(admission.fcntl, "F_FULLFSYNC", None) if sys.platform == "darwin" else None
        frames._need(sys.platform != "darwin" or type(fullsync) is int)
        start, end, observed, sent = (manual._utc(value) for value in
            (window_start_utc, window_end_utc, witnessed_at_utc, request_sent_at))
        prepared = manual._utc(review.snap["challengePreparedAt"])
        initial = dt.datetime.now(dt.timezone.utc)
        deadline = min(end, prepared + dt.timedelta(seconds=1800))
        frames._need(start <= prepared <= sent < observed <= initial < deadline
                     and dt.timedelta(0) < end - start <= dt.timedelta(hours=1))

        def check_time():
            if budget_check is not None:
                budget_check()
            now = dt.datetime.now(dt.timezone.utc)
            frames._need(initial <= now < deadline)
            return now

        check_time()
        sts_raw, instance_raw, snapshot_raw = _load_inputs(directory, uid)
        check_time()
        comparison = aws.compare_metadata(review, sts_raw, instance_raw, snapshot_raw,
                                          observed_at=witnessed_at_utc)
        snapshot = aws._json_object(snapshot_raw)["instanceSnapshot"]
        target = review.target
        operator_arn = "arn:aws:iam::" + target["accountId"] + ":user/sanq-operator"
        frames._need(aws._json_object(sts_raw)["Arn"] == operator_arn
                     and sent < evidence._timestamp(snapshot["createdAt"]) <= observed)
        witness = {"schemaVersion": 1, "kind": "sanq-fi-mac-manual-witness-review",
                   "method": "aws-console-cloudshell-human-v1",
                   "sourceSha": review.source, "retentionId": review.retention,
                   **{key: review.snap[key] for key in ("installationId", "challenge", "targetInputSha256",
                       "intentSha256", "writersSha256", "archiveSha256", "receiptSha256")},
                   **{key: target[key] for key in ("accountId", "region", "instanceName", "instanceArn")},
                   "snapshotName": snapshot["name"], "snapshotArn": snapshot["arn"],
                   "operatorIamArn": operator_arn, "windowStartUtc": window_start_utc,
                   "windowEndUtc": window_end_utc, "witnessedAtUtc": witnessed_at_utc,
                   **{key: comparison[key] for key in ("stsPayloadSha256", "instancePayloadSha256", "snapshotPayloadSha256")},
                   **{key: True for key in CLAIMS}}
        raw = frames._canonical(witness)
        frames._frame(raw, 16 * 1024)
        digest = _sha(raw)
        check_time()
        # Show the exact proposed statement, including every claim and digest.
        _prompt(reader, writer,
                ("ACTIVE PRIVATE INSTALLATION / approving evidence may advance root writes; not AWS authentication.\n"
                 if live_context else "OFFLINE ONLY / not AWS authentication or installation approval.\n") +
                "Confirm this is your private off-host local directory, not a VM: " + ascii(directory) + "\n"
                "Confirm every statement, including console, CloudShell, MFA, exact snapshot, "
                "no credentials exported and single window.\n"
                + raw.decode("ascii") + "Type WITNESS " + digest + " to affirm; otherwise stop.",
                ("WITNESS " + digest + "\n",))
        check_time()
        manual.ManualWitnessReview(review).inspect(raw, sts_raw=sts_raw,
            instance_raw=instance_raw, snapshot_raw=snapshot_raw)
        files = tuple(("manual-" + kind + "-" + review.installation + ".json", data)
                      for kind, data in (("sts", sts_raw), ("instance", instance_raw),
                                         ("snapshot", snapshot_raw), ("witness", raw)))
        for name, original in files:
            check_time()
            admission._retain_original(directory, name, original, uid, fullsync)
        review.manual_materials = files
        check_time()
        choice = _prompt(reader, writer,
            "Confirm the retained originals are on your private off-host computer, not the VM.\n"
            "Type APPROVE " + digest + " or REJECT " + digest +
            (" (active evidence decision, may advance installation)." if live_context else " (offline decision only)."),
            ("APPROVE " + digest + "\n", "REJECT " + digest + "\n"))
        check_time()
        with _private_directory(directory, uid) as root:
            for name, original in files:
                frames._need(_readback(root, name, uid, len(original)) == original)
        check_time()
        decision = admission.retain_decision(review, raw, sts_raw=sts_raw, instance_raw=instance_raw,
            snapshot_raw=snapshot_raw, directory=directory, decision=choice.split(" ", 1)[0],
            confirmed_witness_sha256=digest, operator_confirmed_off_host=True)
        check_time()
        if decision["decision"] == "REJECT":
            return {"replyOriginal": None, "evidenceReview": None, "decisionObservation": decision}
        reply = _reply(review)
        built = _stamp(check_time())
        claim = evidence.EvidenceReview(review)
        observation = claim.inspect(reply, request_sent_at=request_sent_at, reply_received_at=built)
        check_time()
        return {"replyOriginal": reply, "evidenceReview": claim, "decisionObservation": decision,
                "evidenceObservation": observation, "constructedAt": built,
                "vmReplyReceivedProven": False, "remoteOperationPerformed": False}
    except BaseException:
        review.failed = True
        raise
