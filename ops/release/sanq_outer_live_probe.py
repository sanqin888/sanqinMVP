"""Read-only, on-host R4 perimeter evidence probe (not an execution adapter).

This module deliberately exposes NO methods for create/link/reload/start/stop.
The R4-P2 state machine therefore cannot use it to mutate production: its
Observation always reports locks_held=False and NO Origin/Public authorization.
A future private Mac/VM admission adapter must prove those missing facts using
fresh independent evidence, not reinterpret this result as permission.
"""
import dataclasses
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess

from sanq_outer_perimeter import Observation, PerimeterRejected, Scope, need


DOCKER = ("/usr/bin/docker", "--host", "unix:///var/run/docker.sock")
NGINX = ("/usr/sbin/nginx", "-T")
VHOSTS = {"api": "sanq-api.conf", "web": "sanq-web.conf"}
ROLES = ("api", "web", "worker", "db")
TIMERS = ("sanq-backup.timer", "apt-daily.timer", "apt-daily-upgrade.timer")
NGINX_PROPERTIES = ("Id", "LoadState", "ActiveState", "SubState",
                    "MainPID", "ControlPID", "NeedDaemonReload", "InvocationID")
TIMER_PROPERTIES = ("Id", "LoadState", "ActiveState", "SubState", "UnitFileState")
STATE_DIRS = ("/opt/sanq/deploy-state/installation-runs",
              "/opt/sanq/deploy-state/maintenance")
CONTAINER_ID = re.compile(r"[0-9a-f]{64}\Z")
IMAGE_ID = re.compile(r"sha256:[0-9a-f]{64}\Z")
UNIT_NAME = re.compile(r"sanq-runtime-install-[0-9a-f]{64}\.service\Z")
MAX_NGINX = 2 * 1024 * 1024
MAX_DOCKER = 256 * 1024
MAX_SYSTEMD = 64 * 1024


@dataclasses.dataclass(frozen=True)
class ContainerPin:
    container_id: str
    image_id: str
    started_at: str
    restart_count: int

    def __post_init__(self):
        need(type(self.container_id) is str and CONTAINER_ID.fullmatch(self.container_id),
             "invalid protected Docker container ID")
        need(type(self.image_id) is str and IMAGE_ID.fullmatch(self.image_id),
             "invalid protected Docker image")
        need(type(self.started_at) is str and len(self.started_at) <= 48
             and self.started_at.endswith("Z"), "invalid protected Docker generation")
        need(type(self.restart_count) is int and self.restart_count >= 0,
             "invalid protected restart count")


@dataclasses.dataclass(frozen=True)
class LivePins:
    """Data from independently authenticated current-round Protection evidence.

    The data's signature/parent receipt must be checked OUTSIDE this module.
    This container is only a consistency binding, never an operator approval.
    """
    scope_sha256: str
    originals_sha256: dict
    containers: dict
    clover: ContainerPin
    nginx_main_pid: int
    nginx_invocation_id: str

    def __post_init__(self):
        need(type(self.scope_sha256) is str and CONTAINER_ID.fullmatch(self.scope_sha256),
             "unbound protection scope")
        need(type(self.originals_sha256) is dict and set(self.originals_sha256) == set(VHOSTS),
             "missing original Nginx hashes")
        for value in self.originals_sha256.values():
            need(type(value) is str and CONTAINER_ID.fullmatch(value),
                 "invalid original Nginx hash")
        need(type(self.containers) is dict and set(self.containers) == set(ROLES)
             and all(type(v) is ContainerPin for v in self.containers.values()),
             "incomplete protected container generations")
        need(len({v.container_id for v in self.containers.values()}) == len(ROLES),
             "duplicate protected container identity")
        need(type(self.clover) is ContainerPin
             and self.clover.container_id not in
                 {v.container_id for v in self.containers.values()},
             "missing independent Clover generation")
        need(type(self.nginx_main_pid) is int and self.nginx_main_pid > 1
             and type(self.nginx_invocation_id) is str
             and re.fullmatch(r"[0-9a-f]{32}", self.nginx_invocation_id),
             "invalid Nginx manager generation")


