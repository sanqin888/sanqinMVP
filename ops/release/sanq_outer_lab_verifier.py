"""R4-P3-C: non-production-only Nginx/Docker transition evidence verifier.

No commands, no trusted inputs, no deployment/exit permissions. These validators
consume captures collected in an independently approved, disposable Linux lab;
a successful result is NOT a production proof, admission, or restore receipt.
"""
import datetime as dt
import json
import re

from sanq_outer_perimeter import Scope, PerimeterRejected, digest, need

_NGINX_HEADER = re.compile(rb"(?m)^# configuration file ([^\r\n:]+):\n")
_UTC_NANO = re.compile(
    r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})"
    r"T(?P<hour>\d{2}):(?P<minute>\d{2}):(?P<second>\d{2})"
    r"(?:\.(?P<fraction>\d{1,9}))?Z\Z"
)
_ROLES = ("api", "web")
_MAX_DUMP = 2 * 1024 * 1024
_MAX_DOCKER = 256 * 1024


def _nginx_blocks(raw):
    need(type(raw) is bytes and 0 < len(raw) <= _MAX_DUMP and b"\r" not in raw,
         "invalid lab Nginx capture")
    markers = list(_NGINX_HEADER.finditer(raw))
    need(markers and markers[0].start() < 2048,
         "missing canonical Nginx -T configuration headers")
    names = [item.group(1) for item in markers]
    need(len(set(names)) == len(names),
         "duplicate Nginx -T configuration file headers")
    # Include the preamble as an immutable segment: ignoring it could
    # hide a change outside the two approved Nginx site files.
    result = {b"__nginx_capture_preamble__": raw[:markers[0].start()]}
    for i, item in enumerate(markers):
        end = markers[i + 1].start() if i + 1 < len(markers) else len(raw)
        result[item.group(1)] = raw[item.end():end]
    return result


def verify_nginx_lab_transition(scope, before, after, original_files, candidate_files):
    """Verify exact two-site content changes while every other nginx -T byte stays.

    Fixed enabled-site header names must remain unchanged. Do not normalize
    away path, include order, whitespace, comments or any unrelated file.
    """
    need(type(scope) is Scope and type(original_files) is dict
         and type(candidate_files) is dict
         and set(original_files) == set(_ROLES)
         and set(candidate_files) == set(_ROLES),
         "invalid scoped Nginx lab samples")
    need(digest(before) == scope.original_effective_sha256,
         "original Nginx full capture SHA differs")
    old = _nginx_blocks(before)
    new = _nginx_blocks(after)
    need(set(old) == set(new) and list(old) == list(new),
         "Nginx include set or traversal order differs")
    altered = []
    for role in _ROLES:
        name = ("/etc/nginx/sites-enabled/sanq-" + role + ".conf").encode("ascii")
        need(name in old, "protected enabled-site header missing")
        source = original_files[role]
        candidate = candidate_files[role]
        need(type(source) is bytes and 0 < len(source) <= 128 * 1024
             and type(candidate) is bytes and 0 < len(candidate) <= 128 * 1024,
             "invalid protected Nginx site bytes")
        # Nginx -T prints an extra separator newline at a source boundary.
        need(old[name] in (source, source + b"\n"),
             "site original does not match Nginx -T capture")
        suffix = old[name][len(source):]
        need(new[name] == candidate + suffix,
             "candidate site body differs or has extra live changes")
        altered.append(name)
    need(all(old[name] == new[name] for name in old if name not in altered),
         "unrelated Nginx configuration changed")
    need(digest(after) == scope.maintenance_effective_sha256,
         "maintenance Nginx full capture SHA differs")
    need(before != after, "Nginx maintenance captured no change")
    return {"kind": "sanq-r4-p3c-nginx-lab-match",
            "scopeSha256": scope.sha256,
            "beforeSha256": digest(before), "afterSha256": digest(after),
            "changedSites": ["api", "web"],
            "canExecute": False, "readyToInstall": False}


