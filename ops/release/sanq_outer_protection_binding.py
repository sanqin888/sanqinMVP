"""R4-P4-C private binding of the R3 Protection original.

No new trust root or production permission. The signed VM witness authenticates
the exact evidence projection; the original Protection digest remains unchanged.
Never persist a Docker inspect environment or synthesize a successful backup.
"""
import dataclasses
import json
from pathlib import Path
import os
import re
import stat

from sanq_outer_perimeter import Scope, canonical, digest, need, PerimeterRejected, _utc
from sanq_outer_live_authority import _original
from sanq_outer_live_identity import ContainerPin, LivePins
from sanq_outer_clover_generation import clover_baseline_sha256

MAX_PROTECTION = 2 * 1024 * 1024
HEX64 = re.compile(r"[0-9a-f]{64}\Z")
ROLES = {"api": "api", "web": "web", "worker": "ubereats-worker", "db": "db"}
TRUE_FIELDS = ("allThreeTimersInactiveObserved", "timerPoliciesUnchanged",
               "backupServiceSucceeded", "operatingPerimeterUnchanged",
               "productionContainersHealthyUnchanged", "historicalArchiveRetainUnchanged",
               "otherServicesUnchanged", "originalLocksHeld")
FALSE_FIELDS = ("outerIsolationPerformed", "temporaryGrantsInstalled",
                "installationComplete", "restoreProven", "readyToInstall",
                "canExecute", "startAuthorized")


def _unique(pairs):
    result = {}
    for key, val in pairs:
        need(key not in result, "duplicate Protection field")
        result[key] = val
    return result


def _decode(raw, maximum):
    need(type(raw) is bytes and 0 < len(raw) <= maximum, "invalid protected original size")
    try:
        value = json.loads(raw, object_pairs_hook=_unique,
                           parse_constant=lambda _: need(False, "nonfinite protected value"))
        need(type(value) is dict and canonical(value) == raw,
             "noncanonical protected original")
    except (ValueError, UnicodeError, TypeError, RecursionError) as exc:
        raise PerimeterRejected("invalid protected original") from exc
    return value


def _hex(value):
    need(type(value) is str and HEX64.fullmatch(value), "invalid protected digest")
    return value


def _pin(row):
    return ContainerPin(row["containerId"], row["imageId"],
                        row["startedAt"], row["restartCount"])


@dataclasses.dataclass(frozen=True)
class OriginalProtection:
    pins: LivePins
    origin_certificate_sha256: str
    clover_pid: int
    clover_finished_at: str
    db_readback_deferred: bool


