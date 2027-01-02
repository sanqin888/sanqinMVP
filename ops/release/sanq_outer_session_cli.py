"""Fixed Mac/VM session, loaded only from the independently pinned R4 launcher.

No installer entrypoint, arbitrary remote shell, automatic retry, timer write,
or trust enrollment. The existing live gate is mandatory on both endpoints.
"""
import base64
import contextlib
import datetime as dt
import getpass
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import select
import signal
import stat
import struct
import subprocess
import sys
import time
import warnings

import sanq_deploy as transport
import sanq_outer_bound_entry as entry
import sanq_outer_live_mutations as writer
from sanq_outer_perimeter import Scope, Journal, canonical, digest, need, _utc
from sanq_outer_live_authority import SignedOriginal, _original, bind_signed_round, recheck_grant
from sanq_outer_live_signatures import (
    PinnedOpenSSHVerifier, PinnedMacOpenSSHVerifier, TRUST_PATHS, TRUST_PRINCIPALS,
    NAMESPACE, _trusted_root_bytes, _check_signature)
from sanq_outer_public_exchange import (
    PipeFrames, _signed_frame, _verified_frame, _b64, _unb64, consume_mac_intent)
from sanq_outer_protection_binding import read_protection, derive_protection, bind_evidence
from sanq_outer_live_foundation import R3Foundation
from sanq_outer_live_probe import LiveReadOnlyProbe
from sanq_outer_history import R3History
from sanq_outer_tagged_http import log_anchor, PROBE_SECONDS
from sanq_outer_timer_exit import snapshot, paused_original, wait_catch_up, TIMERS


REMOTE = ("exec /usr/bin/sudo -k -S -p SANQ_R4_SUDO_PASSWORD: -- "
          "/usr/bin/python3 -I -S -B /opt/sanq/perimeter-entry/sanq_outer_launch.py vm")
PROMPT = b"SANQ_R4_SUDO_PASSWORD:"
PHASES = ("preflight", "witness", "isolate", "review", "exit")
MAX_SESSION = 1800
TIMER_WAIT = 300
# Conservative candidate admission floors; real timing remains a field gate.
MIN_ACTION_BUDGET = {"isolate":1440,"exit":1200}
SIGN_BYTES = 8192


def _now():
    return dt.datetime.now(dt.timezone.utc)


def _stamp(value):
    return value.isoformat().replace("+00:00","Z")


def _hex(value, n):
    return type(value) is str and re.fullmatch(r"[0-9a-f]{"+str(n)+"}", value)


def _plain(raw):
    v = json.loads(raw)
    need(type(v) is dict and canonical(v) == raw, "invalid original JSON")
    return v


def _key_blob(raw):
    parts = raw.split()
    need(len(parts) >= 2 and parts[0] == b"ssh-ed25519", "not an Ed25519 public key")
    blob = base64.b64decode(parts[1], validate=True)
    prefix = struct.pack("!I", 11)+b"ssh-ed25519"+struct.pack("!I", 32)
    need(blob.startswith(prefix) and len(blob) == len(prefix)+32
         and base64.b64encode(blob) == parts[1], "invalid Ed25519 key encoding")
    return blob


def _role_key(raw, role):
    fields = raw.split()
    need(raw.endswith(b"\n") and raw.count(b"\n") == 1 and len(fields) == 3
         and fields[0] == TRUST_PRINCIPALS[role].encode(),
         "allowed-signers must contain exactly the reviewed principal/key")
    return _key_blob(b" ".join(fields[1:]))


def _same_host_key(fingerprint, config):
    need(fingerprint.startswith("SHA256:"), "SSH fingerprint format differs")
    raw = base64.b64decode(fingerprint[7:]+"=", validate=True)
    need(len(raw) == 32 and raw.hex() == config["sshHostKeySha256"],
         "SSH profile is not the independent host-key pin")


