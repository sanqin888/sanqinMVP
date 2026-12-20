"""Offline guard tests only; never invoke a real Docker or systemd command."""
import os
from pathlib import Path
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import r6e5_writer_freeze_lab as lab


def environment():
    return {**lab.HOST_IDENTITY, "GITHUB_REF": "refs/pull/3134/merge", "GITHUB_SHA": "a" * 40,
            "GITHUB_RUN_ID": "1", "GITHUB_RUN_ATTEMPT": "1",
            "GITHUB_WORKSPACE": "/home/runner/work/sanqinMVP/sanqinMVP"}


class WriterLabGuards(unittest.TestCase):
    def test_wrong_runner_identity_ref_event_or_workflow_rejected(self):
        for key, value in (("RUNNER_ENVIRONMENT", "self-hosted"), ("GITHUB_REPOSITORY", "other/repo"),
                           ("GITHUB_EVENT_NAME", "pull_request_target"), ("GITHUB_BASE_REF", "main"),
                           ("GITHUB_WORKFLOW", "ci"), ("GITHUB_REF", "refs/heads/dev"), ("GITHUB_SHA", "bad")):
            with self.subTest(key=key), patch.dict(os.environ, {**environment(), key: value}, clear=True), \
                    patch.object(lab, "command") as command, self.assertRaises(RuntimeError):
                lab.guard_identity()
            command.assert_not_called()

    def test_credentials_or_alternative_docker_endpoint_rejected_before_any_command(self):
        for key in lab.FORBIDDEN_ENV:
            with self.subTest(key=key), patch.dict(os.environ, {**environment(), key: "fixture"}, clear=True), \
                    patch.object(lab, "command") as command, self.assertRaisesRegex(RuntimeError, "forbidden"):
                lab.guard_identity()
            command.assert_not_called()

    def test_guard_refuses_existing_sanq_host_before_manager_or_docker(self):
        flags = SimpleNamespace(isolated=True, no_site=True, dont_write_bytecode=True)
        with patch.object(lab, "sys", SimpleNamespace(flags=flags)), \
                patch.object(lab.os, "getuid", return_value=0), patch.object(lab.os, "geteuid", return_value=0), \
                patch.object(lab.os, "getgid", return_value=0), patch.object(lab.os, "getegid", return_value=0), \
                patch.object(lab, "absent", return_value=False), patch.object(lab, "command") as command, \
                self.assertRaisesRegex(RuntimeError, "existing SanQ host"):
            lab.guard_host()
        command.assert_not_called()

    def test_writes_are_fixed_synthetic_files_only(self):
        for path in (Path("/opt/sanq/runtime/.env"), lab.ROOT / "arbitrary", lab.UNIT_ROOT / "docker.service",
                     lab.GATE_DROPIN.parent / "other.conf"):
            with self.subTest(path=path), patch.object(lab.os, "open") as opened, \
                    self.assertRaisesRegex(RuntimeError, "unreviewed lab file"):
                lab.write_new(path, b"fixture")
            opened.assert_not_called()

    def test_unreviewed_manager_units_cannot_be_observed(self):
        with patch.object(lab, "command") as command, self.assertRaisesRegex(RuntimeError, "unreviewed manager unit"):
            lab.show("docker.service", "LoadState")
        command.assert_not_called()

    def test_mutation_scope_never_accepts_database_foreign_id_or_unreviewed_command(self):
        instance = object.__new__(lab.Experiment)
        instance.intent, instance.writers, instance.identity = b"intent", b"writers", "f" * 64
        instance.ids = dict(zip(lab.ROLES, ("a" * 64, "b" * 64, "c" * 64, "d" * 64)))
        exact = lambda intent, raw, identity, role, action: [*lab.DOCKER, "update", "--restart=no", instance.ids[role]]
        instance.i = SimpleNamespace(PROJECT_PS=(*lab.DOCKER, "ps"), _saved_writer_args=exact)
        for role, identifier, suffix in (("db", instance.ids["db"], ["update", "--restart=no"]),
                                        ("api", "e" * 64, ["update", "--restart=no"]),
                                        ("api", instance.ids["api"], ["start"])):
            with self.subTest(role=role, suffix=suffix), patch.object(instance, "check", create=True) as check, \
                    self.assertRaisesRegex(RuntimeError, "unreviewed writer target"):
                instance.command_in_scope([*lab.DOCKER, *suffix, identifier],
                                          (instance.intent, instance.writers, instance.identity, role, "disable-restart"))
            check.assert_not_called()
        with self.assertRaisesRegex(RuntimeError, "unreviewed lab observation"):
            instance.command_in_scope([*lab.DOCKER, "inspect", "--type", "container", "--format", "{{json .}}", "e" * 64], None)


if __name__ == "__main__":
    unittest.main()
