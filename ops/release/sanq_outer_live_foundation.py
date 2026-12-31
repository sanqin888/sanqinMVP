"""Private R4 outer foundation recheck, reusing R3 and the existing installer.

No mutation, new root authority, network access, backup invocation or restore.
The eventual source-pinned launcher must load these modules from its reviewed
source tree. Never import Python from the retained kit or installed Runtime.
"""
import contextlib
import gzip
import hashlib
import json
import os
from pathlib import Path
import pwd
import re
import stat
import subprocess
import tarfile
import time

from sanq_outer_perimeter import Scope, need, digest, PerimeterRejected
from sanq_outer_protection_binding import derive_protection, read_protection
from sanq_outer_live_probe import DOCKER, MAX_DOCKER, TIMERS, _properties

SERVICES = tuple(t.replace(".timer", ".service") for t in TIMERS)
POLICY = ("LoadState", "NeedDaemonReload", "Persistent", "UnitFileState")
SERVICE_CLOCK = ("LoadState", "ActiveState", "SubState", "Result", "MainPID",
                 "ControlPID", "ExecMainCode", "ExecMainStatus",
                 "ExecMainStartTimestamp", "ExecMainExitTimestamp", "NeedDaemonReload")
TIMER_CLOCK = ("LoadState", "ActiveState", "SubState", "LastTriggerUSec",
               "NextElapseUSecRealtime", "NextElapseUSecMonotonic")
MCP_PROPERTIES = ("LoadState", "ActiveState", "SubState", "MainPID", "InvocationID")
MCP = "sanq-mcp-tunnel.service"
LISTENERS = ("/usr/bin/ss", "-H", "-lnt")
CLOVER_LISTENER = ("/usr/bin/ss", "-H", "-lntp", "sport = :20241")
JOBS = ("/usr/bin/systemctl", "list-jobs", "--no-pager", "--no-legend", "--plain")
ALL_CONTAINERS = (*DOCKER, "ps", "--all", "--no-trunc", "--format", "{{.ID}}")
BACKUPS = Path("/srv/sanq/backups")
MAX_BACKUP = 1024**3
CONFIG_MEMBERS = {".env", "docker-compose.yml"}
NGINX_MEMBERS = {"nginx/nginx.conf", "nginx/sites-available/sanq-api.conf",
                 "nginx/sites-available/sanq-web.conf", "nginx/certs/cf-origin.pem",
                 "nginx/certs/cf-origin.key"}


def _show(unit, keys):
    return ("/usr/bin/systemctl", "show", "--all", "--no-pager",
            "--property=" + ",".join(keys), unit)


def _allowed(argv):
    return argv in (LISTENERS, CLOVER_LISTENER, JOBS, ALL_CONTAINERS, _show(MCP, MCP_PROPERTIES)) or any(
        argv == _show(unit, keys) for units, keys in
        ((TIMERS, POLICY), (TIMERS, TIMER_CLOCK), (SERVICES, SERVICE_CLOCK))
        for unit in units)


def _run(argv):
    need(type(argv) is tuple and _allowed(argv), "unreviewed foundation command")
    try:
        result = subprocess.run(argv, cwd="/", env={"PATH":"/usr/bin:/bin", "LC_ALL":"C"},
                                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, timeout=20, check=False)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise PerimeterRejected("foundation read-only command unavailable") from exc
    need(result.returncode == 0 and len(result.stdout) <= 65536
         and len(result.stderr) <= 16384, "foundation command failed or overflowed")
    return result.stdout


def _show_values(unit, keys):
    return _properties(_run(_show(unit, keys)), keys)


