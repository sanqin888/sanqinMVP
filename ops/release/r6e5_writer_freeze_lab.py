"""R6-E5-F10-B1: scoped, disposable real Docker + systemd experiment.

No production bootstrap/entry, credentials, application image, PostgreSQL data,
network fetch or installation authority. The synthetic ownership/gate adapters
are deliberately not the production Host Preflight/originals acquisition.
"""
from __future__ import annotations

import contextlib
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tarfile
import time
from unittest.mock import patch

WORKFLOW = "Runtime R6-E5 F10-B writer freeze lab"
CASES = ("graceful", "forced", "lost-response")
ROOT = Path("/run/sanq-r6-f10b-lab")
UNIT = "sanq-r6-f10b-lab.service"
GATE = "sanq-r6-f10b-gate.service"
UNIT_ROOT = Path("/run/systemd/system")
GATE_FILE = UNIT_ROOT / GATE
GATE_DROPIN = UNIT_ROOT / (GATE + ".d") / "80-sanq-maintenance.conf"
IMAGE = "sanq-r6-f10b-fixture:local"
VOLUME = "sanq-app_pgdata"
ROLES = ("api", "ubereats-worker", "web", "db")
PORTS = {"api": (4000, 5555), "ubereats-worker": (4001,), "web": (3000,), "db": (5432,)}
POLICIES = {"api": "unless-stopped", "ubereats-worker": "on-failure:3", "web": "always", "db": "unless-stopped"}
DOCKER = ("/usr/bin/docker", "--host", "unix:///var/run/docker.sock")
CTL = ("/usr/bin/systemctl", "--system")
ENV = {"PATH": "/usr/bin:/bin", "HOME": "/root", "LANG": "C.UTF-8", "LC_ALL": "C.UTF-8",
       "TZ": "UTC", "SYSTEMD_COLORS": "0", "SYSTEMD_PAGER": "cat"}
HOST_IDENTITY = {"GITHUB_ACTIONS": "true", "RUNNER_ENVIRONMENT": "github-hosted",
                 "GITHUB_REPOSITORY": "sanqin888/sanqinMVP", "GITHUB_WORKFLOW": WORKFLOW,
                 "GITHUB_EVENT_NAME": "pull_request", "GITHUB_BASE_REF": "dev"}
RUN_KEYS = (*HOST_IDENTITY, "GITHUB_REF", "GITHUB_SHA", "GITHUB_RUN_ID", "GITHUB_RUN_ATTEMPT", "GITHUB_WORKSPACE")
FORBIDDEN_ENV = ("AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY", "AWS_SESSION_TOKEN", "AWS_PROFILE",
                 "GH_TOKEN", "GITHUB_TOKEN", "DOCKER_HOST", "DOCKER_CONTEXT", "DOCKER_TLS_VERIFY", "DOCKER_CERT_PATH")
ORIGINALS = ("fixture.json", "intent.json", "writers.json", "active.json", "release.lock", "prepare.lock")
FILES = {ROOT / name for name in (*ORIGINALS, "fixture.c", "fixture", "fixture.tar", "generation.json",
                                   "run-result.json", "stop-result.json")} | {GATE_FILE, GATE_DROPIN}
LIMIT = 2 * 1024 * 1024
C_SOURCE = r'''#include <signal.h>
#include <string.h>
#include <unistd.h>
static void graceful(int sig) { (void)sig; _exit(0); }
static void ignore_term(int sig) { (void)sig; }
int main(int argc, char **argv) {
    /* Docker CMD-SHELL healthcheck; this is deliberately not a general shell. */
    if (argc == 3 && strcmp(argv[1], "-c") == 0 && strcmp(argv[2], "/fixture health") == 0)
        return kill(1, 0) == 0 ? 0 : 1;
    if (argc != 2) return 2;
    if (strcmp(argv[1], "graceful") == 0) signal(SIGTERM, graceful);
    else if (strcmp(argv[1], "forced") == 0) signal(SIGTERM, ignore_term);
    else return 2;
    for (;;) pause();
}
'''


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def emit(event, **facts):
    print(json.dumps({"event": event, **facts}, sort_keys=True, ensure_ascii=True), flush=True)


def absent(path):
    try:
        path.lstat()
    except FileNotFoundError:
        return True
    return False


