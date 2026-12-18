"""R6-E5-F3 scoped real PID 1 experiment on a disposable hosted runner.

Never a VM operator, a production bootstrap, an installer, or recovery proof.
Only synthetic /run/systemd/system units are written; the runner is discarded.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys


WORKFLOW = "Runtime R6-E5 Systemd 249 lab"
VERSION = "249.11-0ubuntu3.23"
ROOT = Path("/run/systemd/system")
RUNNING = "sanq-r6-f3-running.service"
ONESHOT = "sanq-r6-f3-oneshot.service"
TIMER = "sanq-r6-f3-oneshot.timer"
GATE_NAME = "80-sanq-maintenance.conf"
DRIFT_NAME = "90-sanq-r6-f3-drift.conf"
LAB_FILES = {ROOT / RUNNING, ROOT / ONESHOT, ROOT / TIMER,
             ROOT / (RUNNING + ".d") / GATE_NAME, ROOT / (ONESHOT + ".d") / GATE_NAME,
             ROOT / (RUNNING + ".d") / DRIFT_NAME}
ENV = {"PATH": "/usr/bin:/bin", "HOME": "/root", "LANG": "C", "LC_ALL": "C",
       "TZ": "UTC", "SYSTEMD_COLORS": "0", "SYSTEMD_PAGER": "cat"}
CTL = ("/usr/bin/systemctl", "--system")
BUS = ("/usr/bin/busctl", "--system")
DBUS = "org.freedesktop.systemd1"


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def emit(event, **facts):
    print(json.dumps({"event": event, **facts}, sort_keys=True, ensure_ascii=True), flush=True)


def command(args, *, failure_allowed=False):
    result = subprocess.run(args, env=ENV, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, timeout=20, check=False)
    require(len(result.stdout) <= 65536 and len(result.stderr) <= 65536, "lab output exceeds limit")
    out, err = result.stdout.decode("utf-8"), result.stderr.decode("utf-8")
    emit("COMMAND", argv=list(args), rc=result.returncode, stdout=out,
         stdoutSha256=sha(result.stdout), stderr=err)
    require(failure_allowed or result.returncode == 0, "lab command failed")
    return result.returncode, out


def run(args):
    return command(args)[1]


def absent(path):
    try:
        path.lstat()
    except FileNotFoundError:
        return True
    return False


def guard():
    expected = {"GITHUB_ACTIONS": "true", "RUNNER_ENVIRONMENT": "github-hosted",
                "GITHUB_REPOSITORY": "sanqin888/sanqinMVP", "GITHUB_WORKFLOW": WORKFLOW,
                "GITHUB_EVENT_NAME": "pull_request", "GITHUB_BASE_REF": "dev"}
    require(all(os.environ.get(k) == v for k, v in expected.items()), "not the hosted PR lab")
    require(re.fullmatch(r"refs/pull/[1-9][0-9]*/merge", os.environ.get("GITHUB_REF", "")) is not None
            and re.fullmatch(r"[a-f0-9]{40}", os.environ.get("GITHUB_SHA", "")) is not None
            and all(re.fullmatch(r"[1-9][0-9]*", os.environ.get(k, "")) is not None
                    for k in ("GITHUB_RUN_ID", "GITHUB_RUN_ATTEMPT")), "lab run identity differs")
    require((os.getuid(), os.geteuid(), os.getgid(), os.getegid()) == (0, 0, 0, 0)
            and sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode,
            "requires isolated hosted root Python")
    require(not any(os.environ.get(k) for k in ("AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY",
                "AWS_SESSION_TOKEN", "AWS_PROFILE", "GH_TOKEN", "GITHUB_TOKEN")), "credentials forbidden")
    require(os.uname().nodename != "sanq-web"
            and all(absent(Path(p)) for p in ("/opt/sanq", "/srv/sanq", "/home/ubuntu/backup-db.sh")),
            "existing SanQ host is not a lab")
    release = dict(line.split("=", 1) for line in Path("/etc/os-release").read_text().splitlines()
                   if "=" in line)
    require(release.get("ID", "").strip('"') == "ubuntu"
            and release.get("VERSION_ID", "").strip('"') == "22.04"
            and os.uname().machine == "x86_64"
            and sys.version_info[:3] == (3, 10, 12), "lab needs Jammy x86_64 system Python")
    require(Path("/proc/1/comm").read_text().strip() == "systemd", "no real systemd PID 1")
    version = run(("/usr/bin/dpkg-query", "-W", "-f=${Version}", "systemd"))
    # Package and live manager must match; never install/downgrade/reexec PID 1.
    manager = run((*CTL, "show", "--no-pager", "--property=Version"))
    require(version == VERSION and manager.strip() == "Version=" + VERSION,
            "exact systemd package/live manager mismatch")
    info = ROOT.lstat()
    require(stat.S_ISDIR(info.st_mode) and info.st_uid == info.st_gid == 0
            and not info.st_mode & 0o022, "unsafe lab unit root")
    for unit in (RUNNING, ONESHOT, TIMER):
        require(absent(ROOT / unit) and absent(ROOT / (unit + ".d")), "lab target exists")
        _, out = command((*CTL, "show", unit, "--no-pager", "--property=LoadState"),
                         failure_allowed=True)
        require(out.strip() == "LoadState=not-found", "lab unit is already known")
    emit("LAB_IDENTITY", sourceSha=os.environ["GITHUB_SHA"], runId=os.environ["GITHUB_RUN_ID"],
         runAttempt=os.environ["GITHUB_RUN_ATTEMPT"], systemd=VERSION,
         python=".".join(str(x) for x in sys.version_info[:3]), kernel=os.uname().release,
         productionAuthorized=False)


def write_new(path, raw):
    require(path in LAB_FILES, "unreviewed lab file location")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644)
    with os.fdopen(fd, "wb") as stream:
        os.fchmod(stream.fileno(), 0o644)
        stream.write(raw)
    require(path.read_bytes() == raw, "lab file readback differs")
    emit("LAB_FILE", path=str(path), sha256=sha(raw), content=raw.decode("ascii"))


def properties(raw, allowed):
    fields = {}
    for line in raw.splitlines():
        key, sep, value = line.partition("=")
        require(sep == "=" and key in allowed and key not in fields, "unexpected lab property")
        fields[key] = value
    return fields


def read_service(installer, unit, template):
    keys = installer._systemd_keys(template)
    show = (*CTL, "show", unit, "--no-pager", "--property=" + ",".join(keys))
    raw = run(show)
    fields = properties(raw, keys)
    missing = set(keys) - set(fields)
    if missing:
        # Actual D-Bus typed-empty proof on the synthetic lab unit, using the
        # production proof primitive. Never broaden the production unit allowlist.
        signatures = installer.SYSTEMD_HOST_EMPTY_ARRAYS
        require(missing <= set(signatures) and fields.get("LoadState") == "loaded",
                "unexpected missing lab property")
        obj = "/org/freedesktop/systemd1/unit/" + unit.replace("-", "_2d").replace(".", "_2e")
        fields = installer._systemd_complete_typed_arrays(
            fields, raw, missing, signatures, run, show,
            (*BUS, "call", DBUS, "/org/freedesktop/systemd1", DBUS + ".Manager", "GetUnit", "s", unit),
            obj, lambda key: (*BUS, "get-property", DBUS, obj, DBUS + ".Service", key))
    require(set(fields) == set(keys) and fields["LoadState"] == "loaded"
            and fields["FragmentPath"] == str(ROOT / unit)
            and fields["NeedDaemonReload"] == "no", "lab service is not loaded as expected")
    return fields


def identity(unit):
    keys = ("MainPID", "InvocationID", "ExecMainStartTimestampMonotonic",
            "ExecMainExitTimestampMonotonic", "ExecMainStatus", "ActiveState", "SubState")
    result = properties(run((*CTL, "show", unit, "--no-pager", "--all", "--property=" + ",".join(keys))), keys)
    require(set(result) == set(keys), "incomplete lab lifetime")
    return result


def fixture():
    write_new(ROOT / RUNNING, b"[Service]\nType=simple\nExecStart=/usr/bin/sleep 600\n")
    write_new(ROOT / ONESHOT, b"[Service]\nType=oneshot\nUser=nobody\nGroup=nogroup\nUMask=0077\nExecStart=/usr/bin/true\n")
    # Keep the completed oneshot referenced without a new scheduled invocation.
    write_new(ROOT / TIMER, b"[Timer]\nOnActiveSec=1d\nUnit=" + ONESHOT.encode("ascii") + b"\n")
    run((*CTL, "daemon-reload"))
    run((*CTL, "start", TIMER))
    run((*CTL, "start", RUNNING))
    run((*CTL, "start", ONESHOT))


def main():
    guard()
    # Import exact checkout sources after the host guard. No installation entry.
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import install_minimal_executor as installer

    emit("SOURCE", installerSha256=sha(Path(installer.__file__).read_bytes()))
    cases = ((RUNNING, "docker.service"), (ONESHOT, "sanq-backup.service"))
    require(installer.INSTALL_GATE_NAME == GATE_NAME, "reviewed gate name differs")
    fixture()
    fragments = {unit: (ROOT / unit).read_bytes() for unit in (RUNNING, ONESHOT, TIMER)}
    before = {unit: read_service(installer, unit, template) for unit, template in cases}
    life = {unit: identity(unit) for unit, _ in cases}
    require((life[RUNNING]["ActiveState"], life[RUNNING]["SubState"]) == ("active", "running")
            and int(life[RUNNING]["MainPID"]) > 0
            and re.fullmatch(r"[a-f0-9]{32}", life[RUNNING]["InvocationID"]) is not None
            and (life[ONESHOT]["ActiveState"], life[ONESHOT]["SubState"]) == ("inactive", "dead")
            and life[ONESHOT]["MainPID"] == "0" and life[ONESHOT]["ExecMainStatus"] == "0"
            and int(life[ONESHOT]["ExecMainStartTimestampMonotonic"]) > 0,
            "fixture did not establish real running and completed generations")
    for unit, template in cases:
        require(before[unit]["DropInPaths"] == "" and before[unit]["ExecStartPre"] == ""
                and not before[unit]["ExecStart"].endswith(installer._SYSTEMD_EXEC_HISTORY_CLEARED),
                "fixture lacks original execution history")
        directory = ROOT / (unit + ".d")
        directory.mkdir(mode=0o755)
        write_new(directory / installer.INSTALL_GATE_NAME, installer.INSTALL_DENY_DROPINS[template])

    run((*CTL, "daemon-reload"))
    after = {unit: read_service(installer, unit, template) for unit, template in cases}
    after_life = {unit: identity(unit) for unit, _ in cases}
    require(after_life == life, "fixture generation/state changed across owned reload")
    resets = {}
    require(all((ROOT / unit).read_bytes() == raw for unit, raw in fragments.items()),
            "original synthetic fragments changed")
    for unit, template in cases:
        directory = ROOT / (unit + ".d")
        require(set(p.name for p in directory.iterdir()) == {GATE_NAME}
                and (directory / GATE_NAME).read_bytes() == installer.INSTALL_DENY_DROPINS[template],
                "owned synthetic gate bytes changed")
        original, current = before[unit], after[unit]
        require(current["DropInPaths"] == str(ROOT / (unit + ".d") / installer.INSTALL_GATE_NAME)
                and installer._installation_loaded_gate_command(current["ExecStartPre"], None),
                "test gate is not the expected loaded denial")
        # Old unchanged-history projection vs the actual F1 helper. This is
        # service-property parity, not production's all-unit/disk/host parity.
        old = {**current, "DropInPaths": "", "ExecStartPre": ""}
        projected = {**old, "ExecStart": installer._systemd_exec_start_after_owned_reload(
            original["ExecStart"], current["ExecStart"])}
        resets[unit] = original["ExecStart"] != current["ExecStart"]
        emit("SERVICE_PARITY", unit=unit, rawHistoryChanged=resets[unit],
             oldProjectionMatched=old == original, f1ProjectionMatched=projected == original,
             baselineSha256=sha(installer._json(original)), projectedSha256=sha(installer._json(projected)))
        require(projected == original, "F1 service property projection differs")

    # An actual start of the synthetic inactive service must be denied.
    rc, _ = command((*CTL, "start", ONESHOT), failure_allowed=True)
    deny_keys = ("Result", "ActiveState", "ExecStart", "ExecStartPre")
    denied = properties(run((*CTL, "show", ONESHOT, "--no-pager",
                             "--property=" + ",".join(deny_keys))), deny_keys)
    require(rc != 0 and denied.get("Result") == "exit-code" and denied.get("ActiveState") == "failed"
            and denied.get("ExecStart") == after[ONESHOT]["ExecStart"]
            and "status=1" in denied.get("ExecStartPre", ""), "loaded fixture gate did not deny start")
    emit("ONESHOT_GATE_DENIED", passObserved=True)

    # Actual loaded static argv drift without restarting the running fixture.
    write_new(ROOT / (RUNNING + ".d") / DRIFT_NAME,
              b"[Service]\nExecStart=\nExecStart=/usr/bin/sleep 601\n")
    run((*CTL, "daemon-reload"))
    changed = read_service(installer, RUNNING, "docker.service")
    require("argv[]=/usr/bin/sleep 601 ;" in changed["ExecStart"]
            and identity(RUNNING) == life[RUNNING], "drift fixture was not loaded on the same generation")
    try:
        installer._systemd_exec_start_after_owned_reload(before[RUNNING]["ExecStart"], changed["ExecStart"])
    except installer.release.ReleaseContractError:
        emit("REAL_STATIC_ARGV_DRIFT_REJECTED", passObserved=True)
    else:
        raise RuntimeError("F1 accepted real changed static argv")

    # Unchanged history remains valid for F1, but is NOT proof of E5's reset hypothesis.
    require(all(resets.values()), "NOT_REPRODUCED: both separate history resets were not observed")
    emit("R6_E5_F3_SCOPED_LAB_PASS", historyResetObserved=2, serviceProjectionMatched=2,
         productionCauseProven=False, completeInstallationValidated=False,
         authorizedToMutateProduction=False, canExecute=False, restoreProven=False)


if __name__ == "__main__":
    main()