def _timing(protected, resumed):
    need(type(resumed) is bool, "unknown timer phase")
    policies = protected["timerPolicies"]
    clock = protected["finalTimerClock"]
    need(set(policies) == set(TIMERS) and set(clock["timers"]) == set(TIMERS)
         and set(clock["services"]) == set(SERVICES)
         and clock["allThreeServicesIdle"] is True, "missing original timer/service clock")
    for unit in TIMERS:
        want = {"LoadState":"loaded", "NeedDaemonReload":"no",
                "Persistent":"yes", "UnitFileState":"enabled"}
        need(policies[unit] == want == _show_values(unit, POLICY),
             "protected timer policy differs")
        observed = _show_values(unit, TIMER_CLOCK)
        if resumed:
            need(observed["LoadState"] == "loaded" and
                 (observed["ActiveState"], observed["SubState"]) == ("active", "waiting"),
                 "timer not restored to waiting")
        else:
            need(observed == clock["timers"][unit]
                 and (observed["ActiveState"], observed["SubState"]) == ("inactive","dead"),
                 "paused timer clock differs")
    for unit in SERVICES:
        observed = _show_values(unit, SERVICE_CLOCK)
        if resumed:
            need(all(observed[k] == v for k,v in {
                "LoadState":"loaded","NeedDaemonReload":"no","ActiveState":"inactive",
                "SubState":"dead","MainPID":"0","ControlPID":"0","Result":"success",
                "ExecMainStatus":"0","ExecMainCode":"1"}.items()),
                "restored timer service not idle/successful")
        else:
            need(observed == clock["services"][unit] and
                 observed["ActiveState"] == "inactive" and
                 observed["MainPID"] == observed["ControlPID"] == "0",
                 "paused service clock differs")
    jobs = _run(JOBS).decode("utf-8", errors="strict").splitlines()
    need(len(jobs) <= 1024 and not any(set((*TIMERS,*SERVICES)).intersection(row.split())
              for row in jobs), "timer/service job remains queued")


def _listener_projection(raw):
    tracked = {80,443,3000,4000,4001,5432,5555}
    bindings = {str(p):[] for p in tracked}
    others = set()
    need(type(raw) is bytes and len(raw) <= 65536, "invalid listener capture")
    for line in raw.decode("ascii").splitlines():
        cols = line.split()
        need(len(cols) >= 5 and cols[0] == "LISTEN", "listener output shape differs")
        address, port = cols[3].rsplit(":",1)
        need(port.isdecimal() and 0 < int(port) <= 65535, "invalid listener port")
        address = address.strip("[]")
        local = address == "::1" or address.startswith("127.")
        p = int(port)
        if p in tracked:
            need(p in (80,443) or local, "non-loopback application/database listener")
            bindings[str(p)].append("loopback" if local else "nonLoopback")
        elif not local:
            others.add(p)
    need(all(bindings.values()), "protected listener absent")
    return {"expectedPorts":{k:sorted(v) for k,v in bindings.items()},
            "otherNonLoopbackTcpPorts":sorted(others),
            "publicReachabilityOrFirewallPolicyProven":False}


def _clover_listener(identity, pid, running):
    raw = _run(CLOVER_LISTENER)
    if not running:
        need(pid == 0 and not raw.strip(), "stopped Clover listener remains")
        return True
    need(type(pid) is int and pid > 0 and re.fullmatch(r"[0-9a-f]{64}",identity),
         "invalid Clover listener process")
    if not raw.strip():
        return False
    rows = raw.decode("ascii").splitlines()
    need(len(rows) == 1 and '("cloudflared",pid='+str(pid)+',' in rows[0],
         "Clover listener process differs")
    with open("/proc/"+str(pid)+"/cgroup","rb") as stream:
        cgroup = stream.read(4097)
    need(cgroup.strip() == ("0::/system.slice/docker-"+identity+".scope").encode("ascii"),
         "Clover listener cgroup differs")
    return True


def wait_clover_listener(probe, identity, guard):
    """Bounded observation only after the one authorized Docker start."""
    deadline = time.monotonic()+30
    while time.monotonic() < deadline:
        guard()
        raw = probe.runner((*DOCKER,"inspect","--type","container","--format","{{json .}}",
                            identity),maximum=MAX_DOCKER,timeout=20)
        v = json.loads(raw)
        need(v["Id"] == identity and v["State"]["Running"] is True,
             "restarted Clover process disappeared")
        if _clover_listener(identity,v["State"]["Pid"],True):
            guard()
            need(time.monotonic() < deadline, "Clover listener deadline exceeded")
            return
        time.sleep(min(1,max(0,deadline-time.monotonic())))
    raise PerimeterRejected("Clover listener deadline exceeded")


