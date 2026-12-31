"""R4-P3-B independent Mac/VM authorization binding; no production admission.

This module validates *signed* originals against an externally pinned trust
verifier.  The verifier and roots are NOT created or installed here.  A local
testing verifier is not a production authority, and this module never executes
perimeter operations or grants installation START.
"""
import dataclasses
import datetime as dt
import hmac
import json
import re

from sanq_outer_perimeter import Journal, Scope, PerimeterRejected, canonical, digest, need, _utc

HEX24 = re.compile(r"[0-9a-f]{24}\Z")
HEX64 = re.compile(r"[0-9a-f]{64}\Z")
_ISSUE_SEAL = object()
SCHEMA_KEYS = {
    "mac": {"kind", "scopeSha256", "nonce", "sourceSha", "retentionId",
            "protectionSha256", "createdUtc", "expiresUtc", "sshHostKeySha256",
            "startAuthorized", "canExecute"},
    "vm": {"kind", "scopeSha256", "nonce", "macIntentSha256",
           "protectionSha256", "vmInstanceId", "vmEvidenceSha256",
           "cloverBaselineSha256",
           "candidateSha256", "createdUtc", "expiresUtc", "startAuthorized",
           "canExecute"},
    "approval": {"kind", "scopeSha256", "nonce", "macIntentSha256",
                 "vmWitnessSha256", "candidateSha256", "action",
                 "reviewSha256", "createdUtc",
                 "expiresUtc", "startAuthorized", "canExecute"},
}
KINDS = {
    "mac": "sanq-r4-mac-consumed-intent",
    "vm": "sanq-r4-vm-protection-witness",
    "approval": "sanq-r4-operator-independent-approval",
}
MAX_ORIGINAL = 8192


def _original(raw, kind):
    need(type(raw) is bytes and 0 < len(raw) <= MAX_ORIGINAL,
         "invalid bound original size")
    try:
        value = json.loads(raw, object_pairs_hook=_unique)
    except (ValueError, UnicodeError) as error:
        raise PerimeterRejected("invalid signed original encoding") from error
    need(type(value) is dict and set(value) == SCHEMA_KEYS[kind]
         and value["kind"] == KINDS[kind] and canonical(value) == raw,
         "noncanonical or unrelated signed original")
    need(value["startAuthorized"] is False and value["canExecute"] is False,
         "signed original must not authorize installation")
    return value


def _unique(pairs):
    value = {}
    for key, item in pairs:
        need(key not in value, "duplicate evidence key")
        value[key] = item
    return value


def _hex(value, matcher, reason):
    need(type(value) is str and matcher.fullmatch(value), "invalid " + reason)


def _deadline(record, scope, now, *, action, role):
    issued = _utc(record["createdUtc"])
    expires = _utc(record["expiresUtc"])
    need(issued < expires and expires - issued <= dt.timedelta(minutes=30),
         "signed evidence lifetime oversized")
    if action == "isolate" or role == "approval":
        need(issued <= now < expires,
             "signed evidence deadline expired")
    if action == "isolate":
        need(_utc(scope.window_start_utc) <= now < _utc(scope.window_end_utc)
             and expires <= _utc(scope.window_end_utc),
             "isolation authorization exceeds maintenance window")
    else:
        need(role == "approval" or issued <= _utc(scope.window_end_utc),
             "historical round evidence originated after protected window")


@dataclasses.dataclass(frozen=True)
class SignedOriginal:
    raw: bytes
    signature: bytes

    def __post_init__(self):
        need(type(self.raw) is bytes and 0 < len(self.raw) <= MAX_ORIGINAL
             and type(self.signature) is bytes and 0 < len(self.signature) <= 8192,
             "missing signed original or detached signature")


