"""R4-P4-A: scoped Clover process generation handoff.

Only the existing authorized host path may supply fresh, fixed-ID inspect
captures. This is not a runner, signer, production admission or START proof.
Persist only bounded metadata/digests, not inspect environment/credentials.
"""
import dataclasses
import datetime as dt
import json
from pathlib import Path
import re

from sanq_outer_perimeter import Journal, Scope, canonical, digest, need, PerimeterRejected
from sanq_outer_live_authority import BoundGrant, verify_admission_receipt
from sanq_outer_live_identity import ContainerPin, LivePins, MAX_DOCKER, _docker

HEX64 = re.compile(r"[0-9a-f]{64}\Z")
STAMP = re.compile(r"(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2}):(\d{2})(?:\.(\d{1,9}))?Z\Z")
FIELDS = {"containerId", "imageId", "created", "name", "configSha256",
          "restartCount", "startedAt", "finishedAt", "running", "pid"}
BEFORE, STOPPED = "before.json", "stopped.json"
PREPARED, RESTARTED = "start-prepared.json", "restarted.json"


def _timestamp(value):
    need(type(value) is str and len(value) <= 40, "invalid Clover time")
    match = STAMP.fullmatch(value)
    need(match is not None, "invalid Clover UTC timestamp")
    try:
        return (dt.datetime(*(int(v) for v in match.groups()[:6]),
                            tzinfo=dt.timezone.utc),
                int((match.group(7) or "").ljust(9, "0")))
    except ValueError as exc:
        raise PerimeterRejected("invalid Clover calendar time") from exc


def _unique(items):
    result = {}
    for key, val in items:
        need(key not in result, "duplicate Clover inspect key")
        result[key] = val
    return result


def _projection(raw):
    need(type(raw) is bytes and 0 < len(raw) <= MAX_DOCKER,
         "invalid Clover inspect capture")
    try:
        v = json.loads(raw, object_pairs_hook=_unique)
        state = v["State"]
        need(type(v) is dict and type(state) is dict
             and type(v["Config"]) is dict and type(v["HostConfig"]) is dict,
             "missing Clover inspect configuration")
        need(state["Restarting"] is False and state["Dead"] is False
             and state["Paused"] is False and type(state["Running"]) is bool
             and state["Status"] == ("running" if state["Running"] else "exited"),
             "ambiguous Clover process state")
        value = {"containerId": v["Id"], "imageId": v["Image"],
                 "created": v["Created"], "name": v["Name"],
                 "configSha256": digest(canonical({
                     "Config": v["Config"], "HostConfig": v["HostConfig"]})),
                 "restartCount": v["RestartCount"], "startedAt": state["StartedAt"],
                 "finishedAt": state["FinishedAt"], "running": state["Running"],
                 "pid": state["Pid"]}
    except (KeyError, TypeError, ValueError, UnicodeError) as exc:
        raise PerimeterRejected("incomplete Clover inspect capture") from exc
    _validate(value)
    return value


def _validate(value):
    need(type(value) is dict and set(value) == FIELDS,
         "invalid Clover generation projection")
    ContainerPin(value["containerId"], value["imageId"],
                 value["startedAt"], value["restartCount"])
    need(type(value["name"]) is str and 0 < len(value["name"]) <= 256
         and type(value["configSha256"]) is str
         and HEX64.fullmatch(value["configSha256"])
         and type(value["running"]) is bool and type(value["pid"]) is int
         and (value["pid"] > 0 if value["running"] else value["pid"] == 0),
         "invalid Clover process or configuration identity")
    created = _timestamp(value["created"])
    started = _timestamp(value["startedAt"])
    finished = _timestamp(value["finishedAt"])
    need(created <= started and (value["running"] or started <= finished),
         "invalid Clover generation ordering")


def _pin(value):
    return ContainerPin(value["containerId"], value["imageId"],
                        value["startedAt"], value["restartCount"])


