"""Optional public-signature verifier for R4-P3-B signed originals.

No trust roots are installed or provisioned here.  Production activation is
intentionally impossible until independently pinned root-owned allowed-signers
files are reviewed and the live write gate is separately authorized.

Mac private signing keys are NEVER read or transferred to the VM.
"""
import hashlib
import hmac
import os
from pathlib import Path
import re
import stat
import subprocess
import tempfile

from sanq_outer_perimeter import PerimeterRejected, need

TRUST_DIR = Path("/etc/sanq/perimeter-trust")
TRUST_PATHS = {
    "mac": TRUST_DIR / "mac-operator.allowed_signers",
    "approval": TRUST_DIR / "mac-operator.allowed_signers",
    "vm": TRUST_DIR / "vm-witness.allowed_signers",
}
TRUST_PRINCIPALS = {
    "mac": "sanq-r4-operator",
    "approval": "sanq-r4-operator",
    "vm": "sanq-r4-vm-witness",
}
NAMESPACE = "sanq-runtime-perimeter-r4-v1"
MAX_SIGNATURE = 8192


def _trusted_root_bytes(path, pinned_sha256):
    need(path in TRUST_PATHS.values()
         and type(pinned_sha256) is str
         and re.fullmatch(r"[0-9a-f]{64}", pinned_sha256),
         "unreviewed trust pin")
    for parent in (Path("/etc"), Path("/etc/sanq"), TRUST_DIR):
        entry = parent.lstat()
        need(stat.S_ISDIR(entry.st_mode) and entry.st_uid == 0
             and entry.st_gid == 0 and not stat.S_IMODE(entry.st_mode) & 0o022,
             "untrusted signer directory")
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC)
    try:
        before = os.fstat(fd)
        need(stat.S_ISREG(before.st_mode) and before.st_uid == 0
             and before.st_gid == 0 and before.st_nlink == 1
             and stat.S_IMODE(before.st_mode) == 0o600
             and 0 < before.st_size <= 4096, "untrusted allowed-signers file")
        chunks, remaining = [], before.st_size
        while remaining:
            piece = os.read(fd, remaining)
            need(piece, "short allowed-signers read")
            chunks.append(piece)
            remaining -= len(piece)
        after = os.fstat(fd)
        final = path.lstat()
        identity = lambda x: (x.st_dev, x.st_ino, x.st_uid, x.st_gid,
                              x.st_mode, x.st_nlink, x.st_size,
                              x.st_mtime_ns, x.st_ctime_ns)
        need(identity(before) == identity(after) == identity(final),
             "allowed-signers file changed during read")
        raw = b"".join(chunks)
        need(hmac.compare_digest(hashlib.sha256(raw).hexdigest(),
                                 pinned_sha256),
             "allowlisted public authority changed")
        return raw
    finally:
        os.close(fd)


class PinnedOpenSSHVerifier:
    """Uses trusted public keys only and verifies exact signed original bytes.

    Key SHA pins must be supplied by a separately authenticated, immutable
    configuration; they are not created from the file being verified.  The
    caller must not accept user-chosen pins as a production trust root.
    """

    def __init__(self, *, operator_allowed_signers_sha256,
                 vm_allowed_signers_sha256):
        need(type(operator_allowed_signers_sha256) is str and
             type(vm_allowed_signers_sha256) is str and
             re.fullmatch(r"[0-9a-f]{64}", operator_allowed_signers_sha256)
             and re.fullmatch(r"[0-9a-f]{64}", vm_allowed_signers_sha256)
             and operator_allowed_signers_sha256 != vm_allowed_signers_sha256,
             "operator and VM signing authorities must be distinct")
        self.pins = {"mac": operator_allowed_signers_sha256,
                     "approval": operator_allowed_signers_sha256,
                     "vm": vm_allowed_signers_sha256}

    def verify(self, role, raw, signature):
        _check_signature(role, raw, signature)
        need(os.geteuid() == 0, "root-only on-host signature verifier")
        trust_original = _trusted_root_bytes(TRUST_PATHS[role], self.pins[role])
        _verify_signature(role, raw, signature, trust_original, directory="/root")


def _check_signature(role, raw, signature):
    need(role in TRUST_PATHS and type(raw) is bytes
         and 0 < len(raw) <= 8192 and type(signature) is bytes
         and 0 < len(signature) <= MAX_SIGNATURE
         and signature.startswith(b"-----BEGIN SSH SIGNATURE-----\n")
         and signature.endswith(b"-----END SSH SIGNATURE-----\n"),
         "unreviewed detached signature")


def _verify_signature(role, raw, signature, trust_original, *, directory):
    with tempfile.TemporaryDirectory(prefix=".sanq-r4-verify-", dir=directory) as folder:
        signature_file = Path(folder) / "signature"
        pinned_copy = Path(folder) / "pinned-allowed-signers"
        # Never make ssh-keygen re-open a raceable trust-root path after
        # the original's identity and pinned hash have been validated.
        for path, payload in ((signature_file, signature),
                              (pinned_copy, trust_original)):
            fd = os.open(path,
                         os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
                         0o600)
            try:
                written = 0
                while written < len(payload):
                    n = os.write(fd, payload[written:])
                    need(n > 0, "short verifier input write")
                    written += n
                os.fsync(fd)
            finally:
                os.close(fd)
        argv = ["/usr/bin/ssh-keygen", "-Y", "verify", "-f", str(pinned_copy),
                "-I", TRUST_PRINCIPALS[role], "-n", NAMESPACE,
                "-s", str(signature_file)]
        try:
            result = subprocess.run(argv, input=raw, stdout=subprocess.PIPE,
                                    stderr=subprocess.PIPE, timeout=15,
                                    cwd="/", env={"LC_ALL": "C",
                                                 "PATH": "/usr/bin:/bin"},
                                    check=False)
        except (OSError, subprocess.TimeoutExpired) as error:
            raise PerimeterRejected("public signature verification unavailable") from error
        need(result.returncode == 0 and len(result.stdout) <= 4096
             and len(result.stderr) <= 4096,
             "independent signature verification failed")
    # Deliberately return None: signer verifier cannot mint boolean approvals.


class PinnedMacOpenSSHVerifier:
    """Same signer roles and namespace using independently pinned public bytes.

    The reviewed Mac launcher must obtain BOTH allowed-signers originals and
    their SHA pins independently of the SSH peer/frame. This constructor is
    not an enrollment or trust-on-first-use mechanism. No private keys.
    """
    def __init__(self, operator_original, vm_original, *,
                 operator_allowed_signers_sha256, vm_allowed_signers_sha256):
        pins = (operator_allowed_signers_sha256, vm_allowed_signers_sha256)
        need(all(type(pin) is str and re.fullmatch(r"[0-9a-f]{64}", pin)
                 for pin in pins) and pins[0] != pins[1],
             "operator and VM signing authorities must be distinct")
        for original, pin in zip((operator_original, vm_original), pins):
            need(type(original) is bytes and 0 < len(original) <= 4096
                 and hmac.compare_digest(hashlib.sha256(original).hexdigest(), pin),
                 "Mac public authority differs from independently pinned bytes")
        self.originals = {"mac": operator_original, "approval": operator_original,
                          "vm": vm_original}

    def verify(self, role, raw, signature):
        _check_signature(role, raw, signature)
        _verify_signature(role, raw, signature, self.originals[role], directory=None)