def command(args, *, timeout=40, allow_failure=False, report=True):
    before = time.monotonic()
    result = subprocess.run(args, env=ENV, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, timeout=timeout, check=False)
    require(len(result.stdout) <= LIMIT and len(result.stderr) <= LIMIT, "lab output exceeds limit")
    out = result.stdout.decode("utf-8")
    if report:
        emit("LAB_COMMAND", command=args[0], action=args[1:4], rc=result.returncode,
             stdoutSha256=sha(result.stdout), stderrSha256=sha(result.stderr),
             elapsedMs=int((time.monotonic() - before) * 1000))
    require(allow_failure or result.returncode == 0, "lab command failed")
    return result.returncode, out


def run(args, **kwargs):
    return command(args, **kwargs)[1]


def show(unit, *keys, allow_missing=False):
    require(unit in (UNIT, GATE), "unreviewed manager unit")
    raw = run((*CTL, "show", unit, "--no-pager", "--all", "--property=" + ",".join(keys)), allow_failure=allow_missing)
    result = {}
    for line in raw.splitlines():
        k, sep, value = line.partition("=")
        require(sep == "=" and k in keys and k not in result, "unexpected manager property")
        result[k] = value
    require(set(result) == set(keys), "manager properties incomplete")
    return result


def guard_identity():
    require(all(os.environ.get(k) == v for k, v in HOST_IDENTITY.items()), "not the hosted PR lab")
    require(re.fullmatch(r"refs/pull/[1-9][0-9]*/merge", os.environ.get("GITHUB_REF", "")) is not None
            and re.fullmatch(r"[a-f0-9]{40}", os.environ.get("GITHUB_SHA", "")) is not None
            and all(re.fullmatch(r"[1-9][0-9]*", os.environ.get(k, "")) is not None
                    for k in ("GITHUB_RUN_ID", "GITHUB_RUN_ATTEMPT")), "lab run identity differs")
    require(not any(os.environ.get(k) for k in FORBIDDEN_ENV), "credentials or alternate Docker endpoint forbidden")
    workspace = os.environ.get("GITHUB_WORKSPACE", "")
    require(re.fullmatch(r"/home/runner/work/[A-Za-z0-9_./-]+", workspace) is not None
            and Path(workspace).resolve() == Path(workspace)
            and Path(__file__).resolve() == Path(workspace) / "ops/release/r6e5_writer_freeze_lab.py",
            "unexpected lab source location")


def guard_host():
    require((os.getuid(), os.geteuid(), os.getgid(), os.getegid()) == (0, 0, 0, 0)
            and sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode,
            "requires isolated hosted root Python")
    require(os.uname().nodename != "sanq-web" and all(absent(Path(p)) for p in (
        "/opt/sanq", "/srv/sanq", "/home/ubuntu/backup-db.sh")), "existing SanQ host is not a lab")
    release = dict(line.split("=", 1) for line in Path("/etc/os-release").read_text().splitlines() if "=" in line)
    require(release.get("ID", "").strip('"') == "ubuntu" and release.get("VERSION_ID", "").strip('"') == "22.04"
            and os.uname().machine == "x86_64" and sys.version_info[:3] == (3, 10, 12),
            "requires Jammy x86_64 system CPython")
    require(Path("/proc/1/comm").read_text().strip() == "systemd", "no real systemd PID 1")
    version = run(("/usr/bin/dpkg-query", "-W", "-f=${Version}", "systemd"))
    manager = run((*CTL, "show", "--no-pager", "--property=Version"))
    require(version == "249.11-0ubuntu3.23" and manager.strip() == "Version=" + version,
            "exact systemd package/live manager mismatch")
    directory = UNIT_ROOT.lstat()
    require(stat.S_ISDIR(directory.st_mode) and directory.st_uid == directory.st_gid == 0
            and not directory.st_mode & 0o022, "unsafe synthetic unit root")
    socket = Path("/var/run/docker.sock").lstat()
    require(stat.S_ISSOCK(socket.st_mode) and socket.st_uid == 0, "not the local Docker socket")
    emit("LAB_IDENTITY", sourceSha=os.environ["GITHUB_SHA"], runId=os.environ["GITHUB_RUN_ID"],
         attempt=os.environ["GITHUB_RUN_ATTEMPT"], systemd=version, python=sys.version.split()[0],
         kernel=os.uname().release, productionAuthorized=False)


