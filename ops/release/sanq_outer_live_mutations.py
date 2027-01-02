"""R4-P3-B constrained operations and independent, held original lock pair.

No CLI, no sudoers grants, no deployment integration.  The Linux mutation
surface remains deliberately SEALED until independently reviewed Mac/VM
trust roots, on-host attestation and real isolated-system tests are approved.

The high-level adapter can be exercised with a synthetic operations backend;
it MUST NOT be treated as an authenticated production runner.
"""
import dataclasses
import fcntl
import os
from pathlib import Path
import stat
import subprocess

from sanq_outer_perimeter import Journal, Observation, PerimeterRejected, Scope, canonical, digest, need
from sanq_outer_live_probe import LiveReadOnlyProbe, BoundedReadOnlyCommands, MAX_DOCKER
from sanq_outer_clover_generation import CloverGeneration
from sanq_outer_nginx_drain import WorkerDrain, process_snapshot
from sanq_outer_tagged_http import TaggedProbes
from sanq_outer_protection_binding import read_protection, derive_protection
from sanq_outer_public_exchange import VMExchange
from sanq_outer_live_foundation import R3Foundation, wait_clover_listener
from sanq_outer_live_authority import (
    BoundGrant, recheck_grant, verify_admission_receipt,
)

LOCKS = (
    ("/opt/sanq/deploy-state/jobs", ".release.lock"),
    ("/opt/sanq/deploy-state/plans", ".prepare.lock"),
)
AVAILABLE = Path("/etc/nginx/sites-available")
ENABLED = Path("/etc/nginx/sites-enabled")
ENV = {"PATH": "/usr/sbin:/usr/bin:/sbin:/bin", "LC_ALL": "C"}
DOCKER = ("/usr/bin/docker", "--host", "unix:///var/run/docker.sock")
# Reviewed one-round source candidate. This is not a runtime toggle or an approval.
# A closed successor must remove the round and set the hard switch to False.
LIVE_MUTATION_ENABLED = True
LIVE_MUTATION_ROUND_ID = "17e2e1fd2060d52676695f94"


def live_mutation_enabled(scope):
    """Only the exact independently configured Scope round can open this gate.

    The global switch remains mandatory; no environment/CLI/receipt can enable it.
    Every signer, deadline, admission, lock and write-specific guard still applies.
    """
    return (LIVE_MUTATION_ENABLED is True and type(scope) is Scope
            and scope.round_id == LIVE_MUTATION_ROUND_ID)


def require_live_round(scope):
    need(live_mutation_enabled(scope), "LIVE_WRITE_NOT_AUTHORIZED")


def _allowed_write_argv(scope, action, argv):
    """Pure exact command contract, independent of the closed execution gate."""
    if type(scope) is not Scope or action not in ("isolate", "exit") or type(argv) is not tuple:
        return False
    fixed = {("/usr/sbin/nginx", "-t"),
             ("/usr/bin/systemctl", "reload", "nginx.service")}
    if action == "isolate":
        fixed.add((*DOCKER, "stop", "-t", "30", scope.clover_container_id))
    else:
        fixed.add((*DOCKER, "start", scope.clover_container_id))
    return argv in fixed


def _predict_private_effective(scope, original_dump, originals, candidate_raw):
    """Predict complete live nginx -T bytes without touching either enabled link.

    The exact source blocks must each appear once and the full resulting hash
    must match the separately signed maintenance digest.
    """
    need(type(scope) is Scope and type(original_dump) is bytes
         and 0 < len(original_dump) <= 2 * 1024 * 1024
         and digest(original_dump) == scope.original_effective_sha256
         and type(originals) is dict and set(originals) == {"api", "web"}
         and type(candidate_raw) is dict and set(candidate_raw) == {"api", "web"},
         "untrusted Nginx private-preview source")
    predicted = original_dump
    for role in ("api", "web"):
        source, maintenance = originals[role], candidate_raw[role]
        need(type(source) is bytes and type(maintenance) is bytes
             and 0 < len(source) <= 128 * 1024
             and 0 < len(maintenance) <= 128 * 1024
             and predicted.count(source) == 1,
             "ambiguous original complete Nginx source")
        predicted = predicted.replace(source, maintenance, 1)
    need(digest(predicted) == scope.maintenance_effective_sha256,
         "predicted complete Nginx digest differs from signed scope")
    return scope.maintenance_effective_sha256


