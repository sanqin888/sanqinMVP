"""Pinned OpenSSH verifier contract tests; no real SSH invocation or production keys."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_outer_perimeter as outer
import sanq_outer_live_signatures as signatures

SYNTHETIC_SIGNATURE = (
    b"-----BEGIN SSH SIGNATURE-----\n"
    b"U1NIU0lHAAAAAQ==\n"
    b"-----END SSH SIGNATURE-----\n"
)


class SignedPublicRootsTests(unittest.TestCase):
    def setUp(self):
        self.verifier = signatures.PinnedOpenSSHVerifier(
            operator_allowed_signers_sha256="a"*64,
            vm_allowed_signers_sha256="b"*64)

    def test_real_verifier_uses_fixed_absolute_command_and_role_principal(self):
        real_tempdir = tempfile.TemporaryDirectory
        with real_tempdir() as root:
            for role in ("mac", "vm", "approval"):
                with self.subTest(role=role), \
                     patch.object(signatures, "_trusted_root_bytes",
                                  return_value=b"root-owned trusted test file") as trust, \
                     patch.object(signatures.os, "geteuid", return_value=0), \
                     patch.object(signatures.tempfile, "TemporaryDirectory",
                                  side_effect=lambda **kwargs: real_tempdir(dir=root)), \
                     patch.object(signatures.subprocess, "run",
                                  return_value=subprocess.CompletedProcess(
                                      args=[], returncode=0,
                                      stdout=b"Good signature\n", stderr=b"")) as command:
                    self.assertIsNone(self.verifier.verify(
                        role, b"synthetic original\n", SYNTHETIC_SIGNATURE))
                    trust.assert_called_once_with(
                        signatures.TRUST_PATHS[role], self.verifier.pins[role])
                    args, kwargs = command.call_args
                    self.assertEqual(args[0][:3],
                                     ["/usr/bin/ssh-keygen", "-Y", "verify"])
                    self.assertEqual(args[0][args[0].index("-I") + 1],
                                     signatures.TRUST_PRINCIPALS[role])
                    self.assertEqual(args[0][args[0].index("-n") + 1],
                                     signatures.NAMESPACE)
                    self.assertEqual(kwargs["input"], b"synthetic original\n")
                    self.assertEqual(kwargs["timeout"], 15)

    def test_verification_failure_is_fail_closed(self):
        with tempfile.TemporaryDirectory() as root:
            real_tempdir = tempfile.TemporaryDirectory
            with patch.object(signatures, "_trusted_root_bytes", return_value=b"test"), \
                 patch.object(signatures.os, "geteuid", return_value=0), \
                 patch.object(signatures.tempfile, "TemporaryDirectory",
                              side_effect=lambda **kwargs: real_tempdir(dir=root)), \
                 patch.object(signatures.subprocess, "run",
                              return_value=subprocess.CompletedProcess(
                                  args=[], returncode=255, stdout=b"", stderr=b"failure")):
                with self.assertRaisesRegex(outer.PerimeterRejected, "verification failed"):
                    self.verifier.verify("mac", b"payload\n", SYNTHETIC_SIGNATURE)

    def test_no_user_chosen_public_key_root_or_shared_key_accepted(self):
        with self.assertRaisesRegex(outer.PerimeterRejected, "distinct"):
            signatures.PinnedOpenSSHVerifier(
                operator_allowed_signers_sha256="a"*64,
                vm_allowed_signers_sha256="a"*64)
        for bad in (b"not-a-signature", b"", b"-----BEGIN SSH SIGNATURE-----\n"):
            with self.subTest(bad=bad), self.assertRaises(outer.PerimeterRejected):
                self.verifier.verify("approval", b"payload\n", bad)
        with self.assertRaises(outer.PerimeterRejected):
            self.verifier.verify("outsider", b"payload\n", SYNTHETIC_SIGNATURE)


if __name__ == "__main__":
    unittest.main()