def _nano_timestamp(value):
    need(type(value) is str and len(value) <= 40, "invalid Docker UTC generation")
    match = _UTC_NANO.fullmatch(value)
    need(match is not None, "Docker generation must be exact UTC nanosecond RFC3339")
    parts = match.groupdict()
    try:
        stamp = dt.datetime(*(int(parts[k]) for k in
            ("year", "month", "day", "hour", "minute", "second")),
            tzinfo=dt.timezone.utc)
    except ValueError as exc:
        raise PerimeterRejected("invalid Docker calendar timestamp") from exc
    return stamp, int((parts["fraction"] or "").ljust(9, "0") or "0")


def _docker_capture(raw):
    need(type(raw) is bytes and 0 < len(raw) <= _MAX_DOCKER,
         "unbounded Docker lab capture")
    try:
        value = json.loads(raw, object_pairs_hook=_unique)
    except (UnicodeError, ValueError) as exc:
        raise PerimeterRejected("invalid Docker lab JSON") from exc
    need(type(value) is dict and type(value.get("State")) is dict
         and type(value.get("HostConfig")) is dict,
         "incomplete Docker lab record")
    return value


def _unique(items):
    out = {}
    for k, value in items:
        need(k not in out, "duplicate Docker lab JSON key")
        out[k] = value
    return out


def verify_clover_lab_restart(before_pin, before, stopped, restarted):
    """Recognize an original-ID exit and new generation from three lab captures.

    This does NOT update LivePins. New verified generation requires an additional
    independently authorized, durable handoff before production exit can pass.
    """
    from sanq_outer_live_probe import ContainerPin
    need(type(before_pin) is ContainerPin,
         "missing original pinned Clover identity")
    original = _docker_capture(before)
    left, right = _docker_capture(stopped), _docker_capture(restarted)
    for value in (original, left, right):
        state = value["State"]
        need(value.get("Id") == before_pin.container_id
             and value.get("Image") == before_pin.image_id
             and type(value.get("RestartCount")) is int
             and value["RestartCount"] == before_pin.restart_count
             and type(value.get("Created")) is str
             and type(value.get("Name")) is str and bool(value["Name"])
             and type(value.get("Config")) is dict
             and state.get("Paused") is False
             and type(state.get("StartedAt")) is str
             and type(state.get("Running")) is bool
             and type(state.get("Restarting")) is bool
             and type(state.get("Dead")) is bool
             and state["Restarting"] is False
             and state["Dead"] is False,
             "Clover identity, restart count or state drift")
        need(type(state.get("Status")) is str and
             type(state.get("FinishedAt")) is str,
             "Clover state evidence incomplete")
    need(all(original[key] == left[key] == right[key]
             for key in ("Created", "HostConfig", "Name", "Config")),
         "Clover identity or launch configuration changed")
    original_start = _nano_timestamp(before_pin.started_at)
    need(original["State"]["Running"] is True
         and original["State"]["Status"] == "running"
         and _nano_timestamp(original["State"]["StartedAt"]) == original_start,
         "Clover initial protected generation differs")
    stopped_start = _nano_timestamp(left["State"]["StartedAt"])
    stopped_end = _nano_timestamp(left["State"]["FinishedAt"])
    new_start = _nano_timestamp(right["State"]["StartedAt"])
    need(stopped_start == original_start and original_start <= stopped_end,
         "Clover original generation or stop timestamp changed")
    need(left["State"]["Running"] is False
         and left["State"]["Status"] == "exited"
         and right["State"]["Running"] is True
         and right["State"]["Status"] == "running"
         and _nano_timestamp(right["State"]["FinishedAt"]) == stopped_end
         and stopped_end < new_start,
         "Clover stop/start state or generation ordering invalid")
    return {"kind": "sanq-r4-p3c-clover-lab-restart-match",
            "originalContainerId": before_pin.container_id,
            "originalStartedAt": before_pin.started_at,
            "restartedStartedAt": right["State"]["StartedAt"],
            "restartCount": before_pin.restart_count,
            "canExecute": False, "restoreProven": False}