def derive_protection(scope, raw):
    """Extract original pins from the exact existing R3 receipt, not caller pins."""
    need(type(scope) is Scope and type(raw) is bytes and 0 < len(raw) <= MAX_PROTECTION
         and digest(raw) == scope.protection_sha256, "Protection digest differs")
    p = _decode(raw, MAX_PROTECTION)
    try:
        need(p["outcome"] == "F10_ROUND_PROTECTION_COMPLETE"
             and p["sourceSha"] == scope.source_sha and p["retentionId"] == scope.retention_id
             and p["roundId"] == scope.round_id, "Protection identity differs")
        need(_utc(p["windowStartUtc"]) <= _utc(scope.window_start_utc)
             <= _utc(p["observedUtc"]) < _utc(p["protectionStopUtc"])
             <= _utc(p["windowEndUtc"])
             and _utc(scope.window_end_utc) <= _utc(p["protectionStopUtc"]),
             "perimeter window exceeds Protection")
        need(all(p[k] is True for k in TRUE_FIELDS)
             and all(p[k] is False for k in FALSE_FIELDS)
             and type(p["backupInvocationCount"]) is int and p["backupInvocationCount"] == 1
             and type(p["timerStopInvocationCount"]) is int and p["timerStopInvocationCount"] == 1,
             "incomplete or overclaimed Protection")
        _hex(p["snapshotEvidenceSha256"])
        batch = p["batch"]
        need(type(batch) is str and re.fullmatch(r"[0-9]{8}_[0-9]{6}", batch),
             "invalid protected backup batch")
        names = {"db": "sanqin_db_" + batch + ".sql.gz",
                 "config": "sanqin_config_" + batch + ".tar.gz",
                 "nginx": "sanqin_nginx_" + batch + ".tar.gz"}
        local = p["localArchives"]
        need(type(local) is dict and set(local) == set(names.values()), "missing local archive evidence")
        for row in local.values():
            _hex(row["sha256"])
            need(type(row["bytes"]) is int and 0 < row["bytes"] <= 1024**3
                 and row["gzipIntegrityObserved"] is True and row["within26Hours"] is True
                 and type(row["currentOriginalConfigurationParity"]) is dict
                 and all(v is True for v in row["currentOriginalConfigurationParity"].values()),
                 "local archive evidence differs")
        deferred = p["dbRemoteReadbackPolicy"] == "deferred"
        need(p["dbRemoteReadbackPolicy"] in ("required", "deferred")
             and p["dbRemoteReadbackStatus"] == ("DEFERRED_BY_OPERATOR" if deferred else "MATCHED"),
             "remote DB readback policy differs")
        remote = p["fullRemoteReadback"]
        expected = set(names.values()) - ({names["db"]} if deferred else set())
        need(type(remote) is dict and set(remote) == expected
             and p["remoteReadbackCount"] == p["fullReadbackInvocationCount"] == len(expected),
             "remote archive evidence differs")
        remote_prefix = {names["config"]: "gdrive_secure:config/",
                         names["nginx"]: "gdrive_secure:nginx/",
                         names["db"]: "gdrive_backup:sanqin-backups/database-daily/"}
        for name, row in remote.items():
            need(row["readbackMatched"] is True and type(row["fullReadbackExitCode"]) is int
                 and row["fullReadbackExitCode"] == 0
                 and row["remoteObject"] == remote_prefix[name] + name
                 and row["expectedBytes"] == row["bytesObserved"] == local[name]["bytes"]
                 and row["expectedSha256"] == row["sha256OfHashedBytes"] == local[name]["sha256"],
                 "remote archive readback differs")
        ingress = p["originalIngress"]
        need(ingress["effectiveSha256"] == scope.original_effective_sha256
             and ingress["links"] == {f"sanq-{r}.conf":
                 f"/etc/nginx/sites-available/sanq-{r}.conf" for r in ("api", "web")},
             "original Nginx Protection differs")
        originals = ingress["nginx"]["originalVhosts"]
        need(set(originals) == {"sanq-api.conf", "sanq-web.conf"}, "original vhost inventory differs")
        hashes = {r: _hex(originals[f"sanq-{r}.conf"]["sha256"]) for r in ("api", "web")}
        manager = ingress["nginxProcess"]["manager"]
        need(manager["ActiveState"] == "active" and manager["SubState"] == "running"
             and manager["ControlPID"] == "0" and manager["NeedDaemonReload"] == "no",
             "original Nginx manager differs")
        generations = p["currentContainerGenerations"]
        need(set(generations) == set(ROLES.values())
             and all(v["health"] == "healthy" for v in generations.values()),
             "original project generation inventory differs")
        clover = ingress["clover"]
        need(clover["containerId"] == scope.clover_container_id
             and clover["running"] is True and clover["status"] == "running"
             and type(clover["pid"]) is int and clover["pid"] > 0
             and type(clover["finishedAt"]) is str and clover["finishedAt"].endswith("Z"),
             "original Clover generation differs")
        pins = LivePins(scope.sha256, hashes, {r: _pin(generations[k]) for r,k in ROLES.items()},
                        _pin(clover), int(manager["MainPID"]), manager["InvocationID"])
        return OriginalProtection(pins, _hex(ingress["originCertSha256"]),
                                  clover["pid"], clover["finishedAt"], deferred)
    except (KeyError, TypeError, ValueError, AttributeError) as exc:
        raise PerimeterRejected("incomplete original Protection") from exc


def protection_path(scope):
    need(type(scope) is Scope, "invalid Protection scope")
    return Path("/root") / ("sanq-f10-protection-" + scope.source_sha[:8] + "-" +
                            scope.retention_id[:8] + "-" + scope.round_id)


