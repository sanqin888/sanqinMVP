"""Independent, read-only timer catch-up observation after safe perimeter exit.

The operator alone may run the fixed timer start command in a second terminal,
after the signed, persisted timer authorization. There is NO systemctl writer
in this module, and a catch-up timeout is UNKNOWN rather than a retry.
"""
import time

from sanq_outer_perimeter import canonical, digest, need, PerimeterRejected
from sanq_outer_live_foundation import (
    TIMERS, SERVICES, POLICY, SERVICE_CLOCK, TIMER_CLOCK, JOBS, _run, _show_values)


def snapshot():
    jobs = _run(JOBS).decode("utf-8", errors="strict").splitlines()
    need(len(jobs) <= 1024, "timer jobs outside observation bound")
    return {"policies": {u:_show_values(u, POLICY) for u in TIMERS},
            "timers": {u:_show_values(u, TIMER_CLOCK) for u in TIMERS},
            "services": {u:_show_values(u, SERVICE_CLOCK) for u in SERVICES},
            "queued": sorted({u for row in jobs for u in (*TIMERS,*SERVICES)
                              if u in row.split()})}


def paused_original(protected, current):
    need(current["policies"] == protected["timerPolicies"]
         and current["timers"] == protected["finalTimerClock"]["timers"]
         and current["services"] == protected["finalTimerClock"]["services"]
         and not current["queued"], "timer baseline differs from original Protection")
    return digest(canonical(current))


def compare(before, after):
    """Return None while a lawful transition is incomplete; reject drift/failure."""
    need(after["policies"] == before["policies"], "timer policy changed during recovery")
    outcomes = {}
    for timer, service in zip(TIMERS, SERVICES):
        t, s = after["timers"][timer], after["services"][service]
        need(t["LoadState"] == s["LoadState"] == "loaded"
             and s["NeedDaemonReload"] == "no"
             and s["ActiveState"] != "failed" and s["Result"] == "success"
             and s["ExecMainStatus"] == "0", "timer recovery service failed or changed")
        ts = (t["ActiveState"], t["SubState"])
        need(ts in (("inactive","dead"), ("active","waiting"), ("active","running")),
             "timer recovery ambiguous")
        if ts != ("active","waiting") or s["ActiveState"] != "inactive" or after["queued"]:
            return None
        need(s["SubState"] == "dead" and s["MainPID"] == s["ControlPID"] == "0"
             and s["ExecMainCode"] == "1", "timer service not idle/successful")
        old_t, old_s = before["timers"][timer], before["services"][service]
        changed = t["LastTriggerUSec"] != old_t["LastTriggerUSec"]
        start = s["ExecMainStartTimestamp"] != old_s["ExecMainStartTimestamp"]
        end = s["ExecMainExitTimestamp"] != old_s["ExecMainExitTimestamp"]
        if changed != start or changed != end:
            # Systemd properties were read individually; an in-flight trigger
            # or independently started service must never count as completed.
            return None
        if changed:
            need(all(s[k] not in ("", "n/a", "0") for k in
                     ("ExecMainStartTimestamp", "ExecMainExitTimestamp")),
                 "timer catch-up missing successful execution clock")
        need(any(t[k] not in ("", "n/a", "0") for k in
                 ("NextElapseUSecRealtime","NextElapseUSecMonotonic")),
             "timer has no observed next elapse")
        outcomes[timer] = "CATCH_UP_EXECUTION_OBSERVED" if changed else "NO_NEW_TRIGGER_OBSERVED"
    return outcomes


def wait_catch_up(before, deadline, guard):
    """Require consecutive stable, idle successful snapshots, no queued jobs."""
    previous = None
    stable_since = None
    while time.monotonic() < deadline:
        guard()
        current = snapshot()
        outcomes = compare(before, current)
        guard()
        now = time.monotonic()
        if outcomes is not None:
            if current == previous and stable_since is not None and now-stable_since >= 5:
                need(now < deadline, "timer recovery deadline exceeded")
                return {"beforeSha256":digest(canonical(before)),
                        "afterSha256":digest(canonical(current)),
                        "observations":outcomes,"stableIdle":True,
                        "restoreProven":False,"canExecute":False}
            if current != previous:
                stable_since = now
            previous = current
        else:
            previous = stable_since = None
        time.sleep(min(1, max(0, deadline-time.monotonic())))
    raise PerimeterRejected("timer restoration/catch-up UNKNOWN; no retry")