def write_new(path, raw, mode=0o600):
    require(path in FILES, "unreviewed lab file")
    with os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, mode), "wb") as f:
        os.fchmod(f.fileno(), mode)
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())
    require(path.read_bytes() == raw, "synthetic file readback differs")


def write_json(name, value):
    write_new(ROOT / name, (json.dumps(value, sort_keys=True) + "\n").encode())


def read_json(name):
    return json.loads((ROOT / name).read_bytes())


def secure_root():
    info = ROOT.lstat()
    require(stat.S_ISDIR(info.st_mode) and info.st_uid == info.st_gid == 0 and info.st_mode & 0o777 == 0o700,
            "lab state directory is not exclusive root-owned")


def docker_json(*args):
    return json.loads(run((*DOCKER, *args)))


def inspect(identifier):
    require(re.fullmatch(r"[a-f0-9]{64}", identifier) is not None, "not an exact synthetic container ID")
    row = docker_json("inspect", "--type", "container", "--format", "{{json .}}", identifier)
    require(row.get("Id") == identifier and row.get("Config", {}).get("Labels", {}).get("com.docker.compose.project") == "sanq-app"
            and row.get("Config", {}).get("Labels", {}).get("sanq.scope") == "r6-f10b-synthetic",
            "object is not the synthetic project")
    return row