def read_protection(scope):
    """Only the exact existing root-private R3 original; never a user path."""
    need(os.geteuid() == 0, "root-only Protection readback")
    folder = protection_path(scope)
    for parent in (Path("/root"), folder):
        info = parent.lstat()
        need(stat.S_ISDIR(info.st_mode) and info.st_uid == info.st_gid == 0
             and stat.S_IMODE(info.st_mode) == 0o700, "untrusted Protection directory")
    dfd = os.open(folder, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC)
    try:
        need(os.fstat(dfd).st_ino == folder.lstat().st_ino
             and os.fstat(dfd).st_dev == folder.lstat().st_dev, "Protection directory changed")
        def not_stopped():
            try:
                os.stat("99-stopped.json", dir_fd=dfd, follow_symlinks=False)
            except FileNotFoundError:
                return
            raise PerimeterRejected("Protection stopped receipt exists")
        not_stopped()
        fd = os.open("09-final-protection.json",
                     os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC, dir_fd=dfd)
        try:
            before = os.fstat(fd)
            need(stat.S_ISREG(before.st_mode) and before.st_uid == before.st_gid == 0
                 and before.st_nlink == 1 and stat.S_IMODE(before.st_mode) == 0o600
                 and 0 < before.st_size <= MAX_PROTECTION, "untrusted Protection original")
            raw = bytearray()
            while len(raw) < before.st_size:
                chunk = os.read(fd, min(65536, before.st_size-len(raw)))
                need(bool(chunk), "short Protection read")
                raw.extend(chunk)
            ident = lambda s: (s.st_dev,s.st_ino,s.st_uid,s.st_gid,s.st_mode,s.st_nlink,
                               s.st_size,s.st_mtime_ns,s.st_ctime_ns)
            need(ident(before) == ident(os.fstat(fd)) ==
                 ident(os.stat("09-final-protection.json",dir_fd=dfd,follow_symlinks=False)),
                 "Protection original changed")
            not_stopped()
            need(os.fstat(dfd).st_ino == folder.lstat().st_ino
                 and os.fstat(dfd).st_dev == folder.lstat().st_dev,
                 "Protection directory changed during read")
            value = bytes(raw)
            derive_protection(scope, value)
            return value
        finally:
            os.close(fd)
    finally:
        os.close(dfd)


def evidence_original(scope, protection_raw, clover_raw):
    """VM witness producer's exact projection, using a fresh original inspect."""
    original = derive_protection(scope, protection_raw)
    baseline = clover_baseline_sha256(scope, original.pins.clover, clover_raw)
    state = json.loads(clover_raw)["State"]
    need(state["Pid"] == original.clover_pid and state["FinishedAt"] == original.clover_finished_at,
         "fresh Clover differs from protected process")
    return canonical({"kind": "sanq-r4-protection-binding", "scopeSha256": scope.sha256,
                      "protectionSha256": scope.protection_sha256,
                      "originCertificateSha256": original.origin_certificate_sha256,
                      "cloverBaselineSha256": baseline,
                      "dbRemoteReadbackDeferred": original.db_readback_deferred,
                      "canExecute": False, "restoreProven": False})


def bind_evidence(scope, protection_raw, vm, evidence_raw):
    """The caller must already have authenticated the exact VM signed original."""
    original = derive_protection(scope, protection_raw)
    witness = _original(vm.raw, "vm")
    value = _decode(evidence_raw, 8192)
    need(witness["scopeSha256"] == scope.sha256
         and witness["protectionSha256"] == scope.protection_sha256
         and witness["vmEvidenceSha256"] == digest(evidence_raw)
         and value == {"kind": "sanq-r4-protection-binding", "scopeSha256": scope.sha256,
                       "protectionSha256": scope.protection_sha256,
                       "originCertificateSha256": original.origin_certificate_sha256,
                       "cloverBaselineSha256": witness["cloverBaselineSha256"],
                       "dbRemoteReadbackDeferred": original.db_readback_deferred,
                       "canExecute": False, "restoreProven": False},
         "signed VM evidence or Protection binding differs")
    return original