def _ingress(protected, original, probe, clover_running):
    ingress = protected["originalIngress"]
    need(_show_values(MCP, MCP_PROPERTIES) == ingress["mcp"]
         and ingress["mcp"]["ActiveState"] == "active"
         and int(ingress["mcp"]["MainPID"]) > 0, "MCP rescue generation differs")
    listeners = ingress["listeners"]
    need(type(clover_running) is bool and 20241 in listeners["otherNonLoopbackTcpPorts"],
         "missing protected Clover listener")
    wanted = dict(listeners)
    wanted["otherNonLoopbackTcpPorts"] = [p for p in listeners["otherNonLoopbackTcpPorts"]
                                         if clover_running or p != 20241]
    raw = _run(LISTENERS)
    need(_listener_projection(raw) == wanted, "protected listener inventory differs")
    # A stopped Clover may not leave even a loopback listener on its port.
    ports = [line.split()[3].rsplit(":",1)[1] for line in raw.decode("ascii").splitlines()]
    need(("20241" in ports) is clover_running, "Clover listener disagrees with process state")
    expected = {original.pins.clover.container_id,
                *(p.container_id for p in original.pins.containers.values())}
    ids = _run(ALL_CONTAINERS).decode("ascii").splitlines()
    need(len(ids) == len(expected) and set(ids) == expected, "global Docker inventory differs")
    for role, row in protected["currentContainerGenerations"].items():
        raw = probe.runner((*DOCKER,"inspect","--type","container","--format","{{json .}}",
                            row["containerId"]), maximum=MAX_DOCKER, timeout=20)
        value = json.loads(raw)
        state = value["State"]
        need(value["Id"] == row["containerId"] and value["Image"] == row["imageId"]
             and value["RestartCount"] == row["restartCount"]
             and value["HostConfig"]["RestartPolicy"] == row["restartPolicy"]
             and state["StartedAt"] == row["startedAt"] and state["Running"] is True
             and state["Health"]["Status"] == "healthy",
             "protected project container generation or restart policy differs")
    clover = ingress["clover"]
    raw = probe.runner((*DOCKER,"inspect","--type","container","--format","{{json .}}",
                        clover["containerId"]), maximum=MAX_DOCKER, timeout=20)
    value = json.loads(raw)
    state = value["State"]
    need(value["Id"] == clover["containerId"] and value["Image"] == clover["imageId"]
         and value["Name"] == "/" + clover["name"]
         and value["HostConfig"]["RestartPolicy"] == clover["restartPolicy"]
         and value["HostConfig"]["NetworkMode"] == clover["networkMode"]
         and value["RestartCount"] == clover["restartCount"]
         and state["Running"] is clover_running
         and state["Status"] == ("running" if clover_running else "exited"),
         "protected Clover identity or policy differs")
    need(_clover_listener(clover["containerId"],state["Pid"],clover_running),
         "Clover listener missing")


def _identity(s):
    return (s.st_dev,s.st_ino,s.st_uid,s.st_gid,s.st_mode,s.st_nlink,s.st_size,
            s.st_mtime_ns,s.st_ctime_ns)