class BoundedReadOnlyCommands:
    """Exact read-only absolute argv and protected Docker IDs only."""

    def __init__(self, permitted_ids):
        need(type(permitted_ids) in (set, frozenset)
             and len(permitted_ids) == 5 and
             all(type(value) is str and CONTAINER_ID.fullmatch(value)
                 for value in permitted_ids),
             "unreviewed Docker ID allowlist")
        self.permitted_ids = frozenset(permitted_ids)

    def __call__(self, argv, *, maximum, timeout):
        need(type(argv) is tuple and argv and argv[0] in
             ("/usr/bin/systemctl", "/usr/bin/docker", "/usr/sbin/nginx"),
             "unreviewed command")
        need(type(timeout) is int and 0 < timeout <= 30
             and type(maximum) is int and 0 < maximum <= MAX_NGINX,
             "invalid bounded command budget")
        # The caller below provides only fixed argv shapes, but also restrict
        # the primitive itself to eliminate accidental use as a generic runner.
        need(_allowed_argv(argv, self.permitted_ids),
             "command not in read-only allowlist")
        try:
            result = subprocess.run(argv, cwd="/", env={"PATH": "/usr/sbin:/usr/bin:/sbin:/bin",
                "LC_ALL": "C"}, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                stderr=subprocess.PIPE, timeout=timeout, check=False)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise PerimeterRejected("host read-only command unavailable") from exc
        need(result.returncode == 0 and len(result.stdout) <= maximum
             and len(result.stderr) <= 16384, "host read-only command failed or overflowed")
        return result.stdout


def _allowed_argv(argv, permitted_ids=frozenset()):
    if argv == NGINX:
        return True
    if argv[:3] == ("/usr/bin/systemctl", "show", "--no-pager") and len(argv) == 5:
        if argv[3] == "--property=" + ",".join(NGINX_PROPERTIES):
            return argv[4] == "nginx.service"
        if argv[3] == "--property=" + ",".join(TIMER_PROPERTIES):
            return argv[4] in TIMERS
    if argv == ("/usr/bin/systemctl", "list-units", "--all", "--full",
                "--plain", "--no-legend", "--no-pager",
                "sanq-runtime-install-*.service"):
        return True
    if argv[:len(DOCKER)] == DOCKER:
        if argv == (*DOCKER, "ps", "--all", "--no-trunc", "--filter",
                    "label=com.docker.compose.project=sanq-app", "--format", "{{.ID}}"):
            return True
        return (len(argv) == len(DOCKER) + 6
                and argv[len(DOCKER):-1] == ("inspect", "--type", "container",
                     "--format", "{{json .}}")
                and CONTAINER_ID.fullmatch(argv[-1]) is not None
                and argv[-1] in permitted_ids)
    return False


def _checked_nginx_dirs():
    """Reject substituted ancestors before opening any active Nginx file."""
    for leaf in ("/etc", "/etc/nginx", "/etc/nginx/sites-enabled",
                 "/etc/nginx/sites-available"):
        st = Path(leaf).lstat()
        need(stat.S_ISDIR(st.st_mode) and st.st_uid == 0 and st.st_gid == 0
             and not stat.S_IMODE(st.st_mode) & 0o022,
             "untrusted Nginx ancestor")


def _read(path, expected):
    """Read only exact root-owned, single-link regular file; reject symlinks."""
    need(type(path) is str and path.startswith("/etc/nginx/sites-available/")
         and path.rsplit("/", 1)[-1] == expected, "unreviewed Nginx source")
    fd = os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW | os.O_CLOEXEC)
    try:
        first = os.fstat(fd)
        need(stat.S_ISREG(first.st_mode) and first.st_uid == 0 and first.st_gid == 0
             and first.st_nlink == 1 and not stat.S_IMODE(first.st_mode) & 0o022
             and 0 < first.st_size <= 128 * 1024, "Nginx file metadata changed")
        content = []
        left = first.st_size
        while left:
            piece = os.read(fd, left)
            need(piece, "short Nginx read")
            content.append(piece)
            left -= len(piece)
        second = os.fstat(fd)
        third = os.stat(path, follow_symlinks=False)
        identity = lambda s: (s.st_dev, s.st_ino, s.st_uid, s.st_gid, s.st_mode,
                               s.st_nlink, s.st_size, s.st_mtime_ns, s.st_ctime_ns)
        need(identity(first) == identity(second) == identity(third),
             "Nginx original changed during read")
        return hashlib.sha256(b"".join(content)).hexdigest()
    finally:
        os.close(fd)


def _links(scope):
    result = {}
    dirname = Path("/etc/nginx/sites-enabled")
    need(set(os.listdir(dirname)) == set(VHOSTS.values()),
         "unexpected enabled Nginx vhost")
    for role, leaf in VHOSTS.items():
        link = dirname / leaf
        info = link.lstat()
        need(stat.S_ISLNK(info.st_mode) and info.st_uid == 0,
             "untrusted Nginx enabled symlink")
        target = os.readlink(link)
        expected = ("/etc/nginx/sites-available/" + leaf,
                    "/etc/nginx/sites-available/" + scope.candidate_names[role])
        need(target in expected and link.resolve(strict=True) == Path(target),
             "Nginx link differs from original or current round")
        result[role] = target
    return result