def _vm_host_key(config):
    path = Path("/etc/ssh/ssh_host_ed25519_key.pub")
    for parent in (Path("/etc"), path.parent):
        s = parent.lstat()
        need(stat.S_ISDIR(s.st_mode) and s.st_uid == s.st_gid == 0
             and not stat.S_IMODE(s.st_mode) & 0o022, "SSH host key parent differs")
    fd = os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC)
    try:
        s = os.fstat(fd)
        need(stat.S_ISREG(s.st_mode) and s.st_uid == s.st_gid == 0 and s.st_nlink == 1
             and not stat.S_IMODE(s.st_mode) & 0o022 and 0 < s.st_size <= 4096,
             "VM host public key metadata differs")
        identity = lambda v:(v.st_dev,v.st_ino,v.st_size,v.st_mode,v.st_uid,v.st_gid,
                             v.st_nlink,v.st_mtime_ns,v.st_ctime_ns)
        raw = os.read(fd,4097)
        need(len(raw) == s.st_size and identity(s) == identity(os.fstat(fd))
             == identity(path.lstat()) and
             hashlib.sha256(_key_blob(raw)).hexdigest() == config["sshHostKeySha256"],
             "VM host public key differs")
    finally:
        os.close(fd)


class Signer:
    def __init__(self, path, role, environment, verifier, read, expected=None):
        self.path,self.role,self.environment,self.verifier,self.read = path,role,environment,verifier,read
        self.expected = expected

    def __call__(self, raw):
        need(type(raw) is bytes and 0 < len(raw) <= SIGN_BYTES, "signing input outside bound")
        # Mac supplies the reviewed public key (agent holds private key); VM
        # supplies a root-private key file. Neither key material enters frames.
        before = self.path.lstat()
        need(stat.S_ISREG(before.st_mode) and before.st_uid == os.geteuid()
             and before.st_nlink == 1 and stat.S_IMODE(before.st_mode) in (0o400,0o600)
             and (self.role != "vm" or before.st_gid == 0), "signing key metadata differs")
        if self.expected is not None:
            need(_key_blob(self.read(self.path, os.geteuid(), 4096)) == self.expected,
                 "local agent public signing key differs")
        try:
            result = subprocess.run(["/usr/bin/ssh-keygen","-Y","sign","-f",str(self.path),"-n",NAMESPACE],
                 input=raw,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                 cwd="/",env=self.environment,timeout=15,check=False)
        except (OSError,subprocess.TimeoutExpired):
            need(False, "signer command unavailable")
        after = self.path.lstat()
        need(result.returncode == 0 and len(result.stdout) <= 8192 and len(result.stderr) <= 8192
             and (before.st_dev,before.st_ino,before.st_size,before.st_ctime_ns)
             == (after.st_dev,after.st_ino,after.st_size,after.st_ctime_ns), "signer failed or key changed")
        _check_signature(self.role,raw,result.stdout)
        self.verifier.verify(self.role,raw,result.stdout)
        return result.stdout


def trust(root, config, read, *, vm):
    pins = dict(operator_allowed_signers_sha256=config["operatorAllowedSignersSha256"],
                vm_allowed_signers_sha256=config["vmAllowedSignersSha256"])
    if vm:
        _vm_host_key(config)
        op = _trusted_root_bytes(TRUST_PATHS["mac"], pins["operator_allowed_signers_sha256"])
        witness = _trusted_root_bytes(TRUST_PATHS["vm"], pins["vm_allowed_signers_sha256"])
        verifier = PinnedOpenSSHVerifier(**pins)
        key = TRUST_PATHS["vm"].parent/"vm-witness"
        env = {"PATH":"/usr/bin:/bin","LC_ALL":"C","HOME":"/root"}
    else:
        op = read(root/"operator.allowed_signers",os.geteuid(),4096)
        witness = read(root/"vm.allowed_signers",os.geteuid(),4096)
        verifier = PinnedMacOpenSSHVerifier(op,witness,**pins)
        key = root/"operator-signing.pub"
        env = transport._environment(root.parent)
        need("SSH_AUTH_SOCK" in env, "local signing agent unavailable")
    operator_key, vm_key = _role_key(op,"mac"), _role_key(witness,"vm")
    need(operator_key != vm_key, "signing roles must use distinct public keys")
    return verifier, Signer(key,"vm" if vm else "mac",env,verifier,read,
                            expected=None if vm else operator_key)


def _signed(value):
    return {"raw":_b64(value.raw), "signature":_b64(value.signature)}


def _original_from(row):
    need(type(row) is dict and set(row) == {"raw","signature"}, "signed original fields differ")
    return SignedOriginal(_unb64(row["raw"],8192),_unb64(row["signature"],8192))