def _baseline(scope, pin, value):
    _validate(value)
    need(type(scope) is Scope and type(pin) is ContainerPin
         and pin.container_id == scope.clover_container_id
         and _pin(value) == pin and value["running"] is True,
         "initial Clover generation differs from Protection")
    return digest(canonical({"kind": "sanq-r4-clover-baseline",
                             "scopeSha256": scope.sha256,
                             "protectionSha256": scope.protection_sha256,
                             "capture": value}))


def clover_baseline_sha256(scope, pin, raw):
    """For the independently authenticated VM witness, not caller authority."""
    return _baseline(scope, pin, _projection(raw))


def _same_identity(before, later):
    need(all(before[key] == later[key] for key in
             ("containerId", "imageId", "created", "name",
              "configSha256", "restartCount")),
         "Clover container or launch configuration drift")


def _stopped(before, stopped):
    _same_identity(before, stopped)
    need(stopped["running"] is False
         and stopped["startedAt"] == before["startedAt"],
         "Clover stop did not preserve original generation")


def _restarted(before, stopped, restarted):
    _stopped(before, stopped)
    _same_identity(before, restarted)
    need(restarted["running"] is True
         and restarted["finishedAt"] == stopped["finishedAt"]
         and _timestamp(stopped["finishedAt"]) < _timestamp(restarted["startedAt"]),
         "Clover restart did not establish a new generation")


