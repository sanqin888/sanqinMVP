"""R4-P4-C private composition of the existing independent outer components.

Not a CLI or an installation entrypoint. The reviewed source launcher, actual
pinned signer configuration and live preflight must be admitted separately.
The existing LIVE_MUTATION_ENABLED hard gate remains the production boundary.
"""
import contextlib
import dataclasses
import datetime as dt
from pathlib import Path
import stat

import sanq_outer_live_mutations as writer
from sanq_outer_perimeter import (Journal, Scope, need, canonical, digest, _utc,
                                  isolate, review_exit, safe_exit, verify_business)
from sanq_outer_live_authority import (
    SignedOriginal, _original, _deadline, _admission_record, bind_signed_round,
    persist_admission, independent_exit_approval, recheck_grant)
from sanq_outer_live_signatures import PinnedOpenSSHVerifier, PinnedMacOpenSSHVerifier
from sanq_outer_live_probe import LiveReadOnlyProbe, DOCKER, MAX_DOCKER
from sanq_outer_protection_binding import (
    read_protection, derive_protection, evidence_original, bind_evidence)
from sanq_outer_public_exchange import PipeFrames, VMExchange, MacPeer
from sanq_outer_tagged_http import log_anchor
from sanq_outer_live_foundation import R3Foundation
from sanq_outer_history import R3History


def _paths(scope, nonce):
    # Independent from installer retained/maintenance namespaces.
    round_root = Path("/root") / ("sanq-r4-perimeter-" + scope.round_id)
    admission = Path("/root") / ("sanq-r4-admission-" + scope.round_id + "-" + nonce)
    return round_root, admission


def _round_admissions(scope):
    """Read all consumed admissions for this round under the original lock pair."""
    root = Path("/root")
    info = root.lstat()
    need(stat.S_ISDIR(info.st_mode) and info.st_uid == info.st_gid == 0
         and stat.S_IMODE(info.st_mode) == 0o700, "untrusted admission parent")
    prefix = "sanq-r4-admission-" + scope.round_id + "-"
    return {p.name for p in root.iterdir() if p.name.startswith(prefix)}


def _unconsumed_round(scope):
    root, _ = _paths(scope, "0"*24)
    preview = root.parent / ("preview-" + scope.round_id)
    need(not _round_admissions(scope) and not root.exists() and not root.is_symlink()
         and not preview.exists() and not preview.is_symlink(), "round already consumed")


def _require_exit_admission(scope, original_nonce):
    _, original = _paths(scope, original_nonce)
    need(_round_admissions(scope) == {original.name},
         "independent exit admission already consumed or ambiguous")


def _candidate_paths(scope):
    return ({r: "/etc/nginx/sites-available/sanq-" + r + ".conf" for r in ("api","web")},
            {r: "/etc/nginx/sites-available/" + leaf for r,leaf in scope.candidate_names.items()})


def _candidate_digests(candidate_raw):
    need(type(candidate_raw) is dict and set(candidate_raw) == {"api","web"}
         and all(type(raw) is bytes and 0 < len(raw) <= 128*1024
                 for raw in candidate_raw.values()), "invalid maintenance candidate bytes")
    return {r: digest(raw) for r,raw in candidate_raw.items()}


def _verify_mac(scope, mac, verifier, ssh_pin, now):
    need(type(mac) is SignedOriginal, "missing Mac consumed original")
    m = _original(mac.raw, "mac")
    need(m["scopeSha256"] == scope.sha256 and m["sourceSha"] == scope.source_sha
         and m["retentionId"] == scope.retention_id and m["protectionSha256"] == scope.protection_sha256
         and m["sshHostKeySha256"] == ssh_pin, "Mac consumed intent differs")
    from sanq_outer_live_authority import _hex, HEX24, HEX64
    _hex(m["nonce"], HEX24, "Mac nonce")
    _hex(ssh_pin, HEX64, "SSH pin")
    _deadline(m, scope, now, action="isolate", role="mac")
    need(verifier.verify("mac", mac.raw, mac.signature) is None, "Mac signer differs")
    return m


