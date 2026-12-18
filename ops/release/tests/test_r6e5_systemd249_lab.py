"""Offline safety checks for the disposable real-manager experiment."""
import os
from pathlib import Path
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import r6e5_systemd249_lab as lab


def environment():
    return {"GITHUB_ACTIONS": "true", "RUNNER_ENVIRONMENT": "github-hosted",
            "GITHUB_REPOSITORY": "sanqin888/sanqinMVP", "GITHUB_WORKFLOW": lab.WORKFLOW,
            "GITHUB_EVENT_NAME": "pull_request", "GITHUB_BASE_REF": "dev",
            "GITHUB_REF": "refs/pull/3129/merge", "GITHUB_SHA": "a" * 40,
            "GITHUB_RUN_ID": "1", "GITHUB_RUN_ATTEMPT": "1"}


class LabGuardTests(unittest.TestCase):
    def test_wrong_runner_repo_event_or_ref_refused_before_host_commands(self):
        for key, value in (("RUNNER_ENVIRONMENT", "self-hosted"), ("GITHUB_REPOSITORY", "other/repo"),
                           ("GITHUB_EVENT_NAME", "pull_request_target"), ("GITHUB_BASE_REF", "main"),
                           ("GITHUB_REF", "refs/heads/dev"), ("GITHUB_SHA", "bad")):
            with self.subTest(key=key), patch.dict(os.environ, {**environment(), key: value}, clear=True), \
                 patch.object(lab, "command") as command, self.assertRaises(RuntimeError):
                lab.guard()
            command.assert_not_called()

    def test_production_path_or_credential_presence_blocks_before_manager_commands(self):
        flags = SimpleNamespace(isolated=True, no_site=True, dont_write_bytecode=True)
        with patch.object(lab, "sys", SimpleNamespace(flags=flags)), \
             patch.object(lab.os, "getuid", return_value=0), patch.object(lab.os, "geteuid", return_value=0), \
             patch.object(lab.os, "getgid", return_value=0), patch.object(lab.os, "getegid", return_value=0), \
             patch.object(lab, "command") as command:
            with patch.dict(os.environ, {**environment(), "AWS_SESSION_TOKEN": "fixture"}, clear=True), \
                 self.assertRaisesRegex(RuntimeError, "credentials forbidden"):
                lab.guard()
            with patch.dict(os.environ, environment(), clear=True), patch.object(lab, "absent", return_value=False), \
                 self.assertRaisesRegex(RuntimeError, "existing SanQ host"):
                lab.guard()
        command.assert_not_called()

    def test_writes_are_exact_synthetic_files_not_arbitrary_systemd_paths(self):
        for path in (lab.ROOT / "docker.service", lab.ROOT / "sanq-backup.service",
                     lab.ROOT / (lab.RUNNING + ".d") / "arbitrary.conf",
                     Path("/etc/systemd/system") / lab.RUNNING):
            with self.subTest(path=path), patch.object(lab.os, "open") as opened, \
                 self.assertRaisesRegex(RuntimeError, "unreviewed lab file"):
                lab.write_new(path, b"fixture")
            opened.assert_not_called()

    def test_property_parser_rejects_unknown_duplicate_or_unframed_keys(self):
        for raw in ("ExecStart=one\nExecStart=two\n", "Unknown=one\n", "ExecStart\n"):
            with self.subTest(raw=raw), self.assertRaises(RuntimeError):
                lab.properties(raw, ("ExecStart",))
        self.assertEqual(lab.properties("ExecStart=value\n", ("ExecStart",)), {"ExecStart": "value"})


if __name__ == "__main__":
    unittest.main()