class CloverGeneration:
    """Create-only companion journal bound to the original round and exit grant.

    Callers are the existing locked mutation adapter and its read-only probe.
    A different grant, stopped process, missing receipt or changed original pin
    cannot be used to substitute a generation. Python objects alone are NOT a
    trust boundary; independent root/VM admission remains required.
    """

    def __init__(self, scope, pins, grant, locks, admission_root, journal_root):
        need(type(scope) is Scope and type(pins) is LivePins
             and type(grant) is BoundGrant
             and pins.scope_sha256 == scope.sha256
             and pins.clover.container_id == scope.clover_container_id
             and grant.scope_sha256 == scope.sha256,
             "unbound Clover generation context")
        self.scope, self.pins, self.grant = scope, pins, grant
        self.locks, self.admission_root = locks, Path(admission_root)
        self.action_root = Path(journal_root)
        self.round_root = (self.action_root if grant.action == "isolate"
                           else self.action_root.parent)
        need(self.round_root.is_absolute()
             and (grant.action == "isolate" or
                  self.action_root.name == "exit-" + grant.nonce),
             "invalid Clover round/exit journal identity")
        self.root = self.round_root.parent / ("clover-generation-" + scope.round_id)
        need(self.root != self.round_root and self.root != self.admission_root,
             "Clover generation journal collision")
        self._before_written = None
        self._prepared = None
        self._restart_written = None

    def _guard(self, action=None):
        need(action is None or self.grant.action == action,
             "Clover generation action not authorized")
        need(self.locks.check() is True, "Clover generation requires both original locks")
        verify_admission_receipt(self.scope, self.grant, self.admission_root)

    def _round(self, require_stop_ack=False, *, before_ack=False):
        with Journal(self.round_root) as journal:
            row = journal.read("00-round.json")
            expected = {"kind": "sanq-perimeter-round",
                        "scope": dataclasses.asdict(self.scope),
                        "originalLinks": {role: "/etc/nginx/sites-available/sanq-" + role + ".conf"
                                          for role in ("api", "web")},
                        "candidateLinks": {role: "/etc/nginx/sites-available/" + name
                                           for role, name in self.scope.candidate_names.items()},
                        "candidateSha256": self.grant.candidate_sha256,
                        "readyToInstall": False, "canExecute": False}
            need(row == expected, "Clover original round receipt differs")
            self._event(journal, "clover-stop", "intent")
            if "clover-stop-ack.json" in journal.names():
                need(not before_ack, "Clover stop already acknowledged")
                self._event(journal, "clover-stop", "ack")
            else:
                need(not require_stop_ack, "original Clover stop not acknowledged")
            return digest(canonical(row))

    def _event(self, journal, step, phase):
        need(journal.read(step + "-" + phase + ".json") ==
             {"kind": "sanq-perimeter-" + phase,
              "scopeSha256": self.scope.sha256, "step": step},
             "invalid Clover operation event")

    def _exit(self, *, before_ack, require_ack=False):
        need(self.grant.action == "exit", "Clover restart outside exit")
        with Journal(self.action_root) as journal:
            row = journal.read("00-exit.json")
            need(row == {"kind": "sanq-perimeter-independent-exit",
                         "scopeSha256": self.scope.sha256,
                         "reviewSha256": self.grant.review_sha256,
                         "macIntentSha256": self.grant.mac_intent_sha256,
                         "exitNonce": self.grant.nonce, "readyToInstall": False,
                         "canExecute": False}, "Clover exit authority differs")
            self._event(journal, "clover-start", "intent")
            if "clover-start-ack.json" in journal.names():
                need(not before_ack, "Clover start already acknowledged")
                self._event(journal, "clover-start", "ack")
            else:
                need(not require_ack, "reopened Clover start has no acknowledgement")
            return digest(canonical(row))

    def _binding(self, round_sha):
        return {"scopeSha256": self.scope.sha256,
                "protectionSha256": self.scope.protection_sha256,
                "roundSha256": round_sha,
                "macIntentSha256": self.grant.mac_intent_sha256,
                "vmWitnessSha256": self.grant.vm_witness_sha256,
                "cloverBaselineSha256": self.grant.clover_baseline_sha256,
                "canExecute": False, "readyToInstall": False, "restoreProven": False}

    def _exit_binding(self, *, before_ack, require_ack=False):
        return {"exitReceiptSha256": self._exit(before_ack=before_ack,
                                                 require_ack=require_ack),
                "exitNonce": self.grant.nonce,
                "approvalSha256": self.grant.approval_sha256,
                "reviewSha256": self.grant.review_sha256}

    def _record(self, leaf, binding, raw, *, exit_binding=None):
        row = dict(binding, kind="sanq-r4-clover-" + leaf[:-5],
                   capture=_projection(raw), rawSha256=digest(raw))
        if exit_binding is not None:
            row.update(exit_binding)
        return row

    def _read(self, journal, leaf, binding, *, exit_binding=None):
        row = journal.read(leaf)
        need(type(row) is dict, "invalid Clover generation receipt")
        value = row.get("capture")
        _validate(value)
        raw_sha = row.get("rawSha256")
        expected = dict(binding, kind="sanq-r4-clover-" + leaf[:-5],
                        capture=value, rawSha256=raw_sha)
        if exit_binding is not None:
            expected.update(exit_binding)
        need(type(raw_sha) is str and HEX64.fullmatch(raw_sha) and row == expected,
             "Clover generation receipt binding differs")
        return value

    def _before(self, journal, binding):
        before = self._read(journal, BEFORE, binding)
        need(_baseline(self.scope, self.pins.clover, before) ==
             self.grant.clover_baseline_sha256, "Clover signed baseline differs")
        return before

    def _stop_binding(self, journal, binding):
        return dict(binding, beforeReceiptSha256=digest(canonical(journal.read(BEFORE))))

    def _history(self, journal, binding):
        before = self._before(journal, binding)
        stopped = self._read(journal, STOPPED, self._stop_binding(journal, binding))
        _stopped(before, stopped)
        return before, stopped

    def _restart_binding(self, journal, binding):
        return dict(self._stop_binding(journal, binding),
                    stoppedReceiptSha256=digest(canonical(journal.read(STOPPED))))

    def record_before(self, raw):
        self._guard("isolate")
        binding = self._binding(self._round(before_ack=True))
        row = self._record(BEFORE, binding, raw)
        need(_baseline(self.scope, self.pins.clover, row["capture"]) ==
             self.grant.clover_baseline_sha256, "Clover signed baseline differs")
        with Journal(self.root, create=True) as journal:
            journal.append(BEFORE, row)
            self._before_written = digest(canonical(row))
        self._guard("isolate")

    def record_stopped(self, raw):
        self._guard("isolate")
        binding = self._binding(self._round(before_ack=True))
        with Journal(self.root) as journal:
            need(journal.names() == {BEFORE}, "Clover stop already consumed or unknown")
            before = self._before(journal, binding)
            stop_binding = self._stop_binding(journal, binding)
            need(self._before_written == stop_binding["beforeReceiptSha256"],
                 "missing same-process Clover stop preparation")
            self._before_written = None
            row = self._record(STOPPED, stop_binding, raw)
            _stopped(before, row["capture"])
            journal.append(STOPPED, row)
        self._guard("isolate")

    def prepare_start(self, raw):
        self._guard("exit")
        binding = self._binding(self._round(require_stop_ack=True))
        exit_binding = self._exit_binding(before_ack=True)
        need(self._prepared is None, "Clover start already prepared")
        with Journal(self.root) as journal:
            need(journal.names() == {BEFORE, STOPPED}, "Clover restart already consumed or unknown")
            _, stopped = self._history(journal, binding)
            need(_projection(raw) == stopped, "fresh stopped Clover differs")
            prepared = self._record(PREPARED, self._restart_binding(journal, binding),
                                    raw, exit_binding=exit_binding)
            journal.append(PREPARED, prepared)
            self._prepared = digest(canonical(prepared))
        self._guard("exit")

    def record_restarted(self, raw):
        self._guard("exit")
        binding = self._binding(self._round(require_stop_ack=True))
        exit_binding = self._exit_binding(before_ack=True)
        with Journal(self.root) as journal:
            need(journal.names() == {BEFORE, STOPPED, PREPARED},
                 "Clover restart already consumed or unknown")
            before, stopped = self._history(journal, binding)
            restart_binding = self._prepared_binding(journal, binding, exit_binding, stopped)
            need(self._prepared == restart_binding["preparedReceiptSha256"],
                 "missing same-process Clover start preparation")
            self._prepared = None
            row = self._record(RESTARTED, restart_binding, raw, exit_binding=exit_binding)
            _restarted(before, stopped, row["capture"])
            journal.append(RESTARTED, row)
            self._restart_written = digest(canonical(row))
        self._guard("exit")

    def _prepared_binding(self, journal, binding, exit_binding, stopped):
        start_binding = self._restart_binding(journal, binding)
        prepared = self._read(journal, PREPARED, start_binding, exit_binding=exit_binding)
        need(prepared == stopped, "Clover prepared start differs from stopped capture")
        return dict(start_binding, preparedReceiptSha256=digest(canonical(journal.read(PREPARED))))

    def current(self, raw):
        """Read current exact capture; never alter the original LivePins."""
        self._guard()
        try:
            self.root.lstat()
        except FileNotFoundError:
            try:
                self.round_root.lstat()
            except FileNotFoundError:
                need(self.grant.action == "isolate", "missing original Clover round")
            else:
                with Journal(self.round_root) as original_round:
                    need("clover-stop-ack.json" not in original_round.names(),
                         "acknowledged Clover stop has no generation journal")
            original = _docker(raw, self.pins.clover)
            need(_baseline(self.scope, self.pins.clover, _projection(raw)) ==
                 self.grant.clover_baseline_sha256,
                 "current Clover differs from signed baseline")
            self._guard()
            return original
        binding = self._binding(self._round(require_stop_ack=self.grant.action == "exit"))
        with Journal(self.root) as journal:
            names = journal.names()
            need(names in ({BEFORE}, {BEFORE, STOPPED},
                           {BEFORE, STOPPED, PREPARED, RESTARTED}),
                 "unknown Clover generation journal")
            if names == {BEFORE}:
                need(self.grant.action == "isolate", "Clover stop has no durable capture")
                expected = self._before(journal, binding)
            else:
                before, stopped = self._history(journal, binding)
                expected = stopped
                if RESTARTED in names:
                    restart_sha = digest(canonical(journal.read(RESTARTED)))
                    exit_binding = self._exit_binding(
                        before_ack=False, require_ack=self._restart_written != restart_sha)
                    expected = self._read(journal, RESTARTED,
                                          self._prepared_binding(journal, binding,
                                                                 exit_binding, stopped),
                                          exit_binding=exit_binding)
                    _restarted(before, stopped, expected)
            need(_projection(raw) == expected, "current Clover generation differs from receipt")
            value = _docker(raw, _pin(expected))
        self._guard()
        return value