def _properties(raw, keys):
    need(type(raw) is bytes and 0 < len(raw) <= MAX_SYSTEMD,
         "invalid manager response")
    try:
        rows = [line.split("=", 1) for line in raw.decode("ascii").splitlines()]
    except UnicodeError as exc:
        raise PerimeterRejected("invalid manager encoding") from exc
    need(all(len(row) == 2 for row in rows) and len(rows) == len(keys)
         and len({row[0] for row in rows}) == len(rows), "ambiguous systemd properties")
    result = dict(rows)
    need(set(result) == set(keys), "missing systemd property")
    return result


def _docker(raw, pin):
    need(type(raw) is bytes and 0 < len(raw) <= MAX_DOCKER,
         "invalid Docker inspect receipt")
    try:
        value = json.loads(raw)
        need(type(value) is dict and type(value["State"]) is dict
             and type(value["HostConfig"]) is dict,
             "invalid Docker inspect structure")
        state = value["State"]
        need(value["Id"] == pin.container_id and value["Image"] == pin.image_id
             and value["Created"] is not None and type(value["RestartCount"]) is int
             and value["RestartCount"] == pin.restart_count
             and state["StartedAt"] == pin.started_at
             and state["Restarting"] is False and state["Dead"] is False,
             "protected Docker generation or identity changed")
        need(type(state["Running"]) is bool and
             (state["Running"], state["Status"]) in
             ((True, "running"), (False, "exited")),
             "ambiguous Docker runtime state")
        return value
    except (KeyError, TypeError, ValueError) as exc:
        raise PerimeterRejected("invalid or incomplete Docker inspect") from exc


def _is_idle(raw):
    need(type(raw) is bytes and len(raw) <= MAX_SYSTEMD,
         "installation unit inventory too large")
    try:
        lines = raw.decode("utf-8").splitlines()
    except UnicodeError as exc:
        raise PerimeterRejected("invalid installation unit encoding") from exc
    need(len(lines) <= 256, "installation unit inventory exceeds bound")
    for line in lines:
        fields = line.split()
        if fields and fields[0] == "●":
            fields = fields[1:]
        need(len(fields) >= 4 and UNIT_NAME.fullmatch(fields[0]),
             "unexpected installation unit")
        need(fields[1] == "loaded"
             and fields[2] in ("failed", "inactive") and
             fields[3] in ("dead", "failed"),
             "installation unit is active or ambiguous")
    return True


def _empty_private_namespace(path):
    need(path in STATE_DIRS, "unreviewed runtime namespace")
    for parent in ("/opt", "/opt/sanq", "/opt/sanq/deploy-state"):
        info = Path(parent).lstat()
        need(stat.S_ISDIR(info.st_mode) and info.st_uid == 0 and info.st_gid == 0
             and not stat.S_IMODE(info.st_mode) & 0o022,
             "untrusted installation namespace ancestor")
    info = Path(path).lstat()
    need(stat.S_ISDIR(info.st_mode) and info.st_uid == 0 and info.st_gid == 0
         and stat.S_IMODE(info.st_mode) == 0o700
         and os.listdir(path) == [], "installation namespace is not idle")