def vm_witness_original(scope, mac, candidate_raw, verifier, sign_vm, locks, *, ssh_pin, history=None):
    """Candidate VM witness producer; never signs an arbitrary supplied inspect.

    Must be called only by the reviewed root peer under independently pinned
    configuration. Does not mutate production, mint an operator approval or
    create any formal installation record.
    """
    writer.require_live_round(scope)
    need(type(scope) is Scope and type(verifier) is PinnedOpenSSHVerifier
         and type(locks) is writer.OriginalLockLease and locks.check() is True
         and type(history) is R3History,
         "VM witness requires pinned trust and both original locks")
    _unconsumed_round(scope)
    now = dt.datetime.now(dt.timezone.utc)
    m = _verify_mac(scope, mac, verifier, ssh_pin, now)
    protection = read_protection(scope)
    original = derive_protection(scope, protection)
    probe = LiveReadOnlyProbe(scope, original.pins)
    observed = probe.inspect()
    originals, _ = _candidate_paths(scope)
    need(observed.links == originals and observed.effective_sha256 == scope.original_effective_sha256
         and observed.clover_running is True and observed.timers_paused is True
         and observed.original_writers_healthy is True and observed.no_formal_installation is True
         and not any(leaf in observed.candidate_hashes for leaf in scope.candidate_names.values()),
         "VM witness does not observe protected original perimeter")
    foundation = R3Foundation(scope, protection, locks, probe, action="isolate", history=history)
    foundation.check(observed)
    clover = probe.runner((*DOCKER,"inspect","--type","container","--format","{{json .}}",
                           scope.clover_container_id), maximum=MAX_DOCKER, timeout=20)
    evidence = evidence_original(scope, protection, clover)
    import json
    projection = json.loads(evidence)
    now = dt.datetime.now(dt.timezone.utc)
    expires = min(_utc(m["expiresUtc"]), _utc(scope.window_end_utc), now + dt.timedelta(minutes=30))
    need(now < expires and locks.check() is True and read_protection(scope) == protection
         and probe.inspect() == observed, "VM witness original observation changed")
    value = {"kind":"sanq-r4-vm-protection-witness","scopeSha256":scope.sha256,
             "nonce":m["nonce"],"macIntentSha256":digest(mac.raw),
             "protectionSha256":scope.protection_sha256,"vmInstanceId":"Sanq-AWS",
             "vmEvidenceSha256":digest(evidence),
             "cloverBaselineSha256":projection["cloverBaselineSha256"],
             "candidateSha256":_candidate_digests(candidate_raw),
             "createdUtc":now.isoformat().replace("+00:00","Z"),
             "expiresUtc":expires.isoformat().replace("+00:00","Z"),
             "startAuthorized":False,"canExecute":False}
    raw = canonical(value)
    signed = SignedOriginal(raw, sign_vm(raw))
    need(verifier.verify("vm", signed.raw, signed.signature) is None
         and locks.check() is True and dt.datetime.now(dt.timezone.utc) < expires
         and read_protection(scope) == protection, "VM witness signer or freshness differs")
    foundation.check(probe.inspect())
    need(dt.datetime.now(dt.timezone.utc) < expires, "VM witness expired during foundation readback")
    return signed, evidence


def bind_originals(scope, protection, evidence, mac, vm, approval, verifier, *, ssh_pin,
                   review=None):
    """Offline-testable composition: authenticate originals before extracting pins."""
    grant = bind_signed_round(scope, mac, vm, approval, verifier,
                              expected_ssh_host_key_sha256=ssh_pin,
                              expected_vm_instance_id="Sanq-AWS", review=review)
    original = bind_evidence(scope, protection, vm, evidence)
    return grant, original


class _ReadOnlyReview:
    """Historical signed authority is never passed to a mutating adapter."""
    def __init__(self, scope, probe, locks, protection, history):
        self.scope, self.probe, self.locks, self.protection = scope, probe, locks, protection
        self.foundation = R3Foundation(scope, protection, locks, probe, action="exit", history=history)

    def guard(self, scope):
        need(scope == self.scope and self.locks.check() is True
             and read_protection(scope) == self.protection, "review Protection drift")

    def observe(self):
        self.guard(self.scope)
        observed = self.probe.inspect()
        self.foundation.check(observed)
        self.guard(self.scope)
        return dataclasses.replace(observed, locks_held=True)


def _historical_grant(scope, mac, vm, isolate_approval, verifier, ssh_pin):
    need(type(verifier) is PinnedOpenSSHVerifier
         and type(isolate_approval) is SignedOriginal,
         "review requires pinned original trust")
    a = _original(isolate_approval.raw, "approval")
    issued = _utc(a["createdUtc"])
    need(a["action"] == "isolate" and issued <= dt.datetime.now(dt.timezone.utc),
         "not a historical isolation approval")
    historical = bind_signed_round(scope, mac, vm, isolate_approval, verifier,
                   expected_ssh_host_key_sha256=ssh_pin, expected_vm_instance_id="Sanq-AWS",
                   now=issued)
    round_root, admission = _paths(scope, historical.nonce)
    with Journal(admission) as journal:
        need(journal.names() == {"00-bound-admission.json"}
             and journal.read("00-bound-admission.json") == _admission_record(scope, historical),
             "historical admission differs")
    return round_root


def historical_exit_review(scope, evidence, mac, vm, isolate_approval, verifier, *, ssh_pin, history=None):
    """Read-only review after isolation authority expires; never authorize replay."""
    need(type(history) is R3History, "review requires historical R3 anchors")
    with writer.OriginalLockLease() as locks:
        protection = read_protection(scope)
        round_root = _historical_grant(scope, mac, vm, isolate_approval, verifier, ssh_pin)
        original = bind_evidence(scope, protection, vm, evidence)
        reviewer = _ReadOnlyReview(scope, LiveReadOnlyProbe(scope, original.pins), locks, protection, history)
        with Journal(round_root) as journal:
            return review_exit(scope, journal, reviewer)


