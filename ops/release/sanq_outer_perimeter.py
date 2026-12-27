"""R4 perimeter isolation and independent, one-shot safe exit contract.

Not a deployment entrypoint. An independently reviewed, pinned host adapter must
supply the exact observations and bounded operations. This module never invokes
SSH, sudo, systemctl, Docker, Nginx, AWS, or the formal Runtime installer.
It cannot authorize Runtime START, prove snapshot restoration, or restore timers.
"""
import dataclasses
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import stat

HEX40 = re.compile(r"[0-9a-f]{40}\Z")
HEX64 = re.compile(r"[0-9a-f]{64}\Z")
HEX24 = re.compile(r"[0-9a-f]{24}\Z")
ROLES = ("api", "web")
ACTIONS = ("candidate-api", "candidate-web", "link-api", "link-web",
           "nginx-reload", "worker-drain", "clover-stop", "origin", "public")
INTENT_LIMIT = 8192


class PerimeterRejected(RuntimeError):
    """Fail closed; an incomplete durable event must never be replayed."""


def need(condition, message):
    if not condition:
        raise PerimeterRejected(message)


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True) + "\n").encode("ascii")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def _utc(value):
    need(type(value) is str and value.endswith("Z"), "timestamp must use UTC Z")
    try:
        parsed = dt.datetime.fromisoformat(value[:-1] + "+00:00")
    except ValueError as exc:
        raise PerimeterRejected("invalid UTC timestamp") from exc
    return parsed


def _check_hex(value, matcher, name):
    need(type(value) is str and matcher.fullmatch(value) is not None, "invalid " + name)


@dataclasses.dataclass(frozen=True)
class Scope:
    source_sha: str
    retention_id: str
    round_id: str
    protection_sha256: str
    original_effective_sha256: str
    maintenance_effective_sha256: str
    clover_container_id: str
    window_start_utc: str
    window_end_utc: str

    def __post_init__(self):
        _check_hex(self.source_sha, HEX40, "source")
        for name in ("retention_id", "protection_sha256",
                     "original_effective_sha256", "maintenance_effective_sha256",
                     "clover_container_id"):
            _check_hex(getattr(self, name), HEX64, name)
        _check_hex(self.round_id, HEX24, "round")
        start, end = _utc(self.window_start_utc), _utc(self.window_end_utc)
        need(start < end and end - start <= dt.timedelta(hours=8), "invalid window")
        need(self.original_effective_sha256 != self.maintenance_effective_sha256,
             "maintenance config must differ from original")

    @property
    def sha256(self):
        return digest(canonical(dataclasses.asdict(self)))

    @property
    def candidate_names(self):
        return {role: "sanq-fi-" + self.source_sha[:8] + "-" +
                self.round_id + "-" + role + ".conf" for role in ROLES}


@dataclasses.dataclass(frozen=True)
class Observation:
    """Pins supplied by the host adapter; no boolean is proof on its own."""

    links: dict
    candidate_hashes: dict
    effective_sha256: str
    clover_container_id: str
    clover_running: bool
    locks_held: bool
    no_formal_installation: bool
    original_writers_healthy: bool
    timers_paused: bool
    timers_active: bool
    origin_ok: bool = False
    public_ok: bool = False
    old_workers_drained: bool = False

    @property
    def sha256(self):
        return digest(canonical(dataclasses.asdict(self)))