class LiveReadOnlyProbe:
    """Concrete read-only Linux observation; intentionally no write capability."""

    def __init__(self, scope, pins, *, runner=None):
        need(type(scope) is Scope and type(pins) is LivePins
             and pins.scope_sha256 == scope.sha256
             and pins.clover.container_id == scope.clover_container_id,
             "Protection and round mismatch")
        self.scope = scope
        self.pins = pins
        self.runner = runner if runner is not None else BoundedReadOnlyCommands(
            {pins.clover.container_id, *(pin.container_id
                                           for pin in pins.containers.values())})
        need(callable(self.runner), "invalid read-only runner")

    def inspect(self):
        scope, pins = self.scope, self.pins
        _checked_nginx_dirs()
        links = _links(scope)
        for role, leaf in VHOSTS.items():
            need(_read("/etc/nginx/sites-available/" + leaf, leaf) ==
                 pins.originals_sha256[role], "original Nginx bytes changed")
        candidates = {}
        for role, leaf in scope.candidate_names.items():
            path = "/etc/nginx/sites-available/" + leaf
            try:
                os.lstat(path)
            except FileNotFoundError:
                continue
            candidates[leaf] = _read(path, leaf)
        dump = self.runner(NGINX, maximum=MAX_NGINX, timeout=30)
        need(type(dump) is bytes and 0 < len(dump) <= MAX_NGINX,
             "empty or oversized Nginx configuration dump")
        effective = hashlib.sha256(dump).hexdigest()
        manager = _properties(self.runner(("/usr/bin/systemctl", "show", "--no-pager",
            "--property=" + ",".join(NGINX_PROPERTIES), "nginx.service"),
            maximum=MAX_SYSTEMD, timeout=15), NGINX_PROPERTIES)
        need(manager["Id"] == "nginx.service" and manager["LoadState"] == "loaded"
             and manager["ActiveState"] == "active" and manager["SubState"] == "running"
             and manager["MainPID"] == str(pins.nginx_main_pid)
             and manager["InvocationID"] == pins.nginx_invocation_id
             and manager["ControlPID"] == "0" and manager["NeedDaemonReload"] == "no",
             "Nginx manager generation changed")
        timers = []
        for unit in TIMERS:
            val = _properties(self.runner(("/usr/bin/systemctl", "show", "--no-pager",
                "--property=" + ",".join(TIMER_PROPERTIES), unit),
                maximum=MAX_SYSTEMD, timeout=15), TIMER_PROPERTIES)
            need(val["Id"] == unit and val["LoadState"] == "loaded"
                 and val["UnitFileState"] == "enabled", "system timer identity changed")
            timers.append((val["ActiveState"], val["SubState"]))
        paused = all(x == ("inactive", "dead") for x in timers)
        active = all(x == ("active", "waiting") for x in timers)
        need(paused or active, "timers have inconsistent or unknown states")
        inventory = self.runner((*DOCKER, "ps", "--all", "--no-trunc",
            "--filter", "label=com.docker.compose.project=sanq-app",
            "--format", "{{.ID}}"), maximum=MAX_SYSTEMD, timeout=20)
        try:
            identities = inventory.decode("ascii").splitlines()
        except UnicodeError as exc:
            raise PerimeterRejected("invalid Docker project IDs") from exc
        need(len(identities) == 4 and set(identities) ==
             {v.container_id for v in pins.containers.values()},
             "Docker project inventory differs from protected generation")
        states = {}
        for role in ROLES:
            pin = pins.containers[role]
            result = _docker(self.runner((*DOCKER, "inspect", "--type", "container",
               "--format", "{{json .}}", pin.container_id),
               maximum=MAX_DOCKER, timeout=20), pin)
            state = result["State"]
            health = state.get("Health")
            states[role] = (state["Running"] is True and state["Status"] == "running"
                            and type(health) is dict and health.get("Status") == "healthy")
        need(pins.clover.container_id == scope.clover_container_id,
             "Clover protection identity differs")
        clover = _docker(self.runner((*DOCKER, "inspect", "--type", "container",
            "--format", "{{json .}}", pins.clover.container_id),
            maximum=MAX_DOCKER, timeout=20), pins.clover)
        clover_state = clover["State"]
        need((clover_state["Running"], clover_state["Status"]) in
             ((True, "running"), (False, "exited")), "Clover state ambiguous")
        _empty_private_namespace(STATE_DIRS[0])
        _empty_private_namespace(STATE_DIRS[1])
        _is_idle(self.runner(("/usr/bin/systemctl", "list-units", "--all", "--full",
            "--plain", "--no-legend", "--no-pager",
            "sanq-runtime-install-*.service"), maximum=MAX_SYSTEMD, timeout=20))
        # Tunnel listener/port and Origin/Public tagged logs still require
        # separately audited observations; none are granted by this scan.
        return Observation(
            links=links, candidate_hashes=candidates,
            effective_sha256=effective, clover_container_id=scope.clover_container_id,
            clover_running=clover_state["Running"], locks_held=False,
            no_formal_installation=True,
            original_writers_healthy=all(states.values()), timers_paused=paused,
            timers_active=active, origin_ok=False, public_ok=False,
            old_workers_drained=False)

    def guard(self, scope):
        need(scope == self.scope, "round mismatch")
        raise PerimeterRejected("LIVE_HOST_NOT_ADMITTED: read-only probe is not a guard")

    def __getattr__(self, name):
        if name in ("create_candidate", "private_preview", "replace_link",
                    "nginx_syntax", "nginx_reload", "verify_worker_drain",
                    "stop_clover", "start_clover", "verify_origin", "verify_public"):
            raise PerimeterRejected("LIVE_HOST_NOT_ADMITTED: mutating adapter not wired")
        raise AttributeError(name)
