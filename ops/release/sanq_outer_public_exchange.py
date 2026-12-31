"""R4-P4-C one-shot signed public-probe exchange.

The two peers use the already defined VM-witness and Mac-operator signing
roles. This module does not select, provision or load private keys, open SSH,
grant sudo, or authorize a live operation. A reviewed launcher must bind
the existing trust pins, fixed SSH peer and owned pipe lifetimes.
"""
import base64
import datetime as dt
import json
import os
from pathlib import Path
import select
import secrets
import stat
import time

from sanq_outer_perimeter import Journal, Scope, canonical, digest, need, PerimeterRejected, _utc
from sanq_outer_live_authority import BoundGrant, SignedOriginal, recheck_grant, _hex, HEX64
from sanq_outer_tagged_http import MAX_PUBLIC, PROBE_SECONDS, _challenge, collect_public, validate_public

MAX_FRAME = 65536


def _frame(raw):
    need(type(raw) is bytes and 0 < len(raw) <= MAX_FRAME, "public frame outside bound")
    try:
        value = json.loads(raw, parse_constant=lambda _: need(False, "nonfinite public value"))
        need(type(value) is dict and canonical(value) == raw,
             "noncanonical public frame")
        return value
    except (ValueError, TypeError, UnicodeError, RecursionError) as exc:
        raise PerimeterRejected("invalid public frame") from exc


def _b64(raw):
    return base64.b64encode(raw).decode("ascii")


