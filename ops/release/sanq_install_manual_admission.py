"""Offline Mac manual decision original; not a VM reply, ACK or permit.

Caller supplies a reviewed local private directory and explicit human decision.
The local clock is not trusted time. A decision observation is never a permit;
the separate manual peer must recheck durable originals through evidence.
One installation ID has one decision in the selected directory; deletion,
directory substitution and privileged rollback are outside this guarantee.
"""
import datetime as dt
import fcntl
import hashlib
import os
import stat
import sys

import sanq_install_frames as frames
import sanq_install_manual_witness as manual
from sanq_install_offhost import _private_directory, _readback, _file_fingerprint


def _retain_original(directory, leaf, raw, uid, fullsync):
    """Shared manual-material create-only persistence; no admission authority."""
    frames._need(type(leaf) is str and leaf not in ("", ".", "..")
                 and "/" not in leaf and type(raw) is bytes and len(raw) > 0)
    with _private_directory(directory, uid) as root:
        free = os.fstatvfs(root)
        frames._need(free.f_bavail * free.f_frsize >= 1024 * 1024 + len(raw))
        fd = os.open(leaf, os.O_RDWR | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW
                     | os.O_CLOEXEC, 0o600, dir_fd=root)
        try:
            before = os.fstat(fd)
            frames._need(stat.S_ISREG(before.st_mode) and before.st_uid == uid
                         and before.st_nlink == 1 and stat.S_IMODE(before.st_mode) == 0o600)
            remaining = memoryview(raw)
            while remaining:
                count = os.write(fd, remaining)
                frames._need(count > 0)
                remaining = remaining[count:]
            os.fsync(fd)
            os.fsync(root)
            if fullsync is not None:
                fcntl.fcntl(fd, fullsync)
            written = os.fstat(fd)
            frames._need(written.st_size == len(raw)
                         and _readback(root, leaf, uid, len(raw)) == raw)
            final = os.fstat(fd)
            frames._need(_file_fingerprint(written) == _file_fingerprint(final)
                         == _file_fingerprint(os.stat(leaf, dir_fd=root, follow_symlinks=False))
                         and (before.st_dev, before.st_ino) == (final.st_dev, final.st_ino))
        finally:
            os.close(fd)


def retain_decision(review, witness_raw, *, sts_raw, instance_raw, snapshot_raw,
                    directory, decision, confirmed_witness_sha256,
                    operator_confirmed_off_host=False):
    """Review exact bytes and persist APPROVE or REJECT, never overwrite.

    Every attempt consumes the decision slot. Refusal, ambiguous filesystem
    results and the legacy observation-only mode terminate the round. Only an
    explicit offline protocol APPROVE can continue to evidence review.
    An existing file is not a successful retry.
    The caller must keep the original witness and AWS payloads separately.
    """
    if type(review) is frames.Review and review.manual_attempted:
        review.failed = True
        raise frames.FrameRejected("manual admission already attempted")
    reviewer = manual.ManualWitnessReview(review)
    review.manual_attempted = True
    continued = False
    try:
        observation = reviewer.inspect(witness_raw, sts_raw=sts_raw,
                                       instance_raw=instance_raw,
                                       snapshot_raw=snapshot_raw)
        frames._need(type(decision) is str and decision in ("APPROVE", "REJECT")
                     and confirmed_witness_sha256 == observation["witnessInputSha256"]
                     and operator_confirmed_off_host is True)
        witness = frames._frame(witness_raw, 16 * 1024)
        now = dt.datetime.now(dt.timezone.utc)
        deadline = min(manual._utc(witness["windowEndUtc"]),
                       manual._utc(review.snap["challengePreparedAt"])
                       + dt.timedelta(seconds=1800))
        frames._need(manual._utc(witness["witnessedAtUtc"]) <= now < deadline)
        uid = os.geteuid()
        frames._need(uid > 0 and sys.platform in ("linux", "darwin"))
        fullsync = getattr(fcntl, "F_FULLFSYNC", None) if sys.platform == "darwin" else None
        frames._need(sys.platform != "darwin" or type(fullsync) is int)
        record = {
            **observation,
            "kind": "sanq-fi-mac-manual-admission-decision",
            "outcome": "MANUAL_DECISION_RECORDED",
            **{key: witness[key] for key in (
                "targetInputSha256", "intentSha256", "writersSha256",
                "archiveSha256", "receiptSha256", "accountId", "region",
                "instanceName", "instanceArn", "snapshotName", "operatorIamArn",
                "windowStartUtc", "windowEndUtc", "witnessedAtUtc")},
            "decision": decision,
            "decidedAtUtc": now.isoformat(timespec="microseconds").replace("+00:00", "Z"),
            "decisionDeadlineUtc": deadline.isoformat(timespec="microseconds").replace("+00:00", "Z"),
            "witnessObservationSha256": hashlib.sha256(frames._canonical(observation)).hexdigest(),
            "trustedTimeProven": False,
        }
        raw = frames._canonical(record)
        frames._need(frames._hex(review.installation, 64))
        leaf = "manual-admission-" + review.installation + ".json"
        _retain_original(directory, leaf, raw, uid, fullsync)
        # A durable record finishing after the window is not a usable decision.
        frames._need(now <= dt.datetime.now(dt.timezone.utc) < deadline)
        result = {**record,
                  "kind": "sanq-fi-mac-manual-admission-observation",
                  "manualAdmissionDecisionDigest": hashlib.sha256(raw).hexdigest(),
                  "localDecisionDurable": True,
                  "syncMethod": "darwin-fullfsync" if fullsync is not None else "posix-fsync"}
        # Only the explicitly offline protocol model can advance after APPROVE.
        # Keep exact immutable inputs; no external permit or reconstructed review.
        if review.manual_protocol and decision == "APPROVE":
            review.manual_original = (directory, leaf, raw, witness_raw,
                                      sts_raw, instance_raw, snapshot_raw)
            continued = True
        return result
    finally:
        if not continued:
            review.failed = True


