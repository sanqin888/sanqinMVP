"""Mac-local create-only attempt guard; never a VM permit or success record."""
import datetime as dt
import fcntl
import os
from pathlib import Path
import sys

import sanq_install_frames as frames
import sanq_install_manual_admission as admission
import sanq_install_manual_witness as witness
import sanq_install_offhost as offhost

ROOT_NAME = ".sanq-install-attempts"


class Attempt:
    """One retention slot per fixed operator home, independent of source/window.

    This is a guard against accidental resubmission, not protection against
    deliberate local deletion, rollback, a second account or another Mac.
    No cleanup, overwrite or unlock API is provided.
    """
    def __init__(self, target, source, retention, directory, *, window_start_utc, window_end_utc):
        frames._need(frames._hex(source, 40) and frames._hex(retention, 64))
        self.uid = os.geteuid()
        frames._need(self.uid > 0 and sys.platform in ("darwin", "linux"))
        self.home = Path(target["home"])
        self.root = self.home / ROOT_NAME
        self.leaf = retention + ".json"
        self.target = target
        self.source, self.retention = source, retention
        self.directory = directory
        self.start, self.end = window_start_utc, window_end_utc
        self.review = None
        self.raw = None
        self.consumed = False
        self.durable = False
        self.launch_boundary_reached = False
        self.root_identity = None
        self.directory_identity = None
        self.file_identity = None
        frames._need(self.home.is_absolute() and self.home == self.home.resolve()
                     and type(directory) is str)
        path = Path(directory)
        profile = self.home / ".sanq-deploy"
        frames._need(path.is_absolute() and str(path) == directory
                     and not any(path == item or item in path.parents or path in item.parents
                                 for item in (self.root, profile)))
        self._window()
        target["check"]()
        with offhost._private_directory(directory, self.uid) as fd:
            self.directory_identity = offhost._identity(os.fstat(fd))

    def _window(self):
        now = dt.datetime.now(dt.timezone.utc)
        start, end = witness._utc(self.start), witness._utc(self.end)
        frames._need(start <= now < end and dt.timedelta(0) < end-start <= dt.timedelta(hours=1))
        return now

    def _directory_check(self):
        self.target["check"]()
        with offhost._private_directory(self.directory, self.uid) as fd:
            frames._need(offhost._identity(os.fstat(fd)) == self.directory_identity)

    def bind(self, review):
        frames._need(self.review is None and not self.consumed
                     and type(review) is frames.Review and review.manual_protocol
                     and review.phase == 0 and not review.failed
                     and (review.source, review.retention) == (self.source, self.retention)
                     and review.target["sshTarget"] == self.target["host"]
                     and review.target["sshHostKeySha256"] == self.target["fingerprint"])
        self._window()
        self._directory_check()
        self.review = review

    def _ensure_root(self):
        self.target["check"]()
        fd = os.open(self.home, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC)
        try:
            before = offhost._identity(os.fstat(fd))
            info = os.fstat(fd)
            frames._need(info.st_uid == self.uid and not info.st_mode & 0o7022
                         and before == offhost._identity(os.stat(self.home, follow_symlinks=False)))
            try:
                os.mkdir(ROOT_NAME, mode=0o700, dir_fd=fd)
            except FileExistsError:
                pass
            # The entry in the parent must be durable as well as the record.
            os.fsync(fd)
            frames._need(before == offhost._identity(os.fstat(fd))
                         == offhost._identity(os.stat(self.home, follow_symlinks=False)))
            self.target["check"]()
        finally:
            os.close(fd)

    def consume(self):
        """Only called after exact START; unknown filesystem effects consume locally."""
        frames._need(self.review is not None and not self.consumed
                     and not self.review.failed and self.review.phase == 0)
        now = self._window()
        self._directory_check()
        self.consumed = True
        self._ensure_root()
        fullsync = getattr(fcntl, "F_FULLFSYNC", None) if sys.platform == "darwin" else None
        frames._need(sys.platform != "darwin" or type(fullsync) is int)
        record = {"schemaVersion": 1, "kind": "sanq-install-manual-attempt",
                  "outcome": "LOCAL_START_CONSUMED_BEFORE_SSH",
                  "sourceSha": self.source, "retentionId": self.retention,
                  "targetInputSha256": self.review.target_sha,
                  "instanceArn": self.review.target["instanceArn"],
                  "sshHostKeySha256": self.review.target["sshHostKeySha256"],
                  "offHostDirectory": self.directory,
                  "windowStartUtc": self.start, "windowEndUtc": self.end,
                  "recordedAtUtc": now.isoformat(timespec="microseconds").replace("+00:00", "Z"),
                  "remoteLaunchProven": False, "installationComplete": False,
                  "canExecute": False, "restoreProven": False, "readyToInstall": False}
        raw = frames._canonical(record)
        frames._need(len(raw) <= 32768)
        with offhost._private_directory(str(self.root), self.uid) as fd:
            self.root_identity = offhost._identity(os.fstat(fd))
            admission._retain_original(str(self.root), self.leaf, raw, self.uid, fullsync)
            frames._need(offhost._readback(fd, self.leaf, self.uid, len(raw)) == raw)
            self.file_identity = offhost._file_fingerprint(
                os.stat(self.leaf, dir_fd=fd, follow_symlinks=False))
        self.raw = raw
        self.durable = True
        self.verify()
        self._window()

    def verify(self):
        frames._need(self.consumed and self.durable and type(self.raw) is bytes)
        self._directory_check()
        with offhost._private_directory(str(self.root), self.uid) as fd:
            frames._need(offhost._identity(os.fstat(fd)) == self.root_identity
                         and offhost._readback(fd, self.leaf, self.uid, len(self.raw)) == self.raw
                         and offhost._file_fingerprint(os.stat(self.leaf, dir_fd=fd,
                             follow_symlinks=False)) == self.file_identity)

    def before_launch(self):
        frames._need(not self.launch_boundary_reached)
        self.verify()
        self._window()
        # Set before Popen: a signal or exception here is conservatively unknown.
        self.launch_boundary_reached = True