class Journal:
    """Create-only records, anchored to private directory descriptors."""

    def __init__(self, root, *, create=False):
        self.root = Path(root)
        need(self.root.is_absolute() and self.root.name not in (".", ".."),
             "journal path must be absolute")
        parent = self.root.parent
        pst = parent.lstat()
        need(stat.S_ISDIR(pst.st_mode) and pst.st_uid == os.geteuid()
             and stat.S_IMODE(pst.st_mode) == 0o700,
             "journal parent is not private")
        if create:
            os.mkdir(self.root, 0o700)
            pfd = os.open(parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
            try:
                os.fsync(pfd)
            finally:
                os.close(pfd)
        self.fd = os.open(self.root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        rst = os.fstat(self.fd)
        need(stat.S_ISDIR(rst.st_mode) and rst.st_uid == os.geteuid()
             and stat.S_IMODE(rst.st_mode) == 0o700
             and (rst.st_dev, rst.st_ino) ==
                 (self.root.lstat().st_dev, self.root.lstat().st_ino),
             "journal directory identity changed")

    def close(self):
        os.close(self.fd)

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()

    @staticmethod
    def _leaf(name):
        need(type(name) is str and re.fullmatch(r"[a-z0-9-]{1,90}\.json", name),
             "invalid receipt leaf")
        return name

    def names(self):
        return set(os.listdir(self.fd))

    def append(self, leaf, value):
        name = self._leaf(leaf)
        raw = canonical(value)
        need(0 < len(raw) <= INTENT_LIMIT, "receipt exceeds bound")
        fd = os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL |
                     os.O_NOFOLLOW | os.O_CLOEXEC, 0o600, dir_fd=self.fd)
        try:
            info = os.fstat(fd)
            need(stat.S_ISREG(info.st_mode) and info.st_uid == os.geteuid()
                 and info.st_nlink == 1 and stat.S_IMODE(info.st_mode) == 0o600,
                 "receipt metadata differs")
            need(os.write(fd, raw) == len(raw), "short receipt write")
            os.fsync(fd)
        finally:
            os.close(fd)
        os.fsync(self.fd)
        need(self.read(name) == value, "receipt readback mismatch")

    def read(self, leaf):
        name = self._leaf(leaf)
        fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK |
                     os.O_CLOEXEC, dir_fd=self.fd)
        try:
            st = os.fstat(fd)
            need(stat.S_ISREG(st.st_mode) and st.st_uid == os.geteuid()
                 and st.st_nlink == 1 and stat.S_IMODE(st.st_mode) == 0o600
                 and 0 < st.st_size <= INTENT_LIMIT, "receipt metadata changed")
            chunks = []
            remaining = st.st_size
            while remaining:
                piece = os.read(fd, remaining)
                need(piece, "short receipt read")
                chunks.append(piece)
                remaining -= len(piece)
            raw = b"".join(chunks)
            after = os.fstat(fd)
            linked = os.stat(name, dir_fd=self.fd, follow_symlinks=False)
            identity = lambda info: (info.st_dev, info.st_ino, info.st_uid, info.st_gid,
                                     info.st_mode, info.st_nlink, info.st_size,
                                     info.st_mtime_ns, info.st_ctime_ns)
            need(identity(st) == identity(after) == identity(linked),
                 "receipt changed during read")
            try:
                value = json.loads(raw)
            except (UnicodeError, ValueError) as exc:
                raise PerimeterRejected("invalid receipt JSON") from exc
            need(canonical(value) == raw, "noncanonical receipt")
            return value
        finally:
            os.close(fd)


def _bound(scope, host, *, require_window):
    if require_window:
        now = dt.datetime.now(dt.timezone.utc)
        need(_utc(scope.window_start_utc) <= now < _utc(scope.window_end_utc),
             "maintenance window expired")
    host.guard(scope)  # Must enforce original locks, identity, timer and backup receipts.
    obs = host.observe()
    need(type(obs) is Observation
         and type(obs.links) is dict and type(obs.candidate_hashes) is dict
         and obs.locks_held is True and obs.no_formal_installation is True
         and obs.original_writers_healthy is True
         and obs.clover_container_id == scope.clover_container_id,
         "host perimeter admission drift")
    return obs


def _links(scope, originals, candidates, obs):
    need(set(obs.links) == set(ROLES) and set(originals) == set(ROLES)
         and set(candidates) == set(ROLES), "link inventory differs")
    for role in ROLES:
        need(obs.links[role] in (originals[role], candidates[role]),
             "unreviewed live Nginx link")


def _run_once(journal, step, scope, call, verify):
    name = step + "-intent.json"
    need(name not in journal.names() and step + "-ack.json" not in journal.names(),
         "consumed or unknown perimeter operation")
    journal.append(name, {"kind": "sanq-perimeter-intent", "scopeSha256": scope.sha256,
                          "step": step})
    call()
    need(verify(), "perimeter operation outcome unknown")
    journal.append(step + "-ack.json",
                   {"kind": "sanq-perimeter-ack", "scopeSha256": scope.sha256, "step": step})