def _unb64(value, limit):
    need(type(value) is str and 0 < len(value) <= 4 * ((limit + 2) // 3),
         "invalid public frame member size")
    try:
        raw = base64.b64decode(value, validate=True)
    except (ValueError, UnicodeError) as exc:
        raise PerimeterRejected("invalid public frame member") from exc
    need(0 < len(raw) <= limit and _b64(raw) == value, "noncanonical public frame member")
    return raw


class PipeFrames:
    """Bounded single frame reads/writes on the already established pipe pair.

    Does not own the descriptors. Caller closes/terminates its authenticated
    transport on error; this object itself cannot reconnect or retry a failure.
    """
    def __init__(self, read_fd, write_fd):
        need(type(read_fd) is int and type(write_fd) is int and read_fd != write_fd
             and min(read_fd, write_fd) >= 0, "invalid public pipe descriptors")
        for fd in (read_fd, write_fd):
            mode = os.fstat(fd).st_mode
            need(stat.S_ISFIFO(mode) or stat.S_ISSOCK(mode), "public exchange requires a pipe")
        self.read_fd, self.write_fd = read_fd, write_fd
        self.failed = False

    def _io(self, fd, deadline, raw=None, check=None):
        need(not self.failed, "public transport already failed")
        writing = raw is not None
        if writing:
            _frame(raw)
        previous = os.get_blocking(fd)
        try:
            os.set_blocking(fd, False)
            data = bytearray()
            offset = 0
            while True:
                if check is not None:
                    check()
                remaining = deadline - time.monotonic()
                need(remaining > 0, "public transport deadline exceeded")
                reads, writes, _ = select.select([] if writing else [fd],
                                                  [fd] if writing else [], [], min(1, remaining))
                need(time.monotonic() < deadline, "public transport deadline exceeded")
                if not reads and not writes:
                    continue
                try:
                    if writing:
                        count = os.write(fd, raw[offset:offset + 4096])
                        need(count > 0, "public transport short write")
                        offset += count
                        if offset == len(raw):
                            return None
                    else:
                        chunk = os.read(fd, min(4096, MAX_FRAME + 1 - len(data)))
                        need(bool(chunk), "public transport disconnected")
                        data.extend(chunk)
                        need(len(data) <= MAX_FRAME, "public transport frame too large")
                        if b"\n" in data:
                            need(data.count(b"\n") == 1 and data.endswith(b"\n"),
                                 "unexpected extra public frame")
                            result = bytes(data)
                            _frame(result)
                            return result
                except BlockingIOError:
                    continue
        except BaseException:
            self.failed = True
            raise
        finally:
            os.set_blocking(fd, previous)

    def read(self, deadline, check=None):
        return self._io(self.read_fd, deadline, check=check)

    def write(self, raw, deadline, check=None):
        self._io(self.write_fd, deadline, raw, check=check)

    def check_idle(self):
        # During Mac probes, VM sends no further frame. Readability means
        # disconnection or unsolicited data: stop before another request.
        need(not self.failed and not select.select([self.read_fd], [], [], 0)[0],
             "public transport disconnected or unexpected frame")


def _grant_binding(grant):
    need(type(grant) is BoundGrant, "public exchange has no bound grant")
    return {"scopeSha256": grant.scope_sha256, "grantNonce": grant.nonce,
            "action": grant.action, "approvalSha256": grant.approval_sha256,
            "macIntentSha256": grant.mac_intent_sha256, "vmWitnessSha256": grant.vm_witness_sha256,
            "canExecute": False, "restoreProven": False}


def _check_challenge(grant, challenge):
    _challenge(challenge)
    need(challenge["scopeSha256"] == grant.scope_sha256
         and challenge["grantNonce"] == grant.nonce
         and challenge["action"] == grant.action, "public challenge outside grant")


def _signed_frame(statement, signature, receipt=None):
    signed = SignedOriginal(canonical(statement), signature)
    row = {"statement": statement, "signature": _b64(signed.signature)}
    if receipt is not None:
        row["receipt"] = _b64(receipt)
    raw = canonical(row)
    _frame(raw)
    return raw


def _verified_frame(raw, verifier, role, *, receipt):
    row = _frame(raw)
    need(set(row) == ({"statement","signature","receipt"} if receipt else
                     {"statement","signature"}) and type(row["statement"]) is dict,
         "wrong public exchange frame")
    signed = SignedOriginal(canonical(row["statement"]), _unb64(row["signature"], 8192))
    need(verifier.verify(role, signed.raw, signed.signature) is None,
         "public signature verifier must raise")
    return row


def _utc_now():
    return dt.datetime.now(dt.timezone.utc)


def consume_mac_intent(scope, ssh_pin, private_root, sign_mac, verifier, check_peer):
    """One exact consumed original per protected round, before VM witness.

    The admitted Mac launcher must supply an independent SSH identity check and
    previously pinned signing configuration. It is not an SSH/key setup API.
    """
    need(type(scope) is Scope and callable(check_peer) and callable(sign_mac),
         "unbound Mac intent producer")
    _hex(ssh_pin, HEX64, "SSH pin")
    check_peer()
    now = _utc_now()
    end = min(_utc(scope.window_end_utc), now + dt.timedelta(minutes=30))
    need(_utc(scope.window_start_utc) <= now < end, "Mac intent outside window")
    row = {"kind": "sanq-r4-mac-consumed-intent", "scopeSha256": scope.sha256,
           "nonce": secrets.token_hex(12), "sourceSha": scope.source_sha,
           "retentionId": scope.retention_id, "protectionSha256": scope.protection_sha256,
           "sshHostKeySha256": ssh_pin, "createdUtc": now.isoformat().replace("+00:00","Z"),
           "expiresUtc": end.isoformat().replace("+00:00","Z"),
           "startAuthorized": False, "canExecute": False}
    root = Path(private_root) / ("mac-intent-" + scope.round_id)
    with Journal(root, create=True) as journal:
        journal.append("intent.json", row)
        raw = canonical(row)
        signed = SignedOriginal(raw, sign_mac(raw))
        need(verifier.verify("mac", raw, signed.signature) is None, "Mac intent signer differs")
        check_peer()
        need(_utc_now() < end and journal.read("intent.json") == row,
             "Mac consumed intent expired or changed")
        # Detached public signature, not a private key.
        journal.append("signature.json", {"originalSha256": digest(raw),
                       "signatureSha256": digest(signed.signature),
                       "signature": _b64(signed.signature)})
        return signed


def _until(grant, deadline):
    now = _utc_now()
    return min(_utc(grant.expires_utc),
               now + dt.timedelta(seconds=max(0, deadline - time.monotonic())))


def _check_time(scope, grant, deadline, guard):
    guard()
    recheck_grant(scope, grant, grant.action)
    need(time.monotonic() < deadline, "public exchange deadline exceeded")


class VMExchange:
    """VM sends exactly one signed challenge, accepts only the bound Mac reply."""
    def __init__(self, scope, grant, channel, verifier, sign_vm, guard):
        need(type(channel) is PipeFrames and callable(sign_vm) and callable(guard),
             "unbound public exchange channel")
        _grant_binding(grant)
        self.scope, self.grant, self.channel = scope, grant, channel
        self.verifier, self.sign_vm, self.guard = verifier, sign_vm, guard
        self.used = False

    def __call__(self, challenge, *, timeout):
        need(not self.used and type(timeout) is int and 0 < timeout <= PROBE_SECONDS,
             "public exchange already consumed or invalid timeout")
        self.used = True
        try:
            deadline = time.monotonic() + timeout
            _check_time(self.scope, self.grant, deadline, self.guard)
            _check_challenge(self.grant, challenge)
            statement = dict(_grant_binding(self.grant), kind="sanq-r4-vm-public-challenge",
                             challenge=challenge,
                             expiresUtc=_until(self.grant, deadline).isoformat().replace("+00:00","Z"))
            raw = canonical(statement)
            sig = self.sign_vm(raw)
            need(self.verifier.verify("vm", raw, sig) is None, "VM challenge signer differs")
            _check_time(self.scope, self.grant, deadline, self.guard)
            def check():
                _check_time(self.scope, self.grant, deadline, self.guard)
            self.channel.write(_signed_frame(statement, sig), deadline, check=check)
            reply = _verified_frame(self.channel.read(deadline, check=check),
                                    self.verifier, "mac", receipt=True)
            receipt = _unb64(reply["receipt"], MAX_PUBLIC)
            need(reply["statement"] == dict(_grant_binding(self.grant),
                     kind="sanq-r4-mac-public-response", challengeSha256=digest(raw),
                     publicReceiptSha256=digest(receipt)), "Mac public response binding differs")
            validate_public(receipt, challenge)
            need(_utc_now() < _utc(statement["expiresUtc"]), "signed public challenge expired")
            _check_time(self.scope, self.grant, deadline, self.guard)
            return receipt
        except BaseException:
            self.channel.failed = True
            raise


class MacPeer:
    """Verify the VM challenge and consume the approved grant before any probe.

    The launcher supplies an already authenticated grant, original peer/trust
    check and a Mac-only signer. No private key is exported in either frame.
    """
    def __init__(self, scope, grant, channel, verifier, sign_mac, guard, private_root):
        need(type(channel) is PipeFrames and callable(sign_mac) and callable(guard),
             "unbound Mac public peer")
        _grant_binding(grant)
        self.scope, self.grant, self.channel = scope, grant, channel
        self.verifier, self.sign_mac, self.guard = verifier, sign_mac, guard
        self.root = Path(private_root) / ("public-" + scope.round_id + "-" + grant.nonce)
        self.used = False

    def serve(self, *, timeout, wait_timeout=None):
        need(not self.used and type(timeout) is int and 0 < timeout <= PROBE_SECONDS,
             "Mac public peer already consumed or invalid timeout")
        self.used = True
        try:
            wait = timeout if wait_timeout is None else wait_timeout
            need(type(wait) is int and timeout <= wait <= 1800, "invalid challenge wait budget")
            deadline = time.monotonic() + wait
            _check_time(self.scope, self.grant, deadline, self.guard)
            row = _verified_frame(self.channel.read(deadline, check=lambda: _check_time(
                self.scope, self.grant, deadline, self.guard)), self.verifier, "vm", receipt=False)
            statement = row["statement"]
            need(set(statement) == set(_grant_binding(self.grant)) | {"kind","challenge","expiresUtc"},
                 "VM public statement fields differ")
            challenge = statement["challenge"]
            _check_challenge(self.grant, challenge)
            need(statement == dict(_grant_binding(self.grant), kind="sanq-r4-vm-public-challenge",
                                   challenge=challenge, expiresUtc=statement["expiresUtc"]),
                 "VM public challenge binding differs")
            expires = _utc(statement["expiresUtc"])
            now = _utc_now()
            need(now < expires <= _utc(self.grant.expires_utc)
                 and (expires - now).total_seconds() <= PROBE_SECONDS,
                 "VM public challenge expired or oversized")
            deadline = min(deadline, time.monotonic() + timeout,
                           time.monotonic() + (expires - now).total_seconds())
            def check():
                _check_time(self.scope, self.grant, deadline, self.guard)
                self.channel.check_idle()
                need(_utc_now() < expires, "signed public challenge expired")
            check()
            challenge_sha = digest(canonical(statement))
            intent = dict(_grant_binding(self.grant), kind="sanq-r4-mac-public-consumed",
                          challengeSha256=challenge_sha)
            with Journal(self.root, create=True) as journal:
                journal.append("intent.json", intent)
            receipt = collect_public(challenge, check)
            validate_public(receipt, challenge)
            check()
            reply = dict(_grant_binding(self.grant), kind="sanq-r4-mac-public-response",
                         challengeSha256=challenge_sha, publicReceiptSha256=digest(receipt))
            sig = self.sign_mac(canonical(reply))
            need(self.verifier.verify("mac", canonical(reply), sig) is None,
                 "Mac public signer differs")
            check()
            with Journal(self.root) as journal:
                need(journal.names() == {"intent.json"} and journal.read("intent.json") == intent,
                     "Mac public intent changed")
                journal.append("response.json", reply)
            self.channel.write(_signed_frame(reply, sig, receipt), deadline, check=check)
            _check_time(self.scope, self.grant, deadline, self.guard)
            return digest(receipt)
        except BaseException:
            self.channel.failed = True
            raise