def _save(root, entries):
    with Journal(root,create=True) as journal:
        for leaf,value in entries.items():
            journal.append(leaf,value)


def _load(root, names):
    with Journal(root) as journal:
        need(journal.names() == set(names),"original receipt inventory differs")
        return {n:journal.read(n) for n in names}


class Wire:
    """One authenticated frame at a time; only the fixed phase vocabulary."""
    def __init__(self, channel, verifier, signer, common, deadline, guard, role, *, scope=None):
        need(scope is None or (type(scope) is Scope and common.get("scopeSha256") == scope.sha256),
             "wire scope binding differs")
        self.channel,self.verifier,self.signer = channel,verifier,signer
        self.common,self.deadline,self.guard,self.role = common,deadline,guard,role
        self.scope = scope

    def live_enabled(self):
        # Unscoped synthetic wires can exercise only the closed-gate handshake.
        need(self.scope is None or self.common.get("scopeSha256") == self.scope.sha256,
             "wire scope binding differs")
        return writer.live_mutation_enabled(self.scope)

    def send(self, kind, payload):
        self.guard()
        statement = dict(self.common,kind=kind,payload=payload)
        self.channel.write(_signed_frame(statement,self.signer(canonical(statement))),
                           self.deadline,check=self.guard)

    def receive(self, kind):
        raw = self.channel.read(self.deadline,check=self.guard)
        statement = _verified_frame(raw,self.verifier,"vm" if self.role=="mac" else "mac",
                                    receipt=False)["statement"]
        need(type(statement.get("payload")) is dict and statement ==
             dict(self.common,kind=kind,payload=statement["payload"]), "session message binding differs")
        self.guard()
        return statement["payload"]

    def bind_grant(self, grant):
        remaining = (_utc(grant.expires_utc)-_now()).total_seconds()
        self.deadline = min(self.deadline,time.monotonic()+remaining)
        need(self.deadline > time.monotonic(), "session grant expired")
        # Never extend an already-running launcher alarm.
        old,_ = signal.getitimer(signal.ITIMER_REAL)
        budget = self.deadline-time.monotonic()
        budget = min(old,budget) if old else budget
        need(budget >= MIN_ACTION_BUDGET[grant.action], "insufficient full action budget")
        signal.setitimer(signal.ITIMER_REAL,budget)


def _vm_hello(wire):
    phase = wire.common["phase"]
    need(wire.role == "vm" and phase in PHASES,"invalid hello role or phase")
    hello = {"liveMutationEnabled":wire.live_enabled()}
    if phase in ("preflight","review"):
        # The VM speaks first again in these phases. Require a signed turn
        # boundary so SSH cannot merge two legitimate VM frames in one read.
        hello["helloNonce"] = secrets.token_hex(12)
    wire.send("hello",hello)
    if phase in ("preflight","review"):
        need(wire.receive("hello-ack") == {"helloSha256":digest(canonical(hello))},
             "hello acknowledgement differs")
        wire.channel.check_idle()
        wire.guard()


def _mac_hello(wire):
    phase = wire.common["phase"]
    need(wire.role == "mac" and phase in PHASES,"invalid hello role or phase")
    hello = wire.receive("hello")
    if phase in ("preflight","review"):
        need(set(hello) == {"liveMutationEnabled","helloNonce"}
             and hello["liveMutationEnabled"] is wire.live_enabled()
             and _hex(hello["helloNonce"],24),"VM hello or gate differs")
        wire.channel.check_idle()
        wire.send("hello-ack",{"helloSha256":digest(canonical(hello))})
    else:
        # These phases already wait for the operator's first signed message.
        need(set(hello) == {"liveMutationEnabled"}
             and hello["liveMutationEnabled"] is wire.live_enabled(),"VM gate differs")


def _confirm(phrase):
    need(sys.stdin.isatty() and sys.stderr.isatty(), "operator confirmation must be interactive")
    print("Type exactly "+phrase+" to continue; anything else stops:",file=sys.stderr,flush=True)
    need(sys.stdin.readline(160) == phrase+"\n", "operator declined or confirmation differs")