def isolate(scope, root, originals, candidates, candidate_raw, host):
    """One approved live operation; never retries a partially consumed round.

    The adapter MUST pin exact host/SSH/NGINX/Clover generations and authorizations;
    it must implement atomic no-follow candidate creation and symlink replacement.
    """
    need(type(scope) is Scope and set(candidate_raw) == set(ROLES), "invalid scope")
    names = scope.candidate_names
    _check_paths(originals, candidates, names)
    for role in ROLES:
        need(type(candidate_raw[role]) is bytes and 0 < len(candidate_raw[role]) <= 128 * 1024,
             "invalid candidate contents")
    first = _bound(scope, host, require_window=True)
    _links(scope, originals, candidates, first)
    need(first.links == originals and first.effective_sha256 == scope.original_effective_sha256
         and first.clover_running and first.timers_paused and
         not any(names[role] in first.candidate_hashes for role in ROLES),
         "not the protected original perimeter")
    with Journal(root, create=True) as journal:
        journal.append("00-round.json", {"kind": "sanq-perimeter-round",
                       "scope": dataclasses.asdict(scope),
                       "originalLinks": originals, "candidateLinks": candidates,
                       "candidateSha256": {role: digest(candidate_raw[role]) for role in ROLES},
                       "readyToInstall": False, "canExecute": False})
        for role in ROLES:
            step = "candidate-" + role
            _bound(scope, host, require_window=True)

            def create(role=role):
                host.create_candidate(names[role], candidate_raw[role])

            _run_once(journal, step, scope, create,
                      lambda role=role: host.observe().candidate_hashes.get(names[role]) ==
                      digest(candidate_raw[role]))
        # The adapter must build a private, inactive Nginx preview and run
        # nginx -t on that preview. Neither live enabled link may change here.
        preview = host.private_preview(scope, candidate_raw)
        need(type(preview) is str and preview == scope.maintenance_effective_sha256,
             "private Nginx preview differs from pinned full digest")
        untouched = _bound(scope, host, require_window=True)
        need(untouched.links == originals and
             untouched.effective_sha256 == scope.original_effective_sha256,
             "live Nginx changed during private preview")
        for role in ROLES:
            step = "link-" + role
            _bound(scope, host, require_window=True)
            _run_once(journal, step, scope,
                      lambda role=role: host.replace_link(role, candidates[role]),
                      lambda role=role: host.observe().links.get(role) == candidates[role])
        observed = _bound(scope, host, require_window=True)
        _links(scope, originals, candidates, observed)
        need(observed.links == candidates, "Nginx links not isolated")
        host.nginx_syntax()
        need(host.observe().effective_sha256 == scope.maintenance_effective_sha256,
             "maintenance effective digest drift")
        _bound(scope, host, require_window=True)
        _run_once(journal, "nginx-reload", scope, host.nginx_reload,
                  lambda: host.observe().effective_sha256 == scope.maintenance_effective_sha256)
        _bound(scope, host, require_window=True)
        _run_once(journal, "worker-drain", scope, host.verify_worker_drain,
                  lambda: host.observe().old_workers_drained)
        _bound(scope, host, require_window=True)
        _run_once(journal, "clover-stop", scope,
                  lambda: host.stop_clover(scope.clover_container_id),
                  lambda: not host.observe().clover_running and
                  host.observe().clover_container_id == scope.clover_container_id)
        need(_bound(scope, host, require_window=True).timers_paused,
             "timer restarted during isolation")
        _bound(scope, host, require_window=True)
        _run_once(journal, "origin", scope, host.verify_origin,
                  lambda: host.observe().origin_ok)
        _bound(scope, host, require_window=True)
        _run_once(journal, "public", scope, host.verify_public,
                  lambda: host.observe().public_ok)
        final = _bound(scope, host, require_window=True)
        need(final.links == candidates and not final.clover_running and
             final.timers_paused and final.origin_ok and final.public_ok and
             final.old_workers_drained is True and
             final.effective_sha256 == scope.maintenance_effective_sha256,
             "isolation final state drift")
        journal.append("isolation-complete.json", {
            "kind": "sanq-perimeter-isolation-observed", "scopeSha256": scope.sha256,
            "outcome": "PERIMETER_ISOLATED", "observationSha256": final.sha256,
            "readyToInstall": False, "canExecute": False, "restoreProven": False})
        return final.sha256


def _check_paths(originals, candidates, names):
    for role in ROLES:
        need(type(originals.get(role)) is str and type(candidates.get(role)) is str,
             "invalid link target")
        need(originals[role] == "/etc/nginx/sites-available/sanq-" + role + ".conf"
             and candidates[role] == "/etc/nginx/sites-available/" + names[role],
             "unreviewed Nginx path")


