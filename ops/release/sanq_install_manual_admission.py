"""Offline Mac manual decision original; not a VM reply, ACK or permit.

Caller supplies a reviewed local private directory and explicit human decision.
The local clock is not trusted time. No live client may consume this result yet.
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


def retain_decision(review, witness_raw, *, sts_raw, instance_raw, snapshot_raw,
                    directory, decision, confirmed_witness_sha256,
                    operator_confirmed_off_host=False):
    """Review exact bytes and persist APPROVE or REJECT, never overwrite.

    Every attempt consumes this in-memory round, including a refusal or
    ambiguous filesystem result. An existing file is not a successful retry.
    The caller must keep the original witness and AWS payloads separately.
    """
    reviewer = manual.ManualWitnessReview(review)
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
        # A durable record finishing after the window is not a usable decision.
        frames._need(now <= dt.datetime.now(dt.timezone.utc) < deadline)
        return {**record,
                "kind": "sanq-fi-mac-manual-admission-observation",
                "manualAdmissionDecisionDigest": hashlib.sha256(raw).hexdigest(),
                "localDecisionDurable": True,
                "syncMethod": "darwin-fullfsync" if fullsync is not None else "posix-fsync"}
    finally:
        # Even APPROVE does not enable the old authenticated-session path.
        review.failed = True