def fixture(installer, case):
    # Abort before any writes if another project or either fixed lab name exists.
    require(absent(ROOT) and absent(GATE_FILE) and absent(GATE_DROPIN.parent), "lab path already exists")
    for unit in (UNIT, GATE):
        require(show(unit, "LoadState", allow_missing=True)["LoadState"] == "not-found", "lab unit already exists")
    inventory = run((*DOCKER, "ps", "--all", "--no-trunc", "--filter", "label=com.docker.compose.project=sanq-app", "--format", "{{.ID}}"))
    require(inventory == "" and VOLUME not in run((*DOCKER, "volume", "ls", "--format", "{{.Name}}")).splitlines(),
            "existing SanQ project or volume")
    names = run((*DOCKER, "ps", "--all", "--format", "{{.Names}}")).splitlines()
    require(not any("sanq-r6-f10b-" + role in names for role in ROLES)
            and IMAGE not in run((*DOCKER, "image", "ls", "--format", "{{.Repository}}:{{.Tag}}")).splitlines(),
            "lab container/image name collision")
    require(tuple(installer.INSTALL_WRITER_ROLES) == ROLES[:-1] and installer.INSTALL_PORTS == PORTS
            and installer.DOCKER == DOCKER and installer.INSTALL_GATE_NAME == GATE_DROPIN.name,
            "source contract differs from reviewed lab")
    engine = docker_json("info", "--format", "{{json .}}")
    version = docker_json("version", "--format", "{{json .}}")
    require(engine["LiveRestoreEnabled"] is False and engine["Swarm"]["LocalNodeState"] == "inactive",
            "lab engine fence unavailable")
    emit("DOCKER_VERSION", client=version["Client"]["Version"], server=version["Server"]["Version"],
         api=version["Server"]["ApiVersion"], exactIncidentEngineMatch=None)
    ROOT.mkdir(mode=0o700)
    secure_root()
    write_new(ROOT / "fixture.c", C_SOURCE.encode())
    run(("/usr/bin/cc", "-static", "-O2", "-Wall", "-Wextra", "-o", str(ROOT / "fixture"), str(ROOT / "fixture.c")))
    # Offline scratch image containing only one static synthetic executable; no pull, build of SanQ, or registry push.
    with tarfile.open(ROOT / "fixture.tar", "x") as archive:
        archive.add(ROOT / "fixture", arcname="fixture", recursive=False)
        info = tarfile.TarInfo("bin")
        info.type, info.mode = tarfile.DIRTYPE, 0o755
        archive.addfile(info)
        archive.add(ROOT / "fixture", arcname="bin/sh", recursive=False)
    image_id = run((*DOCKER, "image", "import", str(ROOT / "fixture.tar"), IMAGE)).strip()
    require(re.fullmatch(r"sha256:[a-f0-9]{64}", image_id) is not None, "fixture image ID differs")
    require(run((*DOCKER, "volume", "create", "--label", "com.docker.compose.project=sanq-app", "--label",
                 "com.docker.compose.volume=pgdata", VOLUME)).strip() == VOLUME, "fixture volume create differs")
    identifiers = {}
    for role in ROLES:
        args = [*DOCKER, "create", "--pull=never", "--name", "sanq-r6-f10b-" + role,
                "--label", "com.docker.compose.project=sanq-app", "--label", "com.docker.compose.service=" + role,
                "--label", "sanq.scope=r6-f10b-synthetic", "--restart", POLICIES[role],
                "--health-cmd", "/fixture health", "--health-interval", "1s", "--health-timeout", "1s", "--health-retries", "3"]
        for port in PORTS[role]:
            args += ["--publish", f"127.0.0.1:{port}:{port}"]
        if role == "db":
            args += ["--mount", "type=volume,source=" + VOLUME + ",target=/data"]
        args += [IMAGE, "/fixture", "forced" if role == "api" and case == "forced" else "graceful"]
        identifier = run(tuple(args)).strip()
        row = inspect(identifier)
        require(row["Image"] == image_id and row["Config"]["Labels"]["com.docker.compose.service"] == role,
                "fixture image or role differs")
        identifiers[role] = identifier
        run((*DOCKER, "start", identifier))
    deadline = time.monotonic() + 45
    while True:
        rows = {role: inspect(identifier) for role, identifier in identifiers.items()}
        if all(row["State"].get("Health", {}).get("Status") == "healthy" for row in rows.values()):
            break
        require(time.monotonic() < deadline, "synthetic health did not become ready")
        time.sleep(1)
    containers = {role: {"containerId": row["Id"], "imageId": row["Image"], "restartPolicy": row["HostConfig"]["RestartPolicy"],
                         "restartCount": row["RestartCount"], "startedAt": row["State"]["StartedAt"],
                         "configurationSha256": installer._hash(installer._json(row["Config"])),
                         "mountSha256": installer._hash(installer._json(row["Mounts"]))} for role, row in rows.items()}
    installer._installation_writer_rows(containers)
    baseline = {"containers": containers, "dockerEngine": {k: engine[k] for k in ("ID", "DockerRootDir", "ServerVersion", "OSType", "Architecture")},
                "databaseVolumeSha256": installer._hash(installer._json(docker_json("volume", "inspect", "--format", "{{json .}}", VOLUME)))}
    identity = sha((os.environ["GITHUB_RUN_ID"] + ":" + os.environ["GITHUB_RUN_ATTEMPT"] + ":" + case).encode())
    retained = sha(("synthetic:" + identity).encode())
    source = os.environ["GITHUB_SHA"]
    stamp = "2026-01-01T00:00:00Z"  # inert synthetic record, not run/production authority
    intent = installer._installation_intent_bytes(installation_id=identity, retention_id=retained,
        target_source_sha=source, installed_runtime_source_sha="a" * 40,
        observation_sha256=installer._hash(installer._json(baseline)), created_at=stamp)
    writers = installer._installation_writers_bytes(intent, identity, "b" * 40, baseline, created_at=stamp)
    write_new(ROOT / "intent.json", intent)
    write_new(ROOT / "writers.json", writers)
    write_new(ROOT / "active.json", installer._installation_marker_bytes(intent, identity))
    for name in ("release.lock", "prepare.lock"):
        write_new(ROOT / name, b"")
    write_json("fixture.json", {"case": case, "identity": identity, "retained": retained, "source": source, "baseline": baseline})
    write_new(GATE_FILE, b"[Service]\nType=oneshot\nExecStart=/usr/bin/true\n", 0o644)
    GATE_DROPIN.parent.mkdir(mode=0o755)
    write_new(GATE_DROPIN, installer.INSTALL_DENY_DROPINS["docker.service"], 0o644)
    run((*CTL, "daemon-reload"))
    require(command((*CTL, "start", GATE), allow_failure=True)[0] != 0, "synthetic deny gate allowed start")
    verify_gate(installer)
    emit("FIXTURE", roleCount=len(containers), baselineSha256=installer._hash(installer._json(baseline)),
         syntheticImage=image_id, sourceSha=source, installerSha256=sha(Path(installer.__file__).read_bytes()))