def _approval(scope, mac, vm, action, signer, review=None):
    m,v = _original(mac.raw,"mac"),_original(vm.raw,"vm")
    now = _now()
    end = now+dt.timedelta(minutes=30)
    if action == "isolate":
        end = min(end,_utc(scope.window_end_utc),_utc(m["expiresUtc"]),_utc(v["expiresUtc"]))
    need(now < end, "no remaining authorization budget")
    nonce = m["nonce"] if action=="isolate" else secrets.token_hex(12)
    print("Independent action review: "+canonical({"action":action,"scopeSha256":scope.sha256,
          "sourceSha":scope.source_sha,"protectionSha256":scope.protection_sha256,
          "macIntentSha256":digest(mac.raw),"vmWitnessSha256":digest(vm.raw),
          "candidateSha256":v["candidateSha256"],"review":review,"expiresUtc":_stamp(end)}).decode("ascii"),
          file=sys.stderr,flush=True)
    _confirm(action.upper()+" "+nonce)
    now = _now()
    need(now < end, "approval deadline elapsed")
    raw = canonical({"kind":"sanq-r4-operator-independent-approval","scopeSha256":scope.sha256,
          "nonce":nonce,"macIntentSha256":digest(mac.raw),"vmWitnessSha256":digest(vm.raw),
          "candidateSha256":v["candidateSha256"],"action":action,
          "reviewSha256":None if review is None else digest(canonical(review)),
          "createdUtc":_stamp(now),"expiresUtc":_stamp(end),"startAuthorized":False,"canExecute":False})
    return SignedOriginal(raw,signer(raw))


def _roots(receipts, scope):
    ident = scope.round_id
    return {k:receipts/(k+"-"+ident) for k in ("bundle","isolate-approval","exit-approval","review","timer")}


def _save_bundle(root, mac, vm, evidence, config_sha):
    _save(root,{"mac.json":_signed(mac),"vm.json":_signed(vm),"evidence.json":{"raw":_b64(evidence)},
                "context.json":{"configSha256":config_sha}})


def _bundle(root, config_sha):
    rows = _load(root,("mac.json","vm.json","evidence.json","context.json"))
    need(rows["context.json"] == {"configSha256":config_sha},"witness entry config changed")
    return _original_from(rows["mac.json"]),_original_from(rows["vm.json"]),_unb64(rows["evidence.json"]["raw"],8192)


def _saved_approval(root):
    return _original_from(_load(root,("approval.json",))["approval.json"])


def _verify_bundle(scope, protection, mac, vm, evidence, verifier, config):
    m,v = _original(mac.raw,"mac"),_original(vm.raw,"vm")
    verifier.verify("mac",mac.raw,mac.signature)
    verifier.verify("vm",vm.raw,vm.signature)
    need(v["nonce"] == m["nonce"] and v["macIntentSha256"] == digest(mac.raw)
         and v["vmInstanceId"] == "Sanq-AWS" and m["scopeSha256"] == scope.sha256
         and m["sourceSha"] == scope.source_sha and m["retentionId"] == scope.retention_id
         and m["protectionSha256"] == scope.protection_sha256
         and m["sshHostKeySha256"] == config["sshHostKeySha256"]
         and v["candidateSha256"] == config["candidateSha256"], "witness bundle differs")
    bind_evidence(scope,protection,vm,evidence)


def _review_value(original,scope,verifier):
    verifier.verify("vm",original.raw,original.signature)
    row = _plain(original.raw)
    need(set(row) == {"kind","scopeSha256","review"} and row["kind"] == "sanq-r4-vm-exit-review"
         and row["scopeSha256"] == scope.sha256 and row["review"]["scopeSha256"] == scope.sha256,
         "review original differs")
    return row["review"]


def _read_review(root,scope,verifier):
    return _review_value(_original_from(_load(root,("review.json",))["review.json"]),scope,verifier)


def _timer_statement(scope, grant, restored, before_sha):
    return {"scopeSha256":scope.sha256,"nonce":grant.nonce,"approvalSha256":grant.approval_sha256,
            "perimeterRestoredSha256":restored,"pausedClockSha256":before_sha,
            "timers":list(TIMERS),"canExecute":False,"restoreProven":False}