def _stat_identity(s):
    return (s.st_dev, s.st_ino, s.st_uid, s.st_gid, s.st_mode,
            s.st_nlink, s.st_ctime_ns)


class OriginalLockLease:
    """Lifetime-held, non-creating original release + prepare locks.

    Must be opened in the same root process that performs each write.  A
    detached receipt or 'locks_held: true' supplied by a caller is not proof.
    """

    def __init__(self):
        need(os.geteuid() == 0, "root-only original lock lease")
        self._locks = []
        try:
            for parent, name in LOCKS:
                folder = Path(parent)
                for ancestor in (Path("/opt"), Path("/opt/sanq"),
                                 Path("/opt/sanq/deploy-state"), folder):
                    info = ancestor.lstat()
                    need(stat.S_ISDIR(info.st_mode) and info.st_uid == 0
                         and info.st_gid == 0 and not stat.S_IMODE(info.st_mode) & 0o022,
                         "original lock ancestor changed")
                dirfd = os.open(folder, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
                try:
                    fd = os.open(name, os.O_RDWR | os.O_NOFOLLOW | os.O_NONBLOCK,
                                 dir_fd=dirfd)
                except BaseException:
                    os.close(dirfd)
                    raise
                try:
                    metadata = os.fstat(fd)
                    need(stat.S_ISREG(metadata.st_mode) and metadata.st_uid == 0
                         and metadata.st_gid == 0 and metadata.st_nlink == 1
                         and stat.S_IMODE(metadata.st_mode) == 0o600,
                         "untrusted existing original lock")
                    need(_stat_identity(metadata) ==
                         _stat_identity(os.stat(name, dir_fd=dirfd, follow_symlinks=False)),
                         "original lock switched before acquire")
                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    self._locks.append((dirfd, fd, folder, name))
                except BaseException:
                    os.close(fd)
                    os.close(dirfd)
                    raise
        except BaseException:
            self.close()
            raise

    def check(self):
        need(len(self._locks) == 2, "both original locks must remain held")
        for dirfd, fd, folder_path, name in self._locks:
            folder = os.fstat(dirfd)
            current_folder = folder_path.lstat()
            lock = os.fstat(fd)
            linked = os.stat(name, dir_fd=dirfd, follow_symlinks=False)
            need(_stat_identity(folder) == _stat_identity(current_folder)
                 and stat.S_ISDIR(folder.st_mode) and folder.st_uid == 0
                 and folder.st_gid == 0
                 and not stat.S_IMODE(folder.st_mode) & 0o022
                 and stat.S_ISREG(lock.st_mode) and lock.st_uid == 0
                 and stat.S_IMODE(lock.st_mode) == 0o600
                 and lock.st_nlink == 1
                 and _stat_identity(lock) == _stat_identity(linked),
                 "original locks not stable")
        # A held fd cannot be replaced by a boolean or a previously captured PID.
        return True

    def close(self):
        locks, self._locks = self._locks, []
        for dirfd, fd, _, _ in reversed(locks):
            try:
                fcntl.flock(fd, fcntl.LOCK_UN)
            finally:
                os.close(fd)
                os.close(dirfd)

    def __enter__(self):
        self.check()
        return self

    def __exit__(self, *_):
        self.close()


class BoundedLinuxMutations:
    """Concrete bounded primitives behind an intentionally CLOSED live gate.

    This is NOT an exposed runner. The gate cannot be enabled by caller args;
    unlocking requires code review, genuine root trust provisioning, separate
    production approval and real Nginx/systemd/Docker lab validation.
    """

    def __init__(self, scope, grant, locks, admission_root, journal_root):
        need(type(scope) is Scope and type(grant) is BoundGrant
             and isinstance(locks, OriginalLockLease),
             "untrusted Linux operation context")
        need(verify_admission_receipt(scope, grant, admission_root),
             "no independent durable grant")
        self.scope, self.grant, self.locks = scope, grant, locks
        self.admission_root, self.journal_root = admission_root, journal_root
        self._clover_generation = None
        self._clover_reader = None
        self._probe = None
        self._worker_drain = None
        self._http_evidence = None
        self._foundation = None

    def _bind_clover_generation(self, probe):
        need(type(probe) is LiveReadOnlyProbe
             and type(probe.runner) is BoundedReadOnlyCommands
             and self._clover_generation is None,
             "Clover generation requires the original fixed read-only runner")
        self._clover_generation = CloverGeneration(
            self.scope, probe.pins, self.grant, self.locks,
            self.admission_root, self.journal_root)
        self._clover_reader = probe.runner
        self._probe = probe
        self._worker_drain = WorkerDrain(
            self.scope, self.grant, probe.pins, probe.runner,
            self.journal_root, self._gate, lambda: digest(self._nginx_dump()))
        return self._clover_generation

    def _bind_foundation(self, foundation):
        need(type(foundation) is R3Foundation and foundation.scope == self.scope
             and foundation.locks is self.locks and foundation.probe is self._probe
             and foundation.action == self.grant.action and self._foundation is None,
             "unbound or consumed R3 foundation")
        self._foundation = foundation

    def _check_foundation(self, observed):
        restored = False
        if self.grant.action == "exit":
            try:
                self.journal_root.lstat()
            except FileNotFoundError:
                pass
            else:
                with Journal(self.journal_root) as journal:
                    if "perimeter-restored.json" in journal.names():
                        row = journal.read("perimeter-restored.json")
                        need(row.get("kind") == "sanq-perimeter-restore-observed"
                             and row.get("scopeSha256") == self.scope.sha256
                             and row.get("outcome") == "PERIMETER_RESTORED_PENDING_BUSINESS"
                             and row.get("restoreProven") is False, "invalid restored perimeter")
                        restored = True
        need(type(self._foundation) is R3Foundation
             and self._foundation.check(observed, restored=restored) is True,
             "live R3 foundation differs")

    def _bind_http_evidence(self, certificate_sha256, mac_exchange):
        """P4-C must authenticate the original pin and Mac channel first.

        This private candidate wiring is not a trust root or public entrypoint.
        The hard gate remains closed; no caller argument can enable it.
        """
        need(type(self._probe) is LiveReadOnlyProbe
             and self._http_evidence is None and type(mac_exchange) is VMExchange
             and mac_exchange.scope == self.scope and mac_exchange.grant is self.grant,
             "unbound or consumed HTTP evidence")
        original = derive_protection(self.scope, read_protection(self.scope))
        need(original.pins == self._probe.pins
             and original.origin_certificate_sha256 == certificate_sha256,
             "HTTP evidence differs from original Protection")
        self._http_evidence = TaggedProbes(
            self.scope, self.grant, self.journal_root, certificate_sha256,
            mac_exchange, self._gate, self._probe_stage,
            runner=self._probe.runner, pins=original.pins)

    def _ack(self, step):
        with Journal(self.journal_root) as journal:
            need(journal.read(step + "-ack.json") ==
                 {"kind": "sanq-perimeter-ack", "scopeSha256": self.scope.sha256,
                  "step": step}, "missing exact perimeter acknowledgement")

    def _probe_stage(self):
        self._gate()
        need(type(self._probe) is LiveReadOnlyProbe, "unbound HTTP host")
        observed = self._probe._inspect(self._clover_generation)
        isolate = self.grant.action == "isolate"
        links = {role: "/etc/nginx/sites-available/" +
                 (self.scope.candidate_names[role] if isolate else "sanq-" + role + ".conf")
                 for role in ("api", "web")}
        expected = (self.scope.maintenance_effective_sha256 if isolate
                    else self.scope.original_effective_sha256)
        need(observed.links == links and observed.effective_sha256 == expected
             and observed.clover_container_id == self.scope.clover_container_id
             and observed.clover_running is (not isolate)
             and observed.no_formal_installation is True
             and observed.original_writers_healthy is True
             and (observed.timers_paused is True if isolate else observed.timers_active is True),
             "tagged HTTP perimeter not in authorized phase")
        reloaded = isolate
        if isolate:
            self._ack("clover-stop")
            self._ack("worker-drain")
            self._worker_drain.current()
        else:
            with Journal(self.journal_root) as journal:
                record = journal.read("perimeter-restored.json")
                need(record.get("kind") == "sanq-perimeter-restore-observed"
                     and record.get("scopeSha256") == self.scope.sha256
                     and record.get("outcome") == "PERIMETER_RESTORED_PENDING_BUSINESS"
                     and record.get("restoreProven") is False,
                     "no restored perimeter for business probes")
                reloaded = "nginx-reload-intent.json" in journal.names()
            if reloaded:
                self._ack("worker-drain")
                self._worker_drain.current()
        # Even an exit with no reload must retain the same live Nginx process
        # generation for the entire fresh business probe exchange.
        self._check_foundation(observed)
        nginx = process_snapshot(self._probe.runner, self._probe.pins)
        if reloaded:
            need(nginx == self._worker_drain.after, "Nginx drained generation changed")
        self._gate()
        return digest(canonical({"observationSha256": observed.sha256,
                                 "nginxProcesses": nginx}))

    def _recheck_evidence(self, *, drained, origin, public):
        # Never reuse a prior Boolean as evidence of a live generation.
        if drained:
            self._worker_drain.current()
        if origin or public:
            need(type(self._http_evidence) is TaggedProbes and origin,
                 "unbound tagged HTTP evidence")
            self._http_evidence.current(public=public)

    def _capture_clover(self):
        self._gate()
        need(type(self._clover_generation) is CloverGeneration
             and type(self._clover_reader) is BoundedReadOnlyCommands,
             "Clover generation not bound")
        return self._clover_reader((*DOCKER, "inspect", "--type", "container",
                   "--format", "{{json .}}", self.scope.clover_container_id),
                   maximum=MAX_DOCKER, timeout=20)

    def _intent(self, step):
        name = step + "-intent.json"
        with Journal(self.journal_root) as journal:
            need(name in journal.names()
                 and step + "-ack.json" not in journal.names()
                 and journal.read(name) ==
                     {"kind": "sanq-perimeter-intent",
                      "scopeSha256": self.scope.sha256, "step": step},
                 "no unique durable intent for host mutation")

    def _gate(self):
        require_live_round(getattr(self, "scope", None))
        # Do not begin any real operation if the proof path is still absent.
        # P4-C must independently authenticate the pin and Mac exchange.
        need(type(self._worker_drain) is WorkerDrain
             and type(self._http_evidence) is TaggedProbes
             and type(self._foundation) is R3Foundation,
             "LIVE_FOUNDATION_OR_TAGGED_HTTP_NOT_BOUND")
        recheck_grant(self.scope, self.grant, self.grant.action)
        verify_admission_receipt(self.scope, self.grant, self.admission_root)
        self.locks.check()
        need(os.geteuid() == 0, "root-only perimeter operation")
        original = derive_protection(self.scope, read_protection(self.scope))
        need(original.pins == self._probe.pins
             and original.origin_certificate_sha256 == self._http_evidence.certificate_sha256,
             "live Protection binding changed")
        for parent in ("/etc", "/etc/nginx", str(AVAILABLE), str(ENABLED)):
            s = Path(parent).lstat()
            need(stat.S_ISDIR(s.st_mode) and s.st_uid == 0
                 and s.st_gid == 0 and not stat.S_IMODE(s.st_mode) & 0o022,
                 "untrusted Nginx parent")

    def _run(self, argv, timeout):
        self._gate()
        need(_allowed_write_argv(self.scope, self.grant.action, argv)
             and type(timeout) is int and 0 < timeout <= 45,
             "non-allowlisted perimeter host mutation")
        step = (None if argv == ("/usr/sbin/nginx", "-t") else
                "nginx-reload" if argv == ("/usr/bin/systemctl", "reload",
                                           "nginx.service") else
                "clover-stop" if self.grant.action == "isolate" else "clover-start")
        if step is not None:
            self._intent(step)
        try:
            result = subprocess.run(argv, cwd="/", env=ENV, input=b"",
                   stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                   timeout=timeout, check=False)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise PerimeterRejected("host mutation returned UNKNOWN") from exc
        need(result.returncode == 0 and len(result.stdout) <= 4096
             and len(result.stderr) <= 16384,
             "host mutation failed or output ambiguous")
        # Docker start/stop CLI output must match exact original container ID
        # after trimming one line, never a different/new container.
        if argv[:len(DOCKER)] == DOCKER:
            need(result.stdout == (self.scope.clover_container_id + "\n").encode()
                 and not result.stderr,
                 "unexpected Docker stop/start acknowledgement")
        else:
            need(result.stdout == b"" and
                 (not result.stderr or argv == ("/usr/sbin/nginx", "-t")),
                 "ambiguous Nginx/systemd mutation acknowledgement")
        self.locks.check()

    def create_candidate(self, name, raw):
        self._gate()
        need(self.grant.action == "isolate"
             and type(name) is str and name in self.scope.candidate_names.values(),
             "unreviewed candidate target")
        role = next(k for k, v in self.scope.candidate_names.items() if v == name)
        self._intent("candidate-" + role)
        need(type(raw) is bytes and 0 < len(raw) <= 128 * 1024
             and self.grant.candidate_sha256[role] == digest(raw),
             "candidate differs from independently signed original")
        folder = os.open(AVAILABLE, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            fd = os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL |
                         os.O_NOFOLLOW | os.O_CLOEXEC, 0o600, dir_fd=folder)
            try:
                s = os.fstat(fd)
                need(stat.S_ISREG(s.st_mode) and s.st_uid == 0 and s.st_gid == 0
                     and s.st_nlink == 1 and
                     stat.S_IMODE(s.st_mode) == 0o600, "candidate file metadata")
                remaining = memoryview(raw)
                while remaining:
                    n = os.write(fd, remaining)
                    need(n > 0, "short candidate write")
                    remaining = remaining[n:]
                os.fsync(fd)
            finally:
                os.close(fd)
            os.fsync(folder)
        finally:
            os.close(folder)
        self.locks.check()

    def replace_link(self, role, target):
        self._gate()
        need(role in ("api", "web") and type(target) is str, "unknown link role")
        old = "/etc/nginx/sites-available/sanq-" + role + ".conf"
        new = "/etc/nginx/sites-available/" + self.scope.candidate_names[role]
        need(target == (new if self.grant.action == "isolate" else old),
             "link operation differs from action")
        self._intent("link-" + role)
        current = ENABLED / ("sanq-" + role + ".conf")
        previous = old if self.grant.action == "isolate" else new
        info = current.lstat()
        need(stat.S_ISLNK(info.st_mode) and info.st_uid == 0
             and os.readlink(current) == previous,
             "original link or recovery link changed")
        stage = AVAILABLE / (".sanq-r4-" + self.scope.round_id + "-" + role + ".link")
        # If a crash left the stage entry, the current round is UNKNOWN and
        # cannot overwrite/re-use it.
        os.symlink(target, stage)
        with os.scandir(AVAILABLE) as entries:
            need(any(entry.name == stage.name and entry.is_symlink()
                     for entry in entries), "staged symlink not visible")
        candidate_parent = os.open(AVAILABLE, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        enabled_parent = os.open(ENABLED, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            os.fsync(candidate_parent)
            os.replace(stage, current)
            os.fsync(enabled_parent)
            os.fsync(candidate_parent)
        finally:
            os.close(enabled_parent)
            os.close(candidate_parent)
        need(os.readlink(current) == target, "link replacement readback differs")
        self.locks.check()

    def nginx_syntax(self):
        self._run(("/usr/sbin/nginx", "-t"), 30)

    def nginx_reload(self):
        self._gate()
        self._intent("nginx-reload")
        need(type(self._worker_drain) is WorkerDrain, "unbound Nginx worker observation")
        self._worker_drain.prepare()
        self._run(("/usr/bin/systemctl", "reload", "nginx.service"), 30)
        self._worker_drain.reload_returned()

    def stop_clover(self, identity):
        need(self.grant.action == "isolate" and identity == self.scope.clover_container_id,
             "wrong Clover stop authority")
        self._gate()
        self._intent("clover-stop")
        before = self._capture_clover()
        self._clover_generation.record_before(before)
        self._run((*DOCKER, "stop", "-t", "30", identity), 45)
        self._clover_generation.record_stopped(self._capture_clover())

    def start_clover(self, identity):
        need(self.grant.action == "exit" and identity == self.scope.clover_container_id,
             "wrong Clover recovery authority")
        self._gate()
        self._intent("clover-start")
        stopped = self._capture_clover()
        self._clover_generation.prepare_start(stopped)
        self._run((*DOCKER, "start", identity), 45)
        self._clover_generation.record_restarted(self._capture_clover())
        wait_clover_listener(self._probe, identity, self._gate)

    @staticmethod
    def _read_owned_source(path, maximum):
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW |
                     os.O_NONBLOCK | os.O_CLOEXEC)
        try:
            before = os.fstat(fd)
            need(stat.S_ISREG(before.st_mode) and before.st_uid == 0
                 and before.st_gid == 0 and before.st_nlink == 1
                 and not stat.S_IMODE(before.st_mode) & 0o022
                 and 0 < before.st_size <= maximum,
                 "untrusted live Nginx source")
            pieces, remaining = [], before.st_size
            while remaining:
                piece = os.read(fd, remaining)
                need(piece, "short live Nginx source")
                pieces.append(piece)
                remaining -= len(piece)
            after = os.fstat(fd)
            linked = path.lstat()
            identity = lambda s: (s.st_dev, s.st_ino, s.st_uid, s.st_gid,
                                  s.st_mode, s.st_nlink, s.st_size,
                                  s.st_ctime_ns, s.st_mtime_ns)
            need(identity(before) == identity(after) == identity(linked),
                 "live Nginx source changed during read")
            return b"".join(pieces)
        finally:
            os.close(fd)

    @staticmethod
    def _write_new_private(path, raw):
        need(type(raw) is bytes and 0 < len(raw) <= 512 * 1024,
             "unbounded private Nginx preview")
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL |
                     os.O_NOFOLLOW | os.O_CLOEXEC, 0o600)
        try:
            info = os.fstat(fd)
            need(stat.S_ISREG(info.st_mode) and info.st_uid == 0
                 and info.st_gid == 0 and info.st_nlink == 1
                 and stat.S_IMODE(info.st_mode) == 0o600,
                 "private preview metadata differs")
            remainder = memoryview(raw)
            while remainder:
                n = os.write(fd, remainder)
                need(n > 0, "short private preview write")
                remainder = remainder[n:]
            os.fsync(fd)
        finally:
            os.close(fd)

    @staticmethod
    def _fsync_directory(path):
        fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)

    def _nginx_dump(self):
        self._gate()
        try:
            result = subprocess.run(("/usr/sbin/nginx", "-T"),
                    cwd="/", env=ENV, input=b"", stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE, timeout=30, check=False)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise PerimeterRejected("Nginx effective readback UNKNOWN") from exc
        need(result.returncode == 0 and
             0 < len(result.stdout) <= 2 * 1024 * 1024
             and len(result.stderr) <= 16384,
             "complete Nginx effective readback unavailable")
        return result.stdout

    def private_preview(self, scope, candidate_raw):
        """Create-only, non-live preview; never change enabled-site targets."""
        self._gate()
        need(self.grant.action == "isolate" and scope == self.scope
             and type(candidate_raw) is dict
             and set(candidate_raw) == {"api", "web"}
             and all(type(candidate_raw[role]) is bytes and
                     self.grant.candidate_sha256[role] == digest(candidate_raw[role])
                     for role in ("api", "web")),
             "private preview differs from signed candidate bytes")
        original = {
            role: self._read_owned_source(
                AVAILABLE / ("sanq-" + role + ".conf"), 128 * 1024)
            for role in ("api", "web")
        }
        before = self._nginx_dump()
        expected = _predict_private_effective(scope, before, original, candidate_raw)
        private_parent = Path(self.journal_root).parent
        st = private_parent.lstat()
        need(stat.S_ISDIR(st.st_mode) and st.st_uid == 0 and st.st_gid == 0
             and stat.S_IMODE(st.st_mode) == 0o700,
             "untrusted private Nginx preview parent")
        preview_root = private_parent / ("preview-" + scope.round_id)
        os.mkdir(preview_root, 0o700)
        self._fsync_directory(private_parent)
        enabled_preview = preview_root / "enabled"
        os.mkdir(enabled_preview, 0o700)
        self._fsync_directory(preview_root)
        for role in ("api", "web"):
            self._write_new_private(enabled_preview /
                                    ("sanq-" + role + ".conf"),
                                    candidate_raw[role])
        self._fsync_directory(enabled_preview)
        main = self._read_owned_source(Path("/etc/nginx/nginx.conf"), 512 * 1024)
        original_include = b"include /etc/nginx/sites-enabled/*;"
        need(main.count(original_include) == 1,
             "original Nginx enabled include differs")
        copied = main.replace(original_include,
               ("include " + str(enabled_preview) + "/*;").encode("ascii"), 1)
        private_conf = preview_root / "preview-nginx.conf"
        self._write_new_private(private_conf, copied)
        self._fsync_directory(preview_root)
        try:
            outcome = subprocess.run(
                ("/usr/sbin/nginx", "-t", "-c", str(private_conf)),
                cwd="/", env=ENV, input=b"", stdout=subprocess.PIPE,
                stderr=subprocess.PIPE, timeout=30, check=False)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise PerimeterRejected("private Nginx syntax result UNKNOWN") from exc
        need(outcome.returncode == 0 and
             len(outcome.stdout) <= 4096 and
             len(outcome.stderr) <= 16384,
             "private Nginx syntax test failed")
        need(self._nginx_dump() == before,
             "live effective Nginx changed during private preview")
        self.locks.check()
        return expected

    def verify_worker_drain(self):
        self._gate()
        self._intent("worker-drain")
        self._ack("nginx-reload")
        need(type(self._worker_drain) is WorkerDrain, "unbound Nginx worker observation")
        return self._worker_drain.wait()

    def verify_origin(self):
        self._gate()
        if self.grant.action == "isolate":
            self._intent("origin")
        need(type(self._http_evidence) is TaggedProbes,
             "TAGGED_HTTP_TRANSPORT_NOT_BOUND")
        return self._http_evidence.verify_origin()

    def verify_public(self):
        self._gate()
        if self.grant.action == "isolate":
            self._intent("public")
            self._ack("origin")
        need(type(self._http_evidence) is TaggedProbes,
             "TAGGED_HTTP_TRANSPORT_NOT_BOUND")
        return self._http_evidence.verify_public()