def verify_gate(installer):
    raw = GATE_DROPIN.read_bytes()
    fields = show(GATE, "LoadState", "FragmentPath", "DropInPaths", "NeedDaemonReload", "ExecStartPre")
    require(raw == installer.INSTALL_DENY_DROPINS["docker.service"] and fields["LoadState"] == "loaded"
            and fields["FragmentPath"] == str(GATE_FILE) and fields["DropInPaths"].split() == [str(GATE_DROPIN)]
            and fields["NeedDaemonReload"] == "no" and "path=/usr/bin/false ; argv[]=/usr/bin/false ; ignore_errors=no" in fields["ExecStartPre"],
            "synthetic loaded gate drift")
    return {"files": {GATE: sha(raw)}}


def fingerprint(path):
    st = path.lstat()
    require(stat.S_ISREG(st.st_mode) and st.st_uid == 0 and st.st_gid == 0 and st.st_mode & 0o777 == 0o600,
            "unsafe synthetic original or lock")
    return (st.st_dev, st.st_ino, sha(path.read_bytes()))


class Experiment:
    def __init__(self, installer, case, phase):
        self.i, self.case, self.phase = installer, case, phase
        secure_root()
        self.fixture = read_json("fixture.json")
        require(self.fixture["case"] == case and self.fixture["source"] == os.environ["GITHUB_SHA"], "fixture source or case differs")
        self.identity, self.retained, self.source = (self.fixture[k] for k in ("identity", "retained", "source"))
        self.docker = self.fixture["baseline"]
        self.intent, self.writers = ((ROOT / name).read_bytes() for name in ("intent.json", "writers.json"))
        self.i._installation_records_match(self.intent, (ROOT / "active.json").read_bytes(), self.identity)
        self.value = self.i._installation_writers_match(self.intent, self.writers, self.identity)
        require(self.value["containers"] == self.docker["containers"], "baseline and writer binding differ")
        self.ids = {role: row["containerId"] for role, row in self.value["containers"].items()}
        require(set(self.ids) == set(ROLES), "synthetic original role mismatch")
        self.originals = {name: fingerprint(ROOT / name) for name in ORIGINALS}
        self.deadline = time.monotonic() + 240
        self.actions, self.events, self.locks = [], [], []
        self.real_client = installer._bounded_host_client
        self.real_checkpoint = installer._installation_diagnostic_checkpoint
        self.invocation = os.environ.get("INVOCATION_ID", "")
        require(re.fullmatch(r"[a-f0-9]{32}", self.invocation) is not None and self.invocation != "0" * 32,
                "missing real systemd invocation")

    def manager(self):
        row = show(UNIT, "LoadState", "InvocationID", "MainPID", "ControlPID", "ActiveState", "SubState")
        expected_pid = "MainPID" if self.phase == "run" else "ControlPID"
        require(row["LoadState"] == "loaded" and row["InvocationID"] == self.invocation
                and row[expected_pid] == str(os.getpid()), "real manager generation or PID changed")
        require(row["SubState"] == ("start" if self.phase == "run" else "stop-post"), "unexpected manager phase")
        return row

    @contextlib.contextmanager
    def held(self):
        with contextlib.ExitStack() as stack:
            for name in ("release.lock", "prepare.lock"):
                fd = os.open(ROOT / name, os.O_RDWR | os.O_NOFOLLOW)
                stack.callback(os.close, fd)
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                self.locks.append((name, fd))
            yield
        self.locks.clear()

    def check(self):
        require(time.monotonic() < self.deadline, "lab phase deadline exhausted")
        row = self.manager()
        require(len(self.locks) == 2 and self.originals == {name: fingerprint(ROOT / name) for name in ORIGINALS},
                "synthetic originals changed")
        for name, fd in self.locks:
            st = os.fstat(fd)
            require((st.st_dev, st.st_ino) == self.originals[name][:2], "lock identity changed")
            probe = os.open(ROOT / name, os.O_RDWR | os.O_NOFOLLOW)
            try:
                try:
                    fcntl.flock(probe, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except BlockingIOError:
                    pass
                else:
                    raise RuntimeError("original lock not held")
            finally:
                os.close(probe)
        emit("LAB_OWNERSHIP", phase=self.phase, invocationId=self.invocation, managerSubState=row["SubState"],
             recordsMatched=True, twoLocksHeld=True)

    def command_in_scope(self, args, writer):
        if writer is not None:
            intent, writers, identity, role, action = writer
            require((intent, writers, identity) == (self.intent, self.writers, self.identity)
                    and role in ROLES[:-1] and args == self.i._saved_writer_args(*writer)
                    and args[-1] == self.ids[role], "unreviewed writer target")
            self.check()
            require(inspect(self.ids[role])["Config"]["Labels"]["com.docker.compose.service"] == role,
                    "synthetic writer role drift")
            return
        # Only the actual read-only observations used by the two writer primitives.
        allowed = {tuple(self.i.PROJECT_PS), (*DOCKER, "info", "--format", "{{json .}}"),
                   (*DOCKER, "volume", "inspect", "--format", "{{json .}}", VOLUME)}
        allowed |= {(*DOCKER, "inspect", "--type", "container", "--format", "{{json .}}", identity)
                    for identity in self.ids.values()}
        require(tuple(args) in allowed, "unreviewed lab observation")

    def client(self, args, *, deadline, _writer=None, **kwargs):
        require(not kwargs, "unreviewed client mode")
        self.command_in_scope(args, _writer)
        real_popen, real_read = subprocess.Popen, os.read
        process, streams = None, {}
        captured = {"stdout": bytearray(), "stderr": bytearray()}
        started = time.monotonic()

        def launch(*pargs, **pkwargs):
            nonlocal process
            require(pkwargs.get("cwd") == "/opt/sanq/runtime" and process is None, "unexpected installer launch")
            # Only the directory changes. Actual argv, environment, timeout, selector,
            # decoding, exit status and process-group handling belong to the real client.
            process = real_popen(*pargs, **{**pkwargs, "cwd": str(ROOT)})
            streams.update({process.stdout.fileno(): "stdout", process.stderr.fileno(): "stderr"})
            return process

        def read(fd, size):
            raw = real_read(fd, size)
            if fd in streams and _writer is not None:
                target = captured[streams[fd]]
                target.extend(raw[:max(0, 1024 - len(target))])
            return raw

        try:
            with patch.object(self.i.subprocess, "Popen", side_effect=launch), patch.object(self.i.os, "read", side_effect=read):
                result = self.real_client(args, deadline=deadline, _writer=_writer)
        finally:
            if _writer is not None:
                role, action = _writer[-2:]
                row = {"role": role, "action": action, "id": args[-1], "rc": process.returncode if process is not None else None,
                       "stdout": bytes(captured["stdout"]).decode("utf-8", "backslashreplace"),
                       "stderr": bytes(captured["stderr"]).decode("utf-8", "backslashreplace"),
                       "elapsedMs": int((time.monotonic() - started) * 1000)}
                self.actions.append(row)
                emit("WRITER_CLI", phase=self.phase, **row)
        if (_writer is not None and self.case == "lost-response" and len(self.actions) == 1
                and self.actions[-1]["rc"] == 0):
            emit("INJECTED_LOST_RESPONSE", phase=self.phase, action=self.actions[-1]["action"], appliedCliRc=0)
            raise self.i.release.ReleaseContractError("synthetic response loss after actual CLI exit")
        return result

    def mutate(self, role, action):
        self.i._installation_writer_command(self.intent, self.writers, self.identity, role, action, deadline=self.deadline)

    def observe(self, args):
        return self.i._docker_command(args, deadline=self.deadline)

    def gate(self, _run):
        return verify_gate(self.i)

    def diagnostic_event(self, state, event, reason):
        if state is not None:
            row = [*state["current"], event, reason]
            self.events.append(row)
            emit("FIXED_DIAGNOSTIC", phase=self.phase, stage=row[0], check=row[1], kind=event, reason=reason)

    def checkpoint(self, stage, check):
        self.real_checkpoint(stage, check)
        if check in self.i._INSTALL_DIAGNOSTIC_CHECKS.get(stage, ()):
            emit("FIXED_CHECK_ENTER", phase=self.phase, stage=stage, check=check)

    def assert_actions(self, expected):
        require([(r["role"], r["action"]) for r in self.actions] == expected, "writer action order differs")
        require(all(r["rc"] == 0 and r["stdout"] in (r["id"], r["id"] + "\n") for r in self.actions),
                "real writer CLI stdout or exit status differs")

    def final_observe(self):
        health = self.i._installation_writer_observation(self.value, self.docker, self.observe,
                                                        set(ROLES[:-1]), set(ROLES[:-1]))
        require(health == {"db": "healthy"}, "original synthetic DB is not healthy")
        states = {role: inspect(identifier)["State"] for role, identifier in self.ids.items()}
        for role, row in states.items():
            emit("FINAL_STATE", phase=self.phase, role=role, status=row["Status"], exitCode=row["ExitCode"],
                 oomKilled=row["OOMKilled"], startedAt=row["StartedAt"], running=row["Running"])
        return states

    @contextlib.contextmanager
    def cleanup_originals(self, retained, source, **kwargs):
        require((retained, source) == (self.retained, self.source) and kwargs.get("fetch") is self.i.release.github_json,
                "unexpected scoped cleanup identity")
        self.check()
        yield {"intent": self.intent, "writers": self.writers, "identity": self.identity,
               "context": {"invocationId": self.invocation}, "check": self.check, "deadline": self.deadline}
        self.check()

    def execute(self):
        token = self.i._installation_diagnostic_begin("run" if self.phase == "run" else "cleanup", self.source, self.retained, True)
        try:
            with self.held(), patch.object(self.i, "_bounded_host_client", side_effect=self.client), \
                    patch.object(self.i, "_installation_diagnostic_emit", side_effect=self.diagnostic_event), \
                    patch.object(self.i, "_installation_diagnostic_checkpoint", side_effect=self.checkpoint):
                self.check()
                if self.phase == "run":
                    write_json("generation.json", {"invocation": self.invocation, "originals": self.originals})
                    self.i._installation_diagnostic_checkpoint("WRITER_FREEZE", "FREEZE_AND_VERIFY")
                    try:
                        with patch.object(self.i, "_verify_temporary_gates", side_effect=self.gate):
                            facts = self.i._freeze_saved_installation_writers(self.intent, self.writers, self.identity,
                                verify_gate(self.i)["files"], self.docker, run=self.observe, check_owned=self.check,
                                verify_context=self.check, mutate=self.mutate, systemd_run=None)
                    except self.i.release.ReleaseContractError as error:
                        self.i._installation_diagnostic_blocked(error)
                        require(self.case == "lost-response" and "FENCE_UNCONFIRMED" in str(error), "unexpected primary rejection")
                        require([e for e in self.events if e[2] == "PRIMARY_REJECTED"] ==
                                [["WRITER_FREEZE", "API_DISABLE_RESTART_DECODE", "PRIMARY_REJECTED", "CONTRACT_REJECTED"]],
                                "missing exact first rejection")
                        facts = None
                    require((facts is None) == (self.case == "lost-response"), "lost response became freeze success")
                    if facts is not None:
                        require(facts["writersFrozen"] is True and facts["canExecute"] is False and facts["recoveryReady"] is False,
                                "normal freeze authority differs")
                    states = self.final_observe()
                    expected = [(role, "disable-restart") for role in ROLES[:-1]] + [(role, "stop") for role in reversed(ROLES[:-1])]
                    if self.case == "lost-response":
                        expected = [expected[0], *expected]
                    self.assert_actions(expected)
                    api_stop = next(r for r in self.actions if r["role"] == "api" and r["action"] == "stop")
                    require(states["api"]["ExitCode"] == (137 if self.case == "forced" else 0)
                            and states["api"]["OOMKilled"] is False, "API stop fixture exit differs")
                    if self.case == "forced":
                        require(29_000 <= api_stop["elapsedMs"] <= 45_000, "API stop did not wait for forced grace")
                    write_json("run-result.json", {"invocation": self.invocation, "case": self.case, "frozen": facts is not None,
                                                   "actions": self.actions, "events": self.events, "expected": True, "canExecute": False})
                    # Intentionally fail a synthetic service after the observation, to force a real independent StopPost.
                    return 1
                saved = read_json("generation.json")
                require(saved == {"invocation": self.invocation, "originals": {k: list(v) for k, v in self.originals.items()}},
                        "StopPost original generation or locks changed")
                require(read_json("run-result.json")["invocation"] == self.invocation, "missing completed primary observation")
                outcome = self.i._failed_installation_task_status()
                require(outcome == ("exit-code", "exited", "1"), "unexpected real StopPost exit environment")
                emit("REAL_STOP_POST", invocationId=self.invocation, serviceResult=outcome[0], exitCode=outcome[1], exitStatus=outcome[2])
                with patch.object(self.i, "_installation_cleanup_originals", side_effect=self.cleanup_originals):
                    try:
                        facts = self.i._contain_failed_installation_task(self.retained, self.source)
                    except self.i.release.ReleaseContractError as error:
                        self.i._installation_diagnostic_blocked(error)
                        require(self.case == "lost-response" and "FENCE_UNCONFIRMED" in str(error), "unexpected StopPost rejection")
                        require([e for e in self.events if e[2] == "COMMAND_UNKNOWN"] ==
                                [["STOP_POST", "API_DISABLE_RESTART_DECODE", "COMMAND_UNKNOWN", "CONTRACT_REJECTED"]],
                                "missing exact StopPost unknown")
                        facts = None
                require((facts is None) == (self.case == "lost-response"), "unknown StopPost outcome became success")
                if facts is not None:
                    require(facts["originalWritersStoppedObserved"] is True and facts["requiresOperatorReview"] is True
                            and facts["installationComplete"] is False and facts["canExecute"] is False
                            and facts["restoreProven"] is False, "StopPost authority differs")
                self.assert_actions([(role, "disable-restart") for role in ROLES[:-1]]
                                    + [(role, "stop") for role in reversed(ROLES[:-1])])
                self.final_observe()
                write_json("stop-result.json", {"invocation": self.invocation, "case": self.case, "confirmed": facts is not None,
                                                "actions": self.actions, "events": self.events, "expected": True, "canExecute": False})
                # Unknown result remains a nonzero cleanup, even though all synthetic writers are now stopped.
                return 1 if facts is None else 0
        finally:
            self.i._INSTALL_DIAGNOSTIC.reset(token)


def orchestrate(installer, case):
    fixture(installer, case)
    script = str(Path(__file__).resolve())
    args = ["/usr/bin/systemd-run", "--unit=" + UNIT, "--wait", "--property=Type=oneshot",
            "--property=TimeoutStartSec=300", "--property=TimeoutStopSec=300",
            "--property=ExecStopPost=/usr/bin/python3 -I -S -B " + script + " cleanup " + case]
    args += ["--setenv=" + key + "=" + os.environ[key] for key in RUN_KEYS]
    args += ["--", "/usr/bin/python3", "-I", "-S", "-B", script, "run", case]
    try:
        rc, _ = command(tuple(args), timeout=620, allow_failure=True)
        require(rc != 0, "intentional primary task failure not observed by real manager")
        primary, cleanup = read_json("run-result.json"), read_json("stop-result.json")
        require(primary["invocation"] == cleanup["invocation"] and primary["case"] == cleanup["case"] == case
                and primary["expected"] is cleanup["expected"] is True
                and primary["frozen"] == cleanup["confirmed"] == (case != "lost-response")
                and primary["canExecute"] is cleanup["canExecute"] is False, "scoped receipts differ")
    finally:
        # Preserve journal output on primary/cleanup failure; never replay the experiment.
        rc, journal = command(("/usr/bin/journalctl", "--no-pager", "--unit", UNIT, "--output=cat"), allow_failure=True)
        print(journal, flush=True)
        require(rc == 0 and journal, "lab journal unavailable")
    emit("SCOPED_LAB_PASS", case=case, productionAuthorized=False, rootCauseProven=False,
         fullHostPreflightProven=False, installed=False, g5Proven=False, restoreProven=False)


def main():
    require(len(sys.argv) == 3 and sys.argv[1] in ("orchestrate", "run", "cleanup") and sys.argv[2] in CASES,
            "fixed lab phase and case required")
    phase, case = sys.argv[1:]
    guard_identity()
    guard_host()
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import install_minimal_executor as installer
    if phase == "orchestrate":
        orchestrate(installer, case)
        return 0
    experiment = Experiment(installer, case, phase)
    try:
        return experiment.execute()
    except Exception as error:
        # The independent StopPost must still inspect a real unexpected primary
        # failure if the same synthetic originals/generation were established.
        # Preserve only fixed failure class/check/action evidence, not exception text.
        name = "run-result.json" if phase == "run" else "stop-result.json"
        if absent(ROOT / name) and not absent(ROOT / "generation.json"):
            write_json(name, {"invocation": experiment.invocation, "case": case,
                              "expected": False, "actions": experiment.actions, "events": experiment.events,
                              "canExecute": False, "failureClass": type(error).__name__})
        emit("UNEXPECTED_LAB_FAILURE", phase=phase, failureClass=type(error).__name__)
        raise


if __name__ == "__main__":
    sys.exit(main())