def _vm_timers(session, wire, roots, protection):
    scope,grant = session.scope,session.grant
    with Journal(session.exit_root) as journal:
        restored = digest(canonical(journal.read("perimeter-restored.json")))
    observed = session.host.observe()
    need(observed.timers_paused is True,"timer already changed before independent approval")
    before = snapshot()
    paused = paused_original(_plain(protection),before)
    request = _timer_statement(scope,grant,restored,paused)
    wire.send("timer-review",request)
    approved = _original_from(wire.receive("timer-approval"))
    wire.verifier.verify("approval",approved.raw,approved.signature)
    need(_plain(approved.raw) == dict(request,kind="sanq-r4-manual-timer-approval"),
         "independent timer approval differs")
    recheck_grant(scope,grant,"exit")
    # Reconfirm original state before permitting the manual operation.
    need(session.host.observe().timers_paused is True,"timer state changed during approval")
    need(paused_original(_plain(protection),snapshot()) == paused,"timer baseline changed during approval")
    _save(roots["timer"],{"request.json":request,"approval.json":_signed(approved)})
    wire.send("timer-authorized",{"approvalSha256":digest(approved.raw)})
    def guard():
        wire.guard()
        wire.channel.check_idle()
        recheck_grant(scope,grant,"exit")
        need(session.locks.check() is True and read_protection(scope) == protection,
             "original timer recovery guard changed")
    deadline = min(wire.deadline,time.monotonic()+TIMER_WAIT)
    result = wait_catch_up(before,deadline,guard)
    session.host.observe()  # full restored generation, R3 foundation + actual timer checks
    with Journal(roots["timer"]) as journal:
        journal.append("catch-up.json",result)
    wire.send("timer-observed",result)
    need(wire.receive("timer-observed-ack") == {"evidenceSha256":digest(canonical(result))},
         "timer observation not acknowledged")


def _mac_timers(scope,grant,wire,roots):
    request = wire.receive("timer-review")
    need(request == _timer_statement(scope,grant,request.get("perimeterRestoredSha256"),
                 request.get("pausedClockSha256")) and
         all(_hex(request[k],64) for k in ("perimeterRestoredSha256","pausedClockSha256")),
         "timer review not bound to restored perimeter")
    print(canonical(request).decode("ascii"),file=sys.stderr,flush=True)
    _confirm("RESTORE TIMERS "+grant.nonce)
    original = canonical(dict(request,kind="sanq-r4-manual-timer-approval"))
    approval = SignedOriginal(original,wire.signer(original))
    _save(roots["timer"],{"request.json":request,"approval.json":_signed(approval)})
    wire.send("timer-approval",_signed(approval))
    need(wire.receive("timer-authorized") == {"approvalSha256":digest(original)},
         "timer authorization not durably acknowledged")
    print("Independently authorized manual operation ONLY: in a second authenticated VM terminal run:\n"
          "sudo /usr/bin/systemctl start "+" ".join(TIMERS)+"\n"
          "Do not run again; awaiting idle/success and catch-up readback.",file=sys.stderr,flush=True)
    result = wire.receive("timer-observed")
    need(set(result) == {"beforeSha256","afterSha256","observations","stableIdle","restoreProven","canExecute"}
         and result["beforeSha256"] == request["pausedClockSha256"]
         and _hex(result["afterSha256"],64) and result["stableIdle"] is True
         and result["restoreProven"] is result["canExecute"] is False
         and set(result["observations"]) == set(TIMERS)
         and all(v in ("CATCH_UP_EXECUTION_OBSERVED","NO_NEW_TRIGGER_OBSERVED")
                 for v in result["observations"].values()),"timer observation differs")
    with Journal(roots["timer"]) as journal:
        journal.append("catch-up.json",result)
    wire.send("timer-observed-ack",{"evidenceSha256":digest(canonical(result))})