@contextlib.contextmanager
def _backup_dir():
    acct = pwd.getpwnam("ubuntu")
    fd = os.open("/", os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        for name in BACKUPS.parts[1:]:
            child = os.open(name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
            os.close(fd)
            fd = child
            st = os.fstat(fd)
            uid,gid = (acct.pw_uid,acct.pw_gid) if name == "backups" else (0,0)
            need(stat.S_ISDIR(st.st_mode) and st.st_uid == uid and st.st_gid == gid
                 and (stat.S_IMODE(st.st_mode) == 0o700 if name == "backups"
                      else not stat.S_IMODE(st.st_mode) & 0o022), "untrusted backup directory")
        before = _identity(os.fstat(fd))
        yield fd,acct
        need(before == _identity(os.fstat(fd)) == _identity(BACKUPS.lstat()),
             "backup directory changed")
    finally:
        os.close(fd)


def _backup_file(root,name,uid,gid,row,members,hashes,deadline,*,fresh):
    fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC,
                 dir_fd=root)
    try:
        before = os.fstat(fd)
        need(stat.S_ISREG(before.st_mode) and before.st_nlink == 1
             and before.st_uid == uid and before.st_gid == gid
             and stat.S_IMODE(before.st_mode) in (0o400,0o600)
             and 0 < before.st_size == row["bytes"] <= MAX_BACKUP,
             "protected backup metadata differs")
        def check():
            need(time.monotonic() < deadline, "backup observation deadline exceeded")
        h = hashlib.sha256()
        total = expanded = 0
        with os.fdopen(os.dup(fd),"rb") as stream:
            for chunk in iter(lambda:stream.read(1024*1024),b""):
                check()
                total += len(chunk)
                need(total <= MAX_BACKUP, "backup compressed byte bound")
                h.update(chunk)
            need(total == before.st_size and h.hexdigest() == row["sha256"],
                 "protected backup bytes differ")
            stream.seek(0)
            with gzip.GzipFile(fileobj=stream) as gz:
                for chunk in iter(lambda:gz.read(1024*1024),b""):
                    check()
                    expanded += len(chunk)
                    need(expanded <= 4*MAX_BACKUP, "backup expanded byte bound")
            need(expanded > 0, "empty protected gzip")
        if members:
            seen = set()
            with os.fdopen(os.dup(fd),"rb") as stream:
                stream.seek(0)
                with tarfile.open(fileobj=stream,mode="r|gz") as archive:
                    for i,item in enumerate(archive,1):
                        check()
                        need(i <= 10000, "backup archive member bound")
                        if item.name not in members:
                            continue
                        need(item.name not in seen and item.isfile() and item.size > 0,
                             "duplicate or invalid protected archive member")
                        seen.add(item.name)
                        if item.name in hashes:
                            need(item.size <= 2*1024*1024, "protected archive member bound")
                            f = archive.extractfile(item)
                            need(f is not None, "protected archive member unavailable")
                            with f:
                                raw = f.read(item.size+1)
                            need(len(raw) == item.size and digest(raw) == hashes[item.name],
                                 "current original configuration differs from backup")
                    need(seen == members, "required protected archive member absent")
        need(_identity(before) == _identity(os.fstat(fd)) ==
             _identity(os.stat(name,dir_fd=root,follow_symlinks=False)), "backup changed during read")
        age = time.time()-before.st_mtime
        need(age >= 0 and (not fresh or age <= 26*3600), "protected backup age differs")
        return _identity(before)
    finally:
        os.close(fd)


def _backups(protected,runtime,configuration,*,fresh):
    batch = protected["batch"]
    names = ("sanqin_db_"+batch+".sql.gz", "sanqin_config_"+batch+".tar.gz",
             "sanqin_nginx_"+batch+".tar.gz")
    config_hashes = {".env":digest(configuration[".env"][0]),
                     "docker-compose.yml":digest(runtime["docker-compose.yml"][0])}
    nginx_hashes = {"nginx/sites-available/"+leaf:row["sha256"]
                    for leaf,row in protected["originalIngress"]["nginx"]["originalVhosts"].items()}
    hashes = ({},config_hashes,nginx_hashes)
    rows = protected["localArchives"]
    need(set(rows) == set(names), "protected backup inventory differs")
    result = {}
    with _backup_dir() as (fd,acct):
        inventory = os.listdir(fd)
        need(len(inventory) <= 4096, "backup inventory outside bound")
        if fresh:
            candidates = [(os.stat(name,dir_fd=fd,follow_symlinks=False).st_mtime_ns,name)
                          for name in inventory if re.fullmatch(r"sanqin_db_[0-9]{8}_[0-9]{6}\.sql\.gz",name)]
            need(bool(candidates) and max(candidates)[1] == names[0],
                 "protected backup is no longer latest")
        deadline = time.monotonic()+120
        for i,name in enumerate(names):
            row = rows[name]
            need(row["currentOriginalConfigurationParity"] == {k:True for k in hashes[i]},
                 "original backup parity evidence incomplete")
            uid,gid = (0,0) if i == 2 else (acct.pw_uid,acct.pw_gid)
            result[name] = _backup_file(fd,name,uid,gid,row,
                (set(),CONFIG_MEMBERS,NGINX_MEMBERS)[i],hashes[i],deadline,fresh=fresh)
        need(set(inventory) == set(os.listdir(fd)), "backup inventory changed")
    return result


def _old_grants_absent():
    for path in (Path("/etc"),Path("/etc/sudoers.d")):
        st = path.lstat()
        need(stat.S_ISDIR(st.st_mode) and st.st_uid == st.st_gid == 0
             and not stat.S_IMODE(st.st_mode) & 0o022, "untrusted sudo policy directory")
    for name in ("zz-sanq-fi-manual-submit","zz-sanq-fi-evidence"):
        try:
            (Path("/etc/sudoers.d") / name).lstat()
        except FileNotFoundError:
            continue
        raise PerimeterRejected("old temporary sudo grant remains")


def _retained_runtime(scope,protected):
    # Same reviewed-source-tree module and read-only helpers used by R3.
    # This does not call _private_session (which would acquire the locks again)
    # or any install/task/retain operation.
    need(os.geteuid() == 0, "root-only Runtime foundation readback")
    _old_grants_absent()
    import install_minimal_executor as installer
    with contextlib.ExitStack() as stack:
        parent = installer._state_parent()
        stack.callback(os.close,parent)
        state = stack.enter_context(installer._private_directory(parent,"deploy-state"))
        folders = {name:stack.enter_context(installer._private_directory(state,name))
                   for name in ("jobs","plans","maintenance","installations")}
        installer._idle_for_materials(folders)
        fd = stack.enter_context(installer._private_directory(folders["installations"],scope.retention_id))
        kit,old,record = installer._retained_contents(fd,scope.retention_id)
        need(record["sourceSha"] == scope.source_sha
             and digest(kit) == protected["kitSha256"], "retained kit differs from Protection")
        runtime,dirs = installer._installed_runtime_snapshot(old,record["currentArchiveSourceSha"])
        need(len(runtime) == 18, "installed Runtime inventory differs")
        configuration,application = installer._configuration_snapshot()
        external = installer._external_backup_snapshot(runtime)
        need(len(external["files"]) == 3, "external backup definition differs")
        deadline = time.monotonic()+45
        systemd = installer._systemd_snapshot(runtime["ops/backup/sanq-backup.service"][0],
            lambda args:installer._systemd_command(args,deadline=deadline))
        stable = {"retention":record,
                  "runtimeHashes":{k:digest(v[0]) for k,v in runtime.items()},
                  "runtimeDirectories":dirs,"configurationHashes":{k:digest(v[0]) for k,v in configuration.items()},
                  "application":application,"external":external,
                  "backupUnits":systemd["installedBackupUnits"],
                  "overrideDirectories":systemd["overrideDirectories"]}
        installer._idle_for_materials(folders)
        return stable,runtime,configuration


class R3Foundation:
    """Same-lock current verification; local archive identity, never restore proof."""
    def __init__(self,scope,protection,locks,probe,*,action,history=None):
        need(type(scope) is Scope and action in ("isolate","exit")
             and locks.check() is True, "foundation needs both original locks")
        self.scope,self.raw,self.locks,self.probe = scope,protection,locks,probe
        self.action = action
        self.history = history
        if history is not None:
            from sanq_outer_history import R3History
            need(type(history) is R3History and history.check() is True, "historical R3 anchor differs")
        self.original = derive_protection(scope,protection)
        self.protected = json.loads(protection)
        need(probe.pins == self.original.pins, "foundation pins differ")
        self.stable,runtime,configuration = _retained_runtime(scope,self.protected)
        self.backups = _backups(self.protected,runtime,configuration,fresh=action=="isolate")
        need(read_protection(scope) == protection and locks.check() is True,
             "foundation original changed")

    def check(self,observed,*,restored=False):
        need(self.locks.check() is True and read_protection(self.scope) == self.raw,
             "foundation original or locks changed")
        if self.history is not None:
            need(self.history.check() is True, "historical R3 anchor drift")
        resumed = observed.timers_active is True
        need((resumed and self.action=="exit" and restored) or
             (not resumed and observed.timers_paused is True), "timer restoration outside exit phase")
        stable,_,_ = _retained_runtime(self.scope,self.protected)
        need(stable == self.stable, "retained/runtime/configuration or backup definition drift")
        # Before timer restoration no service may replace the protected backup.
        # Once separately authorized timer catch-up completes, a newer batch is
        # legitimate; do not make reopening depend on a never-changing backup.
        if not resumed:
            with _backup_dir() as (fd,_):
                for name,identity in self.backups.items():
                    current = os.stat(name,dir_fd=fd,follow_symlinks=False)
                    need(_identity(current) == identity, "protected backup identity drift")
                    if self.action=="isolate":
                        need(0 <= time.time()-current.st_mtime <= 26*3600,
                             "protected backup freshness expired")
        _timing(self.protected,resumed)
        _ingress(self.protected,self.original,self.probe,observed.clover_running)
        need(self.locks.check() is True and read_protection(self.scope) == self.raw,
             "foundation original or locks changed")
        return True
