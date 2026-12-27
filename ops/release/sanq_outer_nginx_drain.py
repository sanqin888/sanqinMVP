"""R4-P4-B: Nginx manager/child generations, not configuration-dump proof.

Only read-only fixed ps/systemctl commands and bounded /proc metadata. No
signals, kill, reload, command lines or environments. Caller holds original
locks and the existing write gate for preparation and polling.
"""
import os
from pathlib import Path
import re
import time

from sanq_outer_perimeter import Journal, canonical, digest, need, PerimeterRejected
from sanq_outer_live_probe import NGINX_PS, NGINX_PROPERTIES, MAX_SYSTEMD, _properties

MAX_PROCESSES = 64
DRAIN_SECONDS = 120
MANAGER = ("/usr/bin/systemctl", "show", "--no-pager",
           "--property=" + ",".join(NGINX_PROPERTIES), "nginx.service")


def _proc_stat(raw, pid):
    need(type(raw) is bytes and 0 < len(raw) <= 4096 and
         raw.startswith(str(pid).encode("ascii") + b" ("), "invalid proc stat")
    try:
        tail = raw.rsplit(b")", 1)[1].split()
        need(len(tail) >= 20 and tail[0] not in (b"Z", b"X", b"x"),
             "Nginx process not live")
        parent, ticks = int(tail[1]), int(tail[19])
    except (IndexError, ValueError) as exc:
        raise PerimeterRejected("invalid proc stat fields") from exc
    need(parent >= 0 and ticks > 0, "invalid proc generation")
    return parent, ticks


def _read_proc(pid):
    need(type(pid) is int and pid > 1, "invalid proc pid")
    with open("/proc/" + str(pid) + "/stat", "rb") as f:
        return f.read(4097)


def _boot_id():
    with open("/proc/sys/kernel/random/boot_id", "rb") as f:
        raw = f.read(80)
    need(re.fullmatch(rb"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\n", raw),
         "unknown boot generation")
    return raw.decode("ascii").strip()


def _manager(runner, pins):
    result = _properties(runner(MANAGER, maximum=MAX_SYSTEMD, timeout=20),
                         NGINX_PROPERTIES)
    need(result == {"Id": "nginx.service", "LoadState": "loaded",
         "ActiveState": "active", "SubState": "running",
         "MainPID": str(pins.nginx_main_pid), "ControlPID": "0",
         "NeedDaemonReload": "no", "InvocationID": pins.nginx_invocation_id},
         "Nginx manager generation changed")
    return result


def process_snapshot(runner, pins):
    manager = _manager(runner, pins)
    boot = _boot_id()
    raw = runner(NGINX_PS, maximum=16384, timeout=10)
    need(type(raw) is bytes and 0 < len(raw) <= 16384, "invalid Nginx ps")
    rows = raw.splitlines()
    need(2 <= len(rows) <= MAX_PROCESSES, "Nginx process inventory outside bound")
    result = []
    for line in rows:
        match = re.fullmatch(rb"\s*([1-9][0-9]*)\s+([0-9]+)\s+([0-9]+)\s+nginx\s*", line)
        need(match is not None, "unknown Nginx process row")
        pid, parent, uid = map(int, match.groups())
        observed_parent, ticks = _proc_stat(_read_proc(pid), pid)
        need(parent == observed_parent, "Nginx process parent changed")
        master = pid == pins.nginx_main_pid
        need((master and uid == 0) or
             (not master and parent == pins.nginx_main_pid),
             "unreviewed Nginx process")
        result.append({"pid": pid, "parent": parent, "uid": uid, "ticks": ticks})
    need(len({p["pid"] for p in result}) == len(result)
         and sum(p["pid"] == pins.nginx_main_pid for p in result) == 1,
         "Nginx master inventory ambiguous")
    need(_manager(runner, pins) == manager and _boot_id() == boot,
         "Nginx manager changed while observing")
    return {"bootId": boot, "manager": manager,
            "processes": sorted(result, key=lambda p: p["pid"])}


def _master(snapshot):
    pid = int(snapshot["manager"]["MainPID"])
    return next(p for p in snapshot["processes"] if p["pid"] == pid)


def _children(snapshot):
    master = _master(snapshot)["pid"]
    return [p for p in snapshot["processes"] if p["pid"] != master]