def _serve_vm(phase, scope, protection, candidates, roots, wire, config):
    _require_phase(scope,phase)
    history = R3History()
    ssh_pin = config["sshHostKeySha256"]
    if phase == "preflight":
        with writer.OriginalLockLease() as locks:
            original = derive_protection(scope,protection)
            probe = LiveReadOnlyProbe(scope,original.pins)
            foundation = R3Foundation(scope,protection,locks,probe,action="isolate",history=history)
            observed = probe.inspect()
            need(observed.links == entry._candidate_paths(scope)[0]
                 and observed.effective_sha256 == scope.original_effective_sha256
                 and observed.clover_running is True and observed.original_writers_healthy is True
                 and observed.no_formal_installation is True, "preflight original perimeter differs")
            foundation.check(observed)
            log_anchor(probe.runner, original.pins)
        wire.send("preflight-result",{"outcome":"READ_ONLY_PREFLIGHT_OBSERVED",
                   "liveMutationEnabled":writer.live_mutation_enabled(scope),"canExecute":False})
        return
    if phase == "witness":
        mac = _original_from(wire.receive("intent"))
        with writer.OriginalLockLease() as locks:
            vm,evidence = entry.vm_witness_original(scope,mac,candidates,wire.verifier,wire.signer,
                                                    locks,ssh_pin=ssh_pin,history=history)
            _save_bundle(roots["bundle"],mac,vm,evidence,wire.common["configSha256"])
        wire.send("witness-result",{"witness":_signed(vm),"evidence":_b64(evidence)})
        return
    mac,vm,evidence = _bundle(roots["bundle"],wire.common["configSha256"])
    _verify_bundle(scope,protection,mac,vm,evidence,wire.verifier,config)
    iso = _saved_approval(roots["isolate-approval"]) if phase != "isolate" else None
    if phase == "review":
        review = entry.historical_exit_review(scope,evidence,mac,vm,iso,wire.verifier,
                                               ssh_pin=ssh_pin,history=history)
        raw = canonical({"kind":"sanq-r4-vm-exit-review","scopeSha256":scope.sha256,"review":review})
        signed = SignedOriginal(raw,wire.signer(raw))
        _save(roots["review"],{"review.json":_signed(signed)})
        wire.send("review-result",_signed(signed))
        return
    review = _read_review(roots["review"],scope,wire.verifier) if phase=="exit" else None
    approval = _original_from(wire.receive("approval"))
    grant,_ = entry.bind_originals(scope,protection,evidence,mac,vm,approval,wire.verifier,
                                   ssh_pin=ssh_pin,review=review)
    need(grant.action == phase,"action not bound to requested phase")
    wire.bind_grant(grant)
    _save(roots[phase+"-approval"],{"approval.json":_signed(approval)})
    with entry.open_bound_session(scope,evidence,mac,vm,approval,wire.verifier,wire.channel,
             wire.signer,ssh_pin=ssh_pin,review=review,original_isolate_approval=iso,history=history) as session:
        if phase == "isolate":
            observed = session.isolate(candidates)
        else:
            session.exit()
            _vm_timers(session,wire,roots,protection)
            observed = session.verify_business()
        wire.send("action-result",{"nonce":grant.nonce,"observationSha256":observed,
                   "outcome":"PERIMETER_ISOLATED" if phase=="isolate" else "PERIMETER_BUSINESS_CHECKS_PASSED",
                   "canExecute":False,"restoreProven":False})