@dataclasses.dataclass(frozen=True)
class BoundGrant:
    """Identity binding only; callers must still hold locks and host guards."""

    scope_sha256: str
    nonce: str
    action: str
    mac_intent_sha256: str
    vm_witness_sha256: str
    approval_sha256: str
    review_sha256: str | None
    expires_utc: str
    candidate_sha256: dict
    clover_baseline_sha256: str
    _seal: object = dataclasses.field(repr=False, compare=False, default=None)

    def __post_init__(self):
        need(self._seal is _ISSUE_SEAL, "unverified grant construction")
        need(type(self.candidate_sha256) is dict
             and set(self.candidate_sha256) == {"api", "web"}
             and all(type(v) is str and HEX64.fullmatch(v)
                     for v in self.candidate_sha256.values()),
             "invalid candidate authorization")
        for field in ("scope_sha256", "mac_intent_sha256",
                      "vm_witness_sha256", "approval_sha256", "clover_baseline_sha256"):
            _hex(getattr(self, field), HEX64, field)
        _hex(self.nonce, HEX24, "nonce")
        need(self.action in ("isolate", "exit"), "unknown operation grant")
        need((self.review_sha256 is None if self.action == "isolate" else
              type(self.review_sha256) is str and
              HEX64.fullmatch(self.review_sha256) is not None),
             "missing independent exit review")
        _utc(self.expires_utc)


def bind_signed_round(scope, mac, vm, approval, verifier, *,
                      expected_ssh_host_key_sha256, expected_vm_instance_id,
                      review=None, now=None):
    """Two different signer roles plus a separate action-specific approval.

    'verifier.verify(role, raw, signature)' MUST independently check a pinned,
    non-user-selected public key and raise for an untrusted signature.  Production
    integration must independently prove provenance of the consumed originals.
    """
    need(type(scope) is Scope and all(type(item) is SignedOriginal
                                      for item in (mac, vm, approval)),
         "wrong signed round inputs")
    _hex(expected_ssh_host_key_sha256, HEX64, "host-key")
    need(type(expected_vm_instance_id) is str and
         re.fullmatch(r"Sanq-AWS", expected_vm_instance_id),
         "unexpected VM instance")
    need(callable(getattr(verifier, "verify", None)), "unreviewed trust verifier")
    now = dt.datetime.now(dt.timezone.utc) if now is None else now
    need(type(now) is dt.datetime and now.tzinfo is not None
         and now.utcoffset() == dt.timedelta(0), "UTC clock required")
    contents = {}
    for role, original in (("mac", mac), ("vm", vm), ("approval", approval)):
        contents[role] = _original(original.raw, role)
    m, v, a = contents["mac"], contents["vm"], contents["approval"]
    for record in (m, v, a):
        need(record["scopeSha256"] == scope.sha256,
             "Mac/VM scope mismatch")
        _hex(record["nonce"], HEX24, "nonce")
    need(v["nonce"] == m["nonce"], "Mac/VM round nonce mismatch")
    need(m["sourceSha"] == scope.source_sha and
         m["retentionId"] == scope.retention_id and
         m["protectionSha256"] == scope.protection_sha256 and
         m["sshHostKeySha256"] == expected_ssh_host_key_sha256,
         "Mac source, retention, protection or SSH host identity drift")
    need(v["macIntentSha256"] == digest(mac.raw)
         and v["protectionSha256"] == scope.protection_sha256
         and v["vmInstanceId"] == expected_vm_instance_id,
         "VM witness not bound to consumed Mac original")
    _hex(v["vmEvidenceSha256"], HEX64, "VM evidence hash")
    _hex(v["cloverBaselineSha256"], HEX64, "protected Clover baseline hash")
    expected_candidates = v["candidateSha256"]
    need(type(expected_candidates) is dict
         and set(expected_candidates) == {"api", "web"}
         and all(type(item) is str and HEX64.fullmatch(item)
                 for item in expected_candidates.values())
         and a["candidateSha256"] == expected_candidates,
         "candidate digests differ between signed authorities")
    need(a["macIntentSha256"] == digest(mac.raw) and
         a["vmWitnessSha256"] == digest(vm.raw),
         "operator approval does not bind both originals")
    action = a["action"]
    need(action in ("isolate", "exit"), "unsupported signed action")
    need(_utc(a["createdUtc"]) >=
         max(_utc(m["createdUtc"]), _utc(v["createdUtc"])),
         "approval predates signed round originals")
    if action == "exit":
        need(a["nonce"] != m["nonce"], "exit nonce must be a new independent nonce")
        need(type(review) is dict and review.get("scopeSha256") == scope.sha256
             and a["reviewSha256"] == digest(canonical(review)),
             "independent exit review digest differs")
    else:
        need(a["nonce"] == m["nonce"] and review is None
             and a["reviewSha256"] is None,
             "isolation approval is not bound to Mac round")
    for role, record in (("mac", m), ("vm", v), ("approval", a)):
        _deadline(record, scope, now, action=action, role=role)
    # Trust must be checked on the exact original bytes, not reconstructed JSON.
    for role, original in (("mac", mac), ("vm", vm), ("approval", approval)):
        result = verifier.verify(role, original.raw, original.signature)
        need(result is None, "trust verifier must raise, never grant by bool")
    return BoundGrant(scope.sha256, a["nonce"], action, digest(mac.raw),
                      digest(vm.raw), digest(approval.raw),
                      a["reviewSha256"], (min((m["expiresUtc"], v["expiresUtc"], a["expiresUtc"]), key=_utc)
                       if action == "isolate" else a["expiresUtc"]),
                      expected_candidates.copy(), v["cloverBaselineSha256"], _ISSUE_SEAL)


