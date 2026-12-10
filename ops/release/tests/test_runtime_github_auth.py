"""Offline VM PAT boundary and quota admission tests; no real credentials/network."""
from __future__ import annotations

import importlib.util
import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from urllib.error import HTTPError
from unittest.mock import patch

SOURCE = Path(__file__).resolve().parents[1] / "release_contract.py"
spec = importlib.util.spec_from_file_location("sanq_release_auth_fixture", SOURCE)
assert spec is not None and spec.loader is not None
release = importlib.util.module_from_spec(spec)
spec.loader.exec_module(release)

SHA = "b" * 40
PATH = f"/repos/{release.REPOSITORY}/commits/{SHA}"
# Deliberately synthetic, never usable for authentication.
PAT = "github_pat_" + "x" * 32


class CredentialFileTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.directory = Path(temp.name)
        self.directory.chmod(0o700)
        info = self.directory.stat()
        owner = patch.multiple(release, VM_PAT_OWNER_UID=info.st_uid, VM_PAT_OWNER_GID=info.st_gid)
        owner.start()
        self.addCleanup(owner.stop)
        self.path = self.directory / release.VM_PAT_FILENAME
        self.path.write_bytes((PAT + "\n").encode())
        self.path.chmod(0o600)

    def read(self):
        fd = os.open(self.directory, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            return release._read_vm_pat_from(fd)
        finally:
            os.close(fd)

    def test_private_single_file_and_newline(self):
        self.assertEqual(self.read(), PAT)
        self.path.write_bytes(PAT.encode())
        self.assertEqual(self.read(), PAT)

    def test_rejects_insecure_permissions_and_directory(self):
        for mode in (0o644, 0o400, 0o660):
            with self.subTest(mode=mode):
                self.path.chmod(mode)
                with self.assertRaises(release.ReleaseContractError):
                    self.read()
        self.path.chmod(0o600)
        self.directory.chmod(0o750)
        with self.assertRaises(release.ReleaseContractError):
            self.read()

    def test_rejects_wrong_owner(self):
        with patch.object(release, "VM_PAT_OWNER_UID", self.directory.stat().st_uid + 1):
            with self.assertRaises(release.ReleaseContractError):
                self.read()

    def test_rejects_symlink_hardlink_and_missing_file(self):
        alternate = self.directory / "alternate"
        self.path.rename(alternate)
        self.path.symlink_to(alternate)
        with self.assertRaises(OSError):
            self.read()
        self.path.unlink()
        os.link(alternate, self.path)
        with self.assertRaises(release.ReleaseContractError):
            self.read()
        self.path.unlink()
        with self.assertRaises(OSError):
            self.read()

    def test_rejects_fifo_without_blocking(self):
        self.path.unlink()
        os.mkfifo(self.path, 0o600)
        with self.assertRaises(release.ReleaseContractError):
            self.read()

    def test_rejects_malformed_or_oversized_credentials_without_echo(self):
        for raw in (b"", b"ghp_" + b"x" * 40, b"x" * 257,
                    PAT.encode() + b"\r\n", PAT.encode() + b"\n\n",
                    PAT.encode() + b" secret", b"\x00" + PAT.encode()):
            with self.subTest(size=len(raw)):
                self.path.write_bytes(raw)
                with self.assertRaises(release.ReleaseContractError) as error:
                    self.read()
                self.assertNotIn(PAT, str(error.exception))
                self.assertNotIn(" secret", str(error.exception))

    def test_fixed_ancestor_walk_rejects_symlink_without_opening_target(self):
        # Use real temporary FDs with only the initial / anchor substituted.
        root = self.directory / "root"
        root.mkdir(mode=0o700)
        etc = root / "etc"
        etc.mkdir(mode=0o755)
        private = etc / release.VM_PAT_DIRECTORY
        private.mkdir(mode=0o700)
        path = private / release.VM_PAT_FILENAME
        path.write_bytes(PAT.encode())
        path.chmod(0o600)
        real_open = os.open
        def anchored_open(name, flags, *args, **kwargs):
            return real_open(root if name == "/" else name, flags, *args, **kwargs)
        with patch.object(release, "_vm_api_context", return_value=True), \
             patch.object(release.os, "geteuid", return_value=0), \
             patch.object(release.os, "open", side_effect=anchored_open):
            self.assertEqual(release._read_vm_pat(), PAT)
            other = etc / "other"
            private.rename(other)
            private.symlink_to(other, target_is_directory=True)
            with self.assertRaisesRegex(release.ReleaseContractError, "missing or unreadable"):
                release._read_vm_pat()

    def test_replaced_file_is_not_accepted(self):
        real_read = os.read
        def change(fd, count):
            raw = real_read(fd, count)
            new = self.directory / "replacement"
            new.write_bytes(raw)
            new.chmod(0o600)
            new.replace(self.path)
            return raw
        with patch.object(release.os, "read", side_effect=change):
            with self.assertRaisesRegex(release.ReleaseContractError, "changed"):
                self.read()


class TransportTests(unittest.TestCase):
    def response(self, remaining="4500", limit="5000", resource="core"):
        result = io.BytesIO(json.dumps({"sha": SHA}).encode())
        result.headers = {"X-RateLimit-Limit": limit, "X-RateLimit-Remaining": remaining,
                          "X-RateLimit-Reset": "1796881126", "X-RateLimit-Resource": resource}
        return result

    def test_fixed_vm_context_only(self):
        with patch.object(release.sys, "platform", "linux"):
            for path in ("/opt/sanq/runtime/ops/release/release_contract.py",
                         f"/opt/sanq/install-bootstrap/{SHA}/ops/release/release_contract.py"):
                with patch.object(release, "__file__", path):
                    self.assertTrue(release._vm_api_context())
            for path in ("/tmp/ops/release/release_contract.py",
                         "/opt/sanq/install-bootstrap/not-a-sha/ops/release/release_contract.py"):
                with patch.object(release, "__file__", path):
                    self.assertFalse(release._vm_api_context())

    def test_fixed_context_requires_root(self):
        with patch.object(release, "_vm_api_context", return_value=True), \
             patch.object(release.os, "geteuid", return_value=1000), \
             patch.object(release.os, "open") as opened:
            with self.assertRaises(release.ReleaseContractError):
                release._read_vm_pat()
            opened.assert_not_called()

    def test_vm_read_ignores_explicit_and_inherited_token(self):
        with patch.object(release, "_vm_api_context", return_value=True), \
             patch.object(release, "_read_vm_pat", return_value=PAT) as read, \
             patch.dict(os.environ, {"GITHUB_TOKEN": "unreviewed-env"}), \
             patch.object(release, "build_opener") as factory:
            factory.return_value.open.return_value = self.response()
            self.assertEqual(release.github_json(PATH, token="unreviewed-argument"), {"sha": SHA})
            read.assert_called_once_with()
            request = factory.return_value.open.call_args.args[0]
            self.assertEqual(request.full_url, release.GITHUB_API + PATH)
            self.assertEqual(request.get_method(), "GET")
            self.assertEqual(request.get_header("Authorization"), "Bearer " + PAT)
            self.assertNotIn("Authorization", request.headers)
            self.assertEqual(factory.return_value.open.call_args.kwargs, {"timeout": 15})

    def test_missing_vm_credential_never_falls_back_or_calls_network(self):
        with patch.object(release, "_vm_api_context", return_value=True), \
             patch.object(release, "_read_vm_pat", side_effect=release.ReleaseContractError("missing")), \
             patch.dict(os.environ, {"GITHUB_TOKEN": "unreviewed-env"}), \
             patch.object(release, "build_opener") as factory, patch.object(release, "urlopen") as local:
            with self.assertRaisesRegex(release.ReleaseContractError, "missing"):
                release.github_json(PATH, token="unreviewed-argument")
            factory.assert_not_called()
            local.assert_not_called()

    def test_vm_post_and_other_repository_refused_before_credential_read(self):
        with patch.object(release, "_vm_api_context", return_value=True), \
             patch.object(release, "_read_vm_pat") as read:
            for path, payload in ((PATH, {"state": "success"}), ("/repos/other/repo/commits", None),
                                  (f"/repos/{release.REPOSITORY}/../other", None),
                                  (f"/repos/{release.REPOSITORY}/%2e%2e/other", None)):
                with self.assertRaises(release.ReleaseContractError):
                    release.github_json(path, payload=payload)
            read.assert_not_called()

    def test_vm_redirect_refused_without_request_details(self):
        with self.assertRaisesRegex(release.ReleaseContractError, "redirect refused"):
            release._RejectGitHubRedirect().redirect_request(None, None, 302, "", {}, "https://other.invalid")

    def test_local_review_and_explicit_ci_write_keep_existing_paths(self):
        with patch.object(release, "_vm_api_context", return_value=False), \
             patch.dict(os.environ, {"GITHUB_TOKEN": "local-fixture"}), \
             patch.object(release, "urlopen") as opened, patch.object(release, "_read_vm_pat") as read:
            opened.return_value = self.response()
            release.github_json(PATH)
            self.assertEqual(opened.call_args.args[0].get_header("Authorization"), "Bearer local-fixture")
            opened.return_value = self.response()
            release.github_json(PATH, token="ci-fixture", payload={"state": "success"})
            request = opened.call_args.args[0]
            self.assertEqual(request.get_method(), "POST")
            self.assertEqual(request.get_header("Authorization"), "Bearer ci-fixture")
            read.assert_not_called()

    def test_authenticated_quota_admission_and_no_future_authority(self):
        with patch.object(release, "_vm_api_context", return_value=True), \
             patch.object(release, "_read_vm_pat", return_value=PAT), \
             patch.object(release, "build_opener") as factory:
            for install, minimum in ((True, release.VM_INSTALL_MIN_REMAINING),
                                     (False, release.VM_RELEASE_MIN_REMAINING)):
                factory.return_value.open.return_value = self.response(remaining=str(minimum))
                report = release.require_vm_api_budget(SHA, installation=install)
                self.assertEqual(report["remaining"], minimum)
                self.assertEqual(report["minimumRemaining"], minimum)
                self.assertFalse(report["canExecute"])
                self.assertNotIn(PAT, json.dumps(report))

    def test_low_anonymous_malformed_and_missing_quota_block(self):
        with patch.object(release, "_vm_api_context", return_value=True), \
             patch.object(release, "_read_vm_pat", return_value=PAT), \
             patch.object(release, "build_opener") as factory:
            cases = (self.response("60", "60"), self.response("2999"),
                     self.response("bad"), self.response("4500", resource="search"),
                     self.response("5001"), self.response("4500"))
            del cases[-1].headers["X-RateLimit-Reset"]
            for response in cases:
                factory.return_value.open.return_value = response
                with self.assertRaises(release.ReleaseContractError):
                    release.require_vm_api_budget(SHA, installation=True)

    def test_expired_or_rate_limited_credentials_fail_without_retry_or_secret(self):
        with patch.object(release, "_vm_api_context", return_value=True), \
             patch.object(release, "_read_vm_pat", return_value=PAT), \
             patch.object(release, "build_opener") as factory:
            for code, message in ((401, "authentication rejected"), (403, "primary rate limit"),
                                  (429, "primary rate limit")):
                opened = factory.return_value.open
                opened.reset_mock()
                opened.side_effect = HTTPError(release.GITHUB_API + PATH, code, PAT,
                                               {"X-RateLimit-Remaining": "0"}, io.BytesIO(PAT.encode()))
                with self.assertRaisesRegex(release.ReleaseContractError, message) as error:
                    release.github_json(PATH)
                self.assertNotIn(PAT, str(error.exception))
                opened.assert_called_once()

    def test_local_model_budget_does_not_use_network(self):
        with patch.object(release, "_vm_api_context", return_value=False), \
             patch.object(release, "_github_response") as fetch:
            self.assertIsNone(release.require_vm_api_budget(SHA))
            fetch.assert_not_called()


if __name__ == "__main__":
    unittest.main()