def _serve_mac(phase, scope, protection, roots, wire, config, receipts):
    _require_phase(scope,phase)
    ssh_pin = config["sshHostKeySha256"]
    if phase=="preflight":
        result = wire.receive("preflight-result")
        need(result == {"outcome":"READ_ONLY_PREFLIGHT_OBSERVED",
                        "liveMutationEnabled":writer.live_mutation_enabled(scope),"canExecute":False},
             "read-only preflight result differs")
        return result
    if phase=="witness":
        _confirm("WITNESS "+scope.round_id)
        mac = consume_mac_intent(scope,ssh_pin,receipts,wire.signer,wire.verifier,wire.guard)
        wire.send("intent",_signed(mac))
        row = wire.receive("witness-result")
        need(set(row) == {"witness","evidence"},"unexpected witness response")
        vm,evidence = _original_from(row["witness"]),_unb64(row["evidence"],8192)
        _verify_bundle(scope,protection,mac,vm,evidence,wire.verifier,config)
        _save_bundle(roots["bundle"],mac,vm,evidence,wire.common["configSha256"])
        return {"outcome":"WITNESS_RETAINED","macSha256":digest(mac.raw),"vmSha256":digest(vm.raw),"canExecute":False}
    mac,vm,evidence = _bundle(roots["bundle"],wire.common["configSha256"])
    _verify_bundle(scope,protection,mac,vm,evidence,wire.verifier,config)
    if phase=="review":
        signed = _original_from(wire.receive("review-result"))
        review = _review_value(signed,scope,wire.verifier)
        _save(roots["review"],{"review.json":_signed(signed)})
        return review
    review = _read_review(roots["review"],scope,wire.verifier) if phase=="exit" else None
    if review is not None:
        need(review["classification"] in ("NO_MUTATION","INTENT_ONLY","LINK_PARTIAL",
              "ISOLATED_UNVERIFIED","ISOLATED"), "independent exit is UNKNOWN")
    approval = _approval(scope,mac,vm,phase,wire.signer,review)
    grant,_ = entry.bind_originals(scope,protection,evidence,mac,vm,approval,wire.verifier,
                                   ssh_pin=ssh_pin,review=review)
    wire.bind_grant(grant)
    _save(roots[phase+"-approval"],{"approval.json":_signed(approval)})
    peer = entry.prepare_mac_peer(scope,protection,evidence,mac,vm,approval,wire.verifier,
                          wire.channel,wire.signer,wire.guard,receipts,ssh_pin=ssh_pin,review=review)
    wire.send("approval",_signed(approval))
    if phase=="exit":
        _mac_timers(scope,grant,wire,roots)
    peer.serve(timeout=PROBE_SECONDS,wait_timeout=MAX_SESSION)
    result = wire.receive("action-result")
    need(result == {"nonce":grant.nonce,"observationSha256":result.get("observationSha256"),
                   "outcome":"PERIMETER_ISOLATED" if phase=="isolate" else "PERIMETER_BUSINESS_CHECKS_PASSED",
                   "canExecute":False,"restoreProven":False}
         and _hex(result["observationSha256"],64),"action result differs")
    return result


@contextlib.contextmanager
def _ssh(target, environment, identity):
    argv = transport._ssh_argv(target,{"remote":REMOTE},identity)
    need(argv[:5] == ["/usr/bin/ssh","-F","/dev/null","-n","-T"],"SSH adapter differs")
    # Keep stdin as a pipe for fixed sudo authentication, then canonical frames.
    del argv[3]
    process = subprocess.Popen(argv,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                  env=environment,cwd=target["home"],close_fds=True,start_new_session=True,bufsize=0)
    try:
        need(sys.stdin.isatty() and sys.stderr.isatty(),"sudo authentication requires operator terminal")
        deadline = time.monotonic()+60
        prompt = bytearray()
        while not prompt.endswith(PROMPT):
            need(time.monotonic() < deadline and process.poll() is None and len(prompt) < 4096,
                 "fixed sudo prompt unavailable")
            ready,_,_ = select.select([process.stderr,process.stdout],[],[],1)
            need(process.stdout not in ready,"unexpected output before checked sudo authentication")
            if process.stderr in ready:
                b = os.read(process.stderr.fileno(),1)
                need(bool(b),"SSH/sudo closed before authentication")
                prompt.extend(b)
        need(bytes(prompt).strip() == PROMPT,"unexpected SSH/sudo prompt")
        # No password in argv, environment, logs, receipts, or returned result.
        # A single local tty input is forwarded to the exact SSH sudo stdin.
        with warnings.catch_warnings():
            warnings.simplefilter("error",getpass.GetPassWarning)
            password = getpass.getpass("SanQ VM sudo password (one attempt): ")
        need(password and "\n" not in password and "\r" not in password
             and len(password.encode()) <= 1024,"invalid sudo input")
        secret = bytearray(password.encode()+b"\n")
        del password
        try:
            need(os.write(process.stdin.fileno(),secret) == len(secret),"short sudo input")
        finally:
            secret[:] = b"\0"*len(secret)
        def guard():
            target["check"]()
            need(process.poll() is None,"SSH session ended")
            # Wrong password/second prompt or unexpected diagnostics: never retry.
            need(not select.select([process.stderr],[],[],0)[0],"SSH/sudo diagnostic or disconnect")
        yield PipeFrames(process.stdout.fileno(),process.stdin.fileno()),guard,process
    finally:
        # Closing stdin first lets the VM supervisor observe disconnect.
        try:
            process.stdin.close()
        finally:
            try:
                transport._stop_local(process)
            finally:
                process.stdout.close()
                process.stderr.close()