def _admission_record(scope, grant):
    return {"kind": "sanq-r4-bound-independent-admission",
            "scopeSha256": scope.sha256,
            "action": grant.action,
            "nonce": grant.nonce,
            "macIntentSha256": grant.mac_intent_sha256,
            "vmWitnessSha256": grant.vm_witness_sha256,
            "approvalSha256": grant.approval_sha256,
            "candidateSha256": grant.candidate_sha256,
            "cloverBaselineSha256": grant.clover_baseline_sha256,
            "reviewSha256": grant.review_sha256,
            "expiresUtc": grant.expires_utc,
            "readyToInstall": False, "canExecute": False, "restoreProven": False}


def persist_admission(scope, grant, admission_root):
    """Separate durable, create-only authority binding BEFORE perimeter writes."""
    recheck_grant(scope, grant, grant.action)
    with Journal(admission_root, create=True) as journal:
        need(journal.names() == set(), "admission root is not fresh")
        journal.append("00-bound-admission.json", _admission_record(scope, grant))
    return digest(canonical(_admission_record(scope, grant)))


def verify_admission_receipt(scope, grant, admission_root):
    recheck_grant(scope, grant, grant.action)
    with Journal(admission_root) as journal:
        need(journal.names() == {"00-bound-admission.json"}
             and journal.read("00-bound-admission.json") ==
                 _admission_record(scope, grant),
             "unbound or altered consumed admission receipt")
    return True


def recheck_grant(scope, grant, action, *, now=None):
    need(type(scope) is Scope and type(grant) is BoundGrant
         and grant.scope_sha256 == scope.sha256 and grant.action == action,
         "authorization not bound to operation")
    now = dt.datetime.now(dt.timezone.utc) if now is None else now
    need(type(now) is dt.datetime and now.tzinfo is not None
         and now.utcoffset() == dt.timedelta(0)
         and now < _utc(grant.expires_utc), "authorization expired")
    if action == "isolate":
        need(_utc(scope.window_start_utc) <= now < _utc(scope.window_end_utc),
             "maintenance window has expired")


def independent_exit_approval(grant, review):
    """P2 safe_exit consumes this exact claim; signer verified above."""
    need(type(grant) is BoundGrant and grant.action == "exit"
         and type(review) is dict
         and hmac.compare_digest(grant.review_sha256, digest(canonical(review))),
         "exit grant and review mismatch")
    return {"scopeSha256": grant.scope_sha256,
            "reviewSha256": grant.review_sha256,
            "exitNonce": grant.nonce,
            "macIntentSha256": grant.mac_intent_sha256,
            "approvedForSafeExit": True}