def drained(before, after):
    need(before["bootId"] == after["bootId"]
         and before["manager"] == after["manager"]
         and _master(before) == _master(after), "Nginx master generation changed")
    old = {(p["pid"], p["ticks"]) for p in _children(before)}
    new = {(p["pid"], p["ticks"]) for p in _children(after)}
    if not new or old & new:
        return False
    # A previous child disappearing from ps alone is not evidence of exit.
    # PID reuse is allowed only when the kernel start time actually differs.
    for pid, ticks in old:
        try:
            raw = _read_proc(pid)
        except FileNotFoundError:
            continue
        # A zombie or ambiguous stat is a refusal, not proof of drain.
        if _proc_stat(raw, pid)[1] == ticks:
            return False
    return True


class WorkerDrain:
    """One reload attempt, with create-only before/after evidence.

    Same-process polling is required. Missing acknowledgements are never
    reconstructed from a new process, and a cached PASS is re-observed.
    """
    def __init__(self, scope, grant, pins, runner, journal_root, guard, effective):
        action_root = Path(journal_root)
        round_root = action_root if grant.action == "isolate" else action_root.parent
        self.root = round_root.parent / ("nginx-drain-" + scope.round_id + "-" + grant.nonce)
        self.scope, self.grant, self.pins = scope, grant, pins
        self.runner, self.guard, self.effective = runner, guard, effective
        self.binding = {"scopeSha256": scope.sha256, "protectionSha256": scope.protection_sha256,
                        "approvalSha256": grant.approval_sha256, "nonce": grant.nonce,
                        "action": grant.action, "canExecute": False, "restoreProven": False}
        self.expected = (scope.maintenance_effective_sha256 if grant.action == "isolate"
                         else scope.original_effective_sha256)
        self.before = None
        self.after = None
        self.returned = False

    def _snapshot(self):
        self.guard()
        need(self.effective() == self.expected, "Nginx effective config differs during drain")
        return process_snapshot(self.runner, self.pins)

    def prepare(self):
        need(self.before is None, "Nginx reload preparation already consumed")
        before = self._snapshot()
        with Journal(self.root, create=True) as journal:
            journal.append("before.json", dict(self.binding, snapshot=before))
        self.before = before
        need(self._snapshot() == before, "Nginx generation changed before reload")

    def reload_returned(self):
        self.guard()
        need(self.before is not None and not self.returned, "unprepared Nginx reload")
        with Journal(self.root) as journal:
            need(journal.names() == {"before.json"}
                 and journal.read("before.json") == dict(self.binding, snapshot=self.before),
                 "Nginx reload preparation changed")
            journal.append("reload-returned.json", dict(self.binding,
                beforeSha256=digest(canonical(self.before))))
        self.returned = True

    def wait(self):
        need(self.returned and self.after is None, "unknown or consumed Nginx reload")
        deadline = time.monotonic() + DRAIN_SECONDS
        while time.monotonic() < deadline:
            self.guard()
            try:
                after = self._snapshot()
                ok = drained(self.before, after)
            except FileNotFoundError:
                # A child can disappear between ps and /proc. No partial
                # inventory is accepted; repeat observation, never reload.
                ok = False
            if ok:
                need(time.monotonic() < deadline, "Nginx drain deadline exceeded")
                with Journal(self.root) as journal:
                    self._check_before(journal)
                    need(journal.names() == {"before.json", "reload-returned.json"},
                         "Nginx drain already consumed")
                    journal.append("drained.json", dict(self.binding, snapshot=after,
                        beforeSha256=digest(canonical(self.before))))
                self.after = after
                result = self.current()
                need(time.monotonic() < deadline, "Nginx drain deadline exceeded")
                return result
            time.sleep(min(1, max(0, deadline - time.monotonic())))
        raise PerimeterRejected("old Nginx children did not drain")

    def _check_before(self, journal):
        need(journal.read("before.json") == dict(self.binding, snapshot=self.before)
             and journal.read("reload-returned.json") == dict(self.binding,
                 beforeSha256=digest(canonical(self.before))), "Nginx reload evidence changed")

    def current(self):
        need(self.returned and self.after is not None, "no verified Nginx drain")
        with Journal(self.root) as journal:
            self._check_before(journal)
            need(journal.names() == {"before.json", "reload-returned.json", "drained.json"}
                 and journal.read("drained.json") == dict(self.binding, snapshot=self.after,
                    beforeSha256=digest(canonical(self.before))), "Nginx drain evidence changed")
        now = self._snapshot()
        need(now == self.after and drained(self.before, now),
             "Nginx drained generation no longer current")
        self.guard()
        return True