def _require_phase(scope, phase):
    need(phase in PHASES, "unknown requested phase")
    if phase not in ("preflight","review"):
        writer.require_live_round(scope)


def run(root,config,config_sha,source_check,read,directory,*,vm,phase):
    uid = os.geteuid()
    round_dir, receipts = root/"round",root/"receipts"
    directory(round_dir,uid)
    directory(receipts,uid)
    scope = Scope(**_plain(read(round_dir/"scope.json",uid,8192)))
    need(scope.sha256 == config["scopeSha256"],"scope outside independently reviewed entry config")
    candidates = {r:read(round_dir/("candidate-"+r+".conf"),uid,128*1024) for r in ("api","web")}
    need({r:digest(v) for r,v in candidates.items()} == config["candidateSha256"],"candidate bytes drift")
    protection = read_protection(scope) if vm else read(round_dir/"protection.json",uid,2*1024*1024)
    derive_protection(scope,protection)
    verifier,signer = trust(root,config,read,vm=vm)
    deadline = time.monotonic()+MAX_SESSION
    roots = _roots(receipts,scope)
    def budget():
        need(time.monotonic() < deadline,"session hard budget elapsed")
    if vm:
        channel = PipeFrames(0,1)
        # Root proves sudo has finished reading its password before Mac sends
        # any application frame. The signed nonce binds the one SSH session.
        vm_nonce = secrets.token_hex(12)
        ready = {"kind":"session-ready","configSha256":config_sha,
                 "scopeSha256":scope.sha256,"vmNonce":vm_nonce}
        channel.write(_signed_frame(ready,signer(canonical(ready))),deadline,check=budget)
        statement = _verified_frame(channel.read(deadline,check=budget),verifier,"mac",receipt=False)["statement"]
        phase,nonce = statement.get("phase"),statement.get("sessionNonce")
        need(phase in PHASES and _hex(nonce,24),"unknown requested phase")
        common = {"configSha256":config_sha,"scopeSha256":scope.sha256,"phase":phase,
                  "sessionNonce":nonce,"vmNonce":vm_nonce}
        need(statement == dict(common,kind="request",payload={}),"session request differs")
        _require_phase(scope,phase)
        wire = Wire(channel,verifier,signer,common,deadline,budget,"vm",scope=scope)
        _vm_hello(wire)
        _serve_vm(phase,scope,protection,candidates,roots,wire,config)
        need(wire.receive("session-finish") == {"received":True},"final receipt not acknowledged")
        channel.check_idle()
    else:
        _require_phase(scope,phase)
        with transport._profile() as target:
            _same_host_key(target["fingerprint"],config)
            need(target["host"] == config["targetHost"],"SSH target differs from independent config")
            env = transport._environment(target["home"])
            with transport._agent_identity(target,env) as identity:
                with _ssh(target,env,identity) as (channel,peer_check,process):
                    def guard():
                        budget()
                        peer_check()
                    ready = _verified_frame(channel.read(deadline,check=guard),verifier,"vm",
                                            receipt=False)["statement"]
                    vm_nonce = ready.get("vmNonce")
                    need(_hex(vm_nonce,24) and ready == {"kind":"session-ready",
                        "configSha256":config_sha,"scopeSha256":scope.sha256,"vmNonce":vm_nonce},
                        "VM sudo/source readiness differs")
                    common = {"configSha256":config_sha,"scopeSha256":scope.sha256,"phase":phase,
                              "sessionNonce":secrets.token_hex(12),"vmNonce":vm_nonce}
                    wire = Wire(channel,verifier,signer,common,deadline,guard,"mac",scope=scope)
                    wire.send("request",{})
                    _mac_hello(wire)
                    result = _serve_mac(phase,scope,protection,roots,wire,config,receipts)
                    wire.send("session-finish",{"received":True})
                    # Exact signed result plus actual SSH exit; no premature success.
                    need(process.wait(timeout=max(1,min(30,wire.deadline-time.monotonic()))) == 0
                         and process.stdout.read(1) == b"" and process.stderr.read(1) == b"",
                         "SSH final exit or trailing data differs")
                    target["check"]()
                    source_check()
                    print(canonical(result).decode("ascii"),end="",flush=True)