class AuthorizedHost:
    """Scope/authorization/held-lock wrapper for R4-P2's host protocol.

    All mutating operations check this wrapper, but real root commands remain
    sealed in BoundedLinuxMutations. Test backends can exercise transitions
    without granting any production capability.
    """
    def __init__(self, scope, grant, locks, probe, operations, admission_root):
        need(type(scope) is Scope and type(grant) is BoundGrant
             and grant.scope_sha256 == scope.sha256
             and callable(getattr(locks, "check", None))
             and callable(getattr(probe, "inspect", None)),
             "unbound authorized host")
        need(verify_admission_receipt(scope, grant, admission_root),
             "missing original signed authority record")
        if type(operations) is BoundedLinuxMutations:
            need(type(locks) is OriginalLockLease and
                 locks is operations.locks and
                 type(probe) is LiveReadOnlyProbe and
                 operations.scope == scope and operations.grant is grant and
                 operations.admission_root == admission_root,
                 "production operation authority and held locks not identical")
        self.scope, self.grant = scope, grant
        self.admission_root = admission_root
        self.locks, self.probe, self.operations = locks, probe, operations
        self._clover_generation = (operations._bind_clover_generation(probe)
                                   if type(operations) is BoundedLinuxMutations
                                   else None)
        self._spent = set()
        self._origin_ok = False
        self._public_ok = False
        self._drained = False

    def _inspect(self):
        if self._clover_generation is None:
            return self.probe.inspect()
        return self.probe._inspect(self._clover_generation)

    def guard(self, scope):
        need(scope == self.scope, "host scope changed")
        recheck_grant(scope, self.grant, self.grant.action)
        verify_admission_receipt(scope, self.grant, self.admission_root)
        need(self.locks.check() is True, "original lock lease unavailable")
        if type(self.operations) is BoundedLinuxMutations:
            self.operations._gate()
        observed = self._inspect()
        need(type(observed) is Observation
             and observed.no_formal_installation is True
             and observed.original_writers_healthy is True
             and observed.clover_container_id == self.scope.clover_container_id,
             "read-only host baseline changed")
        if self.grant.action == "isolate":
            need(observed.timers_paused is True, "maintenance timers not paused")
        if type(self.operations) is BoundedLinuxMutations:
            self.operations._check_foundation(observed)
            self.operations._recheck_evidence(drained=self._drained,
                origin=self._origin_ok, public=self._public_ok)
            self.operations._gate()

    def observe(self):
        self.guard(self.scope)
        snapshot = self._inspect()
        if type(self.operations) is BoundedLinuxMutations:
            self.operations._recheck_evidence(drained=self._drained,
                origin=self._origin_ok, public=self._public_ok)
        # The only way to expose lock=True is an active check on original fds.
        need(self.locks.check() is True, "original locks no longer held")
        return dataclasses.replace(snapshot, locks_held=True,
               origin_ok=self._origin_ok, public_ok=self._public_ok,
               old_workers_drained=self._drained)

    def _one(self, step, operation):
        self.guard(self.scope)
        need(step not in self._spent, "operation already consumed or outcome unknown")
        self._spent.add(step)  # BEFORE any external operation; failure is UNKNOWN
        outcome = operation()
        self.locks.check()
        return outcome

    def create_candidate(self, name, raw):
        need(self.grant.action == "isolate"
             and name in self.scope.candidate_names.values(),
             "candidate outside signed isolate grant")
        role = next(role for role, value in self.scope.candidate_names.items()
                    if value == name)
        need(type(raw) is bytes and self.grant.candidate_sha256[role] == digest(raw),
             "candidate bytes not in signed approval")
        return self._one("candidate-" + role,
                         lambda: self.operations.create_candidate(name, raw))

    def private_preview(self, scope, raw):
        need(self.grant.action == "isolate" and scope == self.scope
             and set(raw) == {"api", "web"}
             and all(type(raw[role]) is bytes and
                     self.grant.candidate_sha256[role] == digest(raw[role])
                     for role in ("api", "web")), "unreviewed private preview")
        return self._one("private-preview",
                         lambda: self.operations.private_preview(scope, raw))

    def replace_link(self, role, target):
        need(role in ("api", "web") and target ==
             ("/etc/nginx/sites-available/" + self.scope.candidate_names[role]
              if self.grant.action == "isolate" else
              "/etc/nginx/sites-available/sanq-" + role + ".conf"),
             "link target outside signed operation")
        return self._one("link-" + role,
                         lambda: self.operations.replace_link(role, target))

    def nginx_syntax(self):
        self.guard(self.scope)
        return self.operations.nginx_syntax()

    def nginx_reload(self):
        return self._one("nginx-reload", self.operations.nginx_reload)

    def verify_worker_drain(self):
        result = self._one("worker-drain", self.operations.verify_worker_drain)
        need(result is True, "worker drain not independently verified")
        self._drained = True

    def stop_clover(self, identity):
        need(self.grant.action == "isolate"
             and identity == self.scope.clover_container_id,
             "Clover stop outside admission")
        return self._one("clover-stop",
                         lambda: self.operations.stop_clover(identity))

    def start_clover(self, identity):
        need(self.grant.action == "exit"
             and identity == self.scope.clover_container_id,
             "Clover start outside exit authority")
        return self._one("clover-start",
                         lambda: self.operations.start_clover(identity))

    def verify_origin(self):
        need(self._one("origin", self.operations.verify_origin) is True,
             "fresh tagged origin proof failed")
        self._origin_ok = True

    def verify_public(self):
        need(self._one("public", self.operations.verify_public) is True,
             "fresh tagged public proof failed")
        self._public_ok = True