def approved_original(review):
    """Re-read the exact durable original and recheck all original input bytes.

    Local evidence only. No digest-only or caller-supplied permit is accepted.
    """
    frames._need(type(review) is frames.Review and review.manual_protocol
                 and review.manual_attempted and not review.failed
                 and review.phase in (2, 3) and review.manual_original is not None)
    try:
        directory, leaf, raw, witness_raw, sts_raw, instance_raw, snapshot_raw = review.manual_original
        with _private_directory(directory, os.geteuid()) as root:
            frames._need(_readback(root, leaf, os.geteuid(), len(raw)) == raw)
            if review.manual_materials is not None:
                # D1 has retained the exact source files alongside the decision.
                # Recheck those originals again before evidence or off-host ACK.
                expected = tuple(("manual-" + kind + "-" + review.installation + ".json", data)
                                 for kind, data in (("sts", sts_raw), ("instance", instance_raw),
                                                    ("snapshot", snapshot_raw), ("witness", witness_raw)))
                frames._need(review.manual_materials == expected)
                for name, original in review.manual_materials:
                    frames._need(_readback(root, name, os.geteuid(), len(original)) == original)
        record = frames._frame(raw, 16 * 1024)
        frames._frame(witness_raw, 16 * 1024)
        frames._need(record["decision"] == "APPROVE"
                     and record["witnessInputSha256"] == hashlib.sha256(witness_raw).hexdigest()
                     and all(record[key] == hashlib.sha256(data).hexdigest()
                             for key, data in (("stsPayloadSha256", sts_raw),
                                               ("instancePayloadSha256", instance_raw),
                                               ("snapshotPayloadSha256", snapshot_raw)))
                     and record["sourceSha"] == review.source
                     and record["retentionId"] == review.retention
                     and record["installationId"] == review.installation
                     and record["challenge"] == review.challenge)
        # Phase 2: re-run the original witness validator against the same round.
        if review.phase == 2:
            frames._need(manual._utc(record["decidedAtUtc"]) <= dt.datetime.now(dt.timezone.utc)
                         < manual._utc(record["decisionDeadlineUtc"]))
            observation = manual.ManualWitnessReview(review).inspect(
                witness_raw, sts_raw=sts_raw, instance_raw=instance_raw, snapshot_raw=snapshot_raw)
            frames._need(record["witnessObservationSha256"]
                         == hashlib.sha256(frames._canonical(observation)).hexdigest())
        return raw, witness_raw, manual.aws._json_object(snapshot_raw)["instanceSnapshot"]
    except BaseException:
        review.failed = True
        raise