def review_exit(scope, journal, host):
    """Read-only assessment: missing acknowledgements mean UNKNOWN, not retry."""
    data = journal.read("00-round.json")
    need(data.get("scope") == dataclasses.asdict(scope)
         and data.get("kind") == "sanq-perimeter-round",
         "wrong original round")
    original, candidate = data["originalLinks"], data["candidateLinks"]
    _check_paths(original, candidate, scope.candidate_names)
    known = {"00-round.json", "isolation-complete.json"}
    known |= {step + "-" + suffix + ".json" for step in ACTIONS
              for suffix in ("intent", "ack")}
    names = journal.names()
    exits = {name for name in names if re.fullmatch(r"exit-[0-9a-f]{24}", name)}
    need(len(exits) <= 1 and names - exits <= known,
         "unknown evidence in isolation root")
    for name in exits:
        info = (journal.root / name).lstat()
        need(stat.S_ISDIR(info.st_mode) and info.st_uid == os.geteuid()
             and stat.S_IMODE(info.st_mode) == 0o700,
             "untrusted existing exit directory")
    preceding_ack = True
    for step in ACTIONS:
        intent, ack = step + "-intent.json", step + "-ack.json"
        need(ack not in names or intent in names, "ack without intent")
        need(intent not in names or preceding_ack, "out-of-order perimeter intent")
        preceding_ack = preceding_ack and ack in names
        for leaf in (intent, ack):
            if leaf in names:
                value = journal.read(leaf)
                need(value == {"kind": "sanq-perimeter-" +
                      ("intent" if leaf == intent else "ack"),
                      "scopeSha256": scope.sha256, "step": step},
                     "perimeter event identity changed")
    complete = "isolation-complete.json" in names
    if complete:
        record = journal.read("isolation-complete.json")
        need(record.get("scopeSha256") == scope.sha256
             and record.get("outcome") == "PERIMETER_ISOLATED"
             and all(step + "-ack.json" in names for step in ACTIONS),
             "invalid isolation completion")
    observed = _bound(scope, host, require_window=False)
    _links(scope, original, candidate, observed)
    link_mutated = any(observed.links[role] == candidate[role] for role in ROLES)
    dangerous = any(step + "-intent.json" in names and step + "-ack.json" not in names
                    for step in ("candidate-api", "candidate-web",
                                 "nginx-reload", "clover-stop"))
    # Candidate files can be tampered with even when the live links are intact.
    for role in ROLES:
        if "candidate-" + role + "-ack.json" in names:
            need(observed.candidate_hashes.get(scope.candidate_names[role]) ==
                 data["candidateSha256"][role], "staged Nginx original changed")
    unexpected_link = any(
        (observed.links[role] == candidate[role] and
         "link-" + role + "-intent.json" not in names)
        or (observed.links[role] == original[role] and
            "link-" + role + "-ack.json" in names)
        for role in ROLES)
    if exits or dangerous or unexpected_link:
        classification = "UNKNOWN"
    elif (observed.links == original and observed.clover_running and not link_mutated
          and observed.effective_sha256 == scope.original_effective_sha256):
        if any("link-" + role + "-intent.json" in names for role in ROLES):
            classification = "UNKNOWN"
        elif any("candidate-" + role + "-intent.json" in names for role in ROLES):
            classification = "INTENT_ONLY"
        else:
            classification = "NO_MUTATION"
    elif observed.clover_running and link_mutated and "clover-stop-intent.json" not in names:
        classification = "LINK_PARTIAL"
    elif (observed.links == candidate and not observed.clover_running
          and observed.effective_sha256 == scope.maintenance_effective_sha256
          and all(step + "-ack.json" in names for step in
                  ("nginx-reload", "worker-drain", "clover-stop"))):
        classification = "ISOLATED" if complete else "ISOLATED_UNVERIFIED"
    else:
        classification = "UNKNOWN"
    return {"kind": "sanq-perimeter-exit-review", "scopeSha256": scope.sha256,
            "classification": classification, "observationSha256": observed.sha256,
            "originalLinks": original, "candidateLinks": candidate,
            "readyToInstall": False, "canExecute": False}