class BoundSession:
    """One same-process isolation or exit transaction; no retry or timer changes."""
    def __init__(self, scope, grant, host, round_root, locks, review):
        self.scope, self.grant, self.host = scope, grant, host
        self.round_root, self.locks, self.review = round_root, locks, review
        self.consumed = False
        self.exit_root = None
        self.business_consumed = False

    def _consume(self, action):
        need(not self.consumed and self.grant.action == action, "bound action already consumed")
        self.consumed = True
        self.locks.check()
        recheck_grant(self.scope, self.grant, action)

    def isolate(self, candidate_raw):
        self._consume("isolate")
        need(_candidate_digests(candidate_raw) == self.grant.candidate_sha256,
             "maintenance bytes not bound to signed approval")
        original, candidate = _candidate_paths(self.scope)
        return isolate(self.scope, self.round_root, original, candidate, candidate_raw, self.host)

    def exit(self):
        self._consume("exit")
        with Journal(self.round_root) as journal:
            self.exit_root = safe_exit(self.scope, journal, self.review,
                independent_exit_approval(self.grant, self.review), self.host)
        return self.exit_root

    def verify_business(self):
        need(self.exit_root is not None and not self.business_consumed,
             "no unique restored perimeter")
        # Before consuming probe attempts, require the separate authorized
        # timer restoration to have actually completed.
        observed = self.host.observe()
        need(observed.timers_active is True, "timers not restored by separate operation")
        self.business_consumed = True
        return verify_business(self.scope, self.exit_root, self.host)


@contextlib.contextmanager
def open_bound_session(scope, evidence, mac, vm, approval, verifier, channel, sign_vm, *,
                       ssh_pin, review=None, original_isolate_approval=None, history=None):
    """Sealed candidate wiring, not a command users may invoke in production.

    The caller must be the independently admitted root launcher. It owns the
    fixed authenticated SSH pipe and signer lifetime. Actual R3 foundation
    checks, trust provisioning and final activation remain release blockers.
    """
    writer.require_live_round(scope)
    need(type(verifier) is PinnedOpenSSHVerifier and type(channel) is PipeFrames
         and type(history) is R3History,
         "unbound root trust or transport")
    with writer.OriginalLockLease() as locks:
        protection = read_protection(scope)
        grant, original = bind_originals(scope, protection, evidence, mac, vm, approval,
                                         verifier, ssh_pin=ssh_pin, review=review)
        round_root, admission = _paths(scope, grant.nonce)
        if grant.action == "exit":
            need(_historical_grant(scope, mac, vm, original_isolate_approval,
                                   verifier, ssh_pin) == round_root,
                 "exit does not bind original isolation")
            original_nonce = _original(original_isolate_approval.raw, "approval")["nonce"]
            _require_exit_admission(scope, original_nonce)
        else:
            need(original_isolate_approval is None, "unexpected historical approval")
            _unconsumed_round(scope)
        action_root = round_root if grant.action == "isolate" else round_root / ("exit-" + grant.nonce)
        # The original action receipt is always created by the existing core.
        need(not action_root.exists() and not action_root.is_symlink(), "action already consumed")
        probe = LiveReadOnlyProbe(scope, original.pins)
        # Read only: refuse incompatible log metadata or original foundation
        # before consuming the action admission. The lease is already held.
        foundation = R3Foundation(scope, protection, locks, probe, action=grant.action, history=history)
        foundation.check(probe.inspect())
        log_anchor(probe.runner, original.pins)
        persist_admission(scope, grant, admission)
        ops = writer.BoundedLinuxMutations(scope, grant, locks, admission, action_root)
        host = writer.AuthorizedHost(scope, grant, locks, probe, ops, admission)
        ops._bind_foundation(foundation)
        exchange = VMExchange(scope, grant, channel, verifier, sign_vm, ops._gate)
        ops._bind_http_evidence(original.origin_certificate_sha256, exchange)
        host.guard(scope)
        yield BoundSession(scope, grant, host, round_root, locks, review)


def prepare_mac_peer(scope, protection, evidence, mac, vm, approval, verifier,
                     channel, sign_mac, check_peer, private_root, *, ssh_pin, review=None):
    """Bind the corresponding Mac side without opening SSH or accepting peer keys."""
    writer.require_live_round(scope)
    need(type(verifier) is PinnedMacOpenSSHVerifier and type(channel) is PipeFrames,
         "unbound Mac trust or transport")
    check_peer()
    grant, _ = bind_originals(scope, protection, evidence, mac, vm, approval,
                              verifier, ssh_pin=ssh_pin, review=review)
    check_peer()
    return MacPeer(scope, grant, channel, verifier, sign_mac, check_peer, private_root)