def safe_exit(scope, journal, review, approval, host):
    """Separate exit approval binds this observation and the consumed Mac intent.

    Approval is a claim by the caller, not authenticated identity. The live
    adapter must independently authenticate the operator and evidence before
    calling this function. It must not expose an unrestricted root CLI.
    """
    need(type(approval) is dict and set(approval) ==
         {"scopeSha256", "reviewSha256", "exitNonce", "macIntentSha256",
          "approvedForSafeExit"}, "invalid independent exit approval")
    need(approval["approvedForSafeExit"] is True
         and approval["scopeSha256"] == scope.sha256
         and approval["reviewSha256"] == digest(canonical(review)),
         "exit authority does not bind review")
    exit_nonce, mac_intent_sha256 = approval["exitNonce"], approval["macIntentSha256"]
    _check_hex(exit_nonce, HEX24, "exit nonce")
    _check_hex(mac_intent_sha256, HEX64, "Mac consumed intent digest")
    observed_review = review_exit(scope, journal, host)
    need(review == observed_review and review["classification"] in
         ("NO_MUTATION", "INTENT_ONLY", "LINK_PARTIAL",
          "ISOLATED_UNVERIFIED", "ISOLATED"),
         "exit review is stale or uncertain")
    original, candidate = review["originalLinks"], review["candidateLinks"]
    need(not any(re.fullmatch(r"exit-[0-9a-f]{24}", name)
                 for name in journal.names()), "original round exit already consumed")
    root = journal.root / ("exit-" + exit_nonce)
    with Journal(root, create=True) as receipt:
        receipt.append("00-exit.json", {
            "kind": "sanq-perimeter-independent-exit",
            "scopeSha256": scope.sha256,
            "reviewSha256": digest(canonical(review)),
            "macIntentSha256": mac_intent_sha256,
            "exitNonce": exit_nonce,
            "readyToInstall": False, "canExecute": False})
        current = _bound(scope, host, require_window=False)
        _links(scope, original, candidate, current)
        for role in ROLES:
            if current.links[role] == candidate[role]:
                _run_once(receipt, "link-" + role, scope,
                          lambda role=role: host.replace_link(role, original[role]),
                          lambda role=role: host.observe().links.get(role) == original[role])
                current = _bound(scope, host, require_window=False)
                _links(scope, original, candidate, current)
        need(current.links == original, "original Nginx links not restored")
        host.nginx_syntax()
        need(host.observe().effective_sha256 == scope.original_effective_sha256,
             "original full Nginx digest differs")
        reloaded = any(step + "-ack.json" in receipt.names()
                       for step in ("link-api", "link-web"))
        if reloaded:
            _run_once(receipt, "nginx-reload", scope, host.nginx_reload,
                      lambda: host.observe().effective_sha256 ==
                      scope.original_effective_sha256)
            _run_once(receipt, "worker-drain", scope, host.verify_worker_drain,
                      lambda: host.observe().old_workers_drained)
        snapshot = _bound(scope, host, require_window=False)
        if not snapshot.clover_running:
            _run_once(receipt, "clover-start", scope,
                      lambda: host.start_clover(scope.clover_container_id),
                      lambda: host.observe().clover_running and
                      host.observe().clover_container_id == scope.clover_container_id)
        final = _bound(scope, host, require_window=False)
        need(final.links == original and final.clover_running
             and (not reloaded or final.old_workers_drained is True)
             and final.effective_sha256 == scope.original_effective_sha256,
             "perimeter not restored")
        receipt.append("perimeter-restored.json", {
            "kind": "sanq-perimeter-restore-observed", "scopeSha256": scope.sha256,
            "outcome": "PERIMETER_RESTORED_PENDING_BUSINESS",
            "observationSha256": final.sha256, "readyForBusiness": False,
            "readyToInstall": False, "canExecute": False, "restoreProven": False})
        return root


def verify_business(scope, exit_root, host):
    """Separate read-only business verification; never starts paused timers."""
    with Journal(exit_root) as receipt:
        record = receipt.read("perimeter-restored.json")
        need(record.get("scopeSha256") == scope.sha256
             and record.get("outcome") == "PERIMETER_RESTORED_PENDING_BUSINESS"
             and "business-verified.json" not in receipt.names(),
             "no unfinished or unique exit receipt")
        original = _bound(scope, host, require_window=False)
        originals = {role: "/etc/nginx/sites-available/sanq-" + role + ".conf"
                     for role in ROLES}
        need(original.links == originals
             and original.effective_sha256 == scope.original_effective_sha256
             and original.clover_running and original.timers_active,
             "business perimeter or timers not restored")
        # A previous isolation-time 200 is not a new business verification.
        # The trusted adapter must issue new tagged Origin/Public probes.
        host.verify_origin()
        host.verify_public()
        obs = _bound(scope, host, require_window=False)
        need(obs.links == originals
             and obs.effective_sha256 == scope.original_effective_sha256
             and obs.clover_running and obs.timers_active
             and obs.original_writers_healthy and obs.origin_ok and obs.public_ok,
             "business readiness not independently proven")
        receipt.append("business-verified.json", {
            "kind": "sanq-perimeter-business-observed",
            "scopeSha256": scope.sha256, "observationSha256": obs.sha256,
            "outcome": "PERIMETER_BUSINESS_CHECKS_PASSED",
            "readyToInstall": False, "canExecute": False, "restoreProven": False})
        return obs.sha256
