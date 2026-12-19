"""Supervised owned writer-stage binding; modeled manager, real private records and locks."""
import copy
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import install_minimal_executor as installer
import test_installation_saved_writers as saved
from release_contract import ReleaseContractError


def provision_bound_sources(test, materials, source):
    """Real inert source files; loaded-interpreter metadata is modeled separately."""
    root = materials.anchor / "install-bootstrap" / source
    for path in installer.BOOTSTRAP_IMPORTS:
        target = root / path
        target.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        target.write_bytes(materials.case.sources[path])
        target.chmod(0o600)
    for directory in (root.parent, root, root / "ops", root / "ops/release", root / "ops/runtime"):
        directory.chmod(0o700)
    invocation = patch.object(installer, "_bootstrap_invocation", side_effect=lambda sha: sha)
    invocation.start()
    test.addCleanup(invocation.stop)
    return root


class SupervisedWriterStageTests(unittest.TestCase):
    def setUp(self):
        self.saved = saved.InstallationSavedWritersTests()
        self.saved.setUp()
        self.addCleanup(self.saved.doCleanups)
        self.base = self.saved.base
        self.materials = self.saved.materials
        self.source = "b" * 40
        self.bootstrap = provision_bound_sources(self, self.materials, self.source)
        self.context = {"sourceSha": self.source, "retentionId": self.materials.identity,
            "unit": installer.INSTALL_TASK_PREFIX + self.materials.identity + ".service",
            "invocationId": "e" * 32, "role": "run", "managerContextObserved": True,
            "installationComplete": False, "canExecute": False}
        self.calls = 0

    def manager(self, source, retention, role, **kwargs):
        self.base.assert_locks_held()
        self.assertEqual((source, retention, role), (self.source, self.materials.identity, "run"))
        self.calls += 1
        return dict(self.context)

    def observe(self):
        def stage(retention, *, fetch):
            return installer._save_supervised_installation_writers(retention, self.source, fetch=fetch)
        with patch.object(installer, "_load_installation_deny_gates", side_effect=stage), \
             patch.object(installer, "_installation_task_context", side_effect=self.manager):
            return self.base.observe()

    def target(self):
        return self.base.intent_path().with_name(installer.INSTALL_TASK_ORIGINALS_FILE)

    def test_supervised_stage_binds_originals_without_freezing_or_installing(self):
        before = copy.deepcopy(self.base.combined.docker.containers)
        result = self.observe()
        self.assertGreater(self.calls, 2)
        intent, writers, identity = self.saved.originals()
        association = self.target().read_bytes()
        self.assertTrue(installer._installation_task_originals_match(
            association, self.context, intent, writers, identity)["originalRecordsMatched"])
        facts = result["installationIntent"]
        self.assertEqual(facts["taskHandoff"]["taskOriginalsSha256"], installer._hash(association))
        self.assertFalse(facts["writersFrozen"])
        self.assertFalse(facts["taskHandoff"]["canExecute"])
        self.assertEqual(before, self.base.combined.docker.containers)

    def test_failed_owned_gate_recheck_reports_intent_marker_only_on_manual_stop_post(self):
        before = copy.deepcopy(self.base.combined.docker.containers)
        reload_manager = self.base.reload_manager
        def drift(**kwargs):
            reload_manager(**kwargs)
            self.base.manager.rows["docker.service"]["ExecStartPost"] = "{ path=/unreviewed ; }"
        with patch.object(self.base, "reload_manager", side_effect=drift), self.assertRaises(ReleaseContractError):
            self.observe()
        intent = self.base.intent_path()
        self.assertEqual({path.name for path in intent.parent.iterdir()}, {"intent.json"})
        self.assertTrue(self.base.marker.exists())
        self.assertEqual(len(self.base.reloads), 1)
        gates = installer._temporary_gate_files()
        original = intent.read_bytes(), self.base.marker.read_bytes()
        failures = []
        def emit(state, event, reason):
            if state is not None and event == "BLOCKED":
                failures.append((state["role"], state["current"], reason))
        context = {**self.context, "role": "cleanup", "admissionMode": installer.MANUAL_SNAPSHOT_METHOD}
        environment = {"SERVICE_RESULT": "exit-code", "EXIT_CODE": "exited", "EXIT_STATUS": "1"}
        with patch.dict(installer.os.environ, environment), \
             patch.object(installer, "_installation_task_context", return_value=context), \
             patch.object(installer, "_installation_diagnostic_emit", side_effect=emit), \
             patch.object(installer, "_installation_writer_command") as writer, \
             patch.object(installer, "_installation_daemon_reload") as reload:
            rc = installer._installation_task_entry("cleanup", self.materials.identity, self.source,
                fetch=self.materials.case.fetch, manual=True)
        self.assertEqual(rc, 1)
        writer.assert_not_called()
        reload.assert_not_called()
        self.assertEqual(failures, [("manual-cleanup", ("STOP_POST", "INTENT_MARKER_ONLY"), "CONTRACT_REJECTED")])
        self.assertEqual({path.name for path in intent.parent.iterdir()}, {"intent.json"})
        self.assertEqual(original, (intent.read_bytes(), self.base.marker.read_bytes()))
        self.assertEqual(gates, installer._temporary_gate_files())
        self.assertEqual(before, self.base.combined.docker.containers)

    def test_writers_are_durable_and_original_locks_held_before_association(self):
        write = installer._installation_task_handoff_write
        def checked(root, context, intent, writers, identity):
            self.base.assert_locks_held()
            self.assertEqual(self.saved.record_path().read_bytes(), writers)
            self.assertEqual(self.base.intent_path().read_bytes(), intent)
            return write(root, context, intent, writers, identity)
        with patch.object(installer, "_installation_task_handoff_write", side_effect=checked):
            self.observe()

    def test_record_exists_before_freeze_continuation_can_run(self):
        original = installer._write_installation_intent_locked
        reached = []
        def freeze(*args):
            self.base.assert_locks_held()
            self.assertTrue(self.target().is_file())
            reached.append(True)
            raise RuntimeError("stop before modeled freeze")
        def wrapped(*args, **kwargs):
            kwargs["freeze_writers"] = freeze
            return original(*args, **kwargs)
        with patch.object(installer, "_write_installation_intent_locked", side_effect=wrapped), \
             self.assertRaisesRegex(RuntimeError, "modeled freeze"):
            self.observe()
        self.assertEqual(reached, [True])

    def test_api_quota_failure_precedes_intent_and_fence(self):
        before = copy.deepcopy(self.base.combined.docker.containers)
        with patch.object(installer.release, "require_vm_api_budget",
                          side_effect=ReleaseContractError("quota exhausted")) as budget:
            with self.assertRaises(ReleaseContractError):
                self.observe()
        budget.assert_called_once_with(self.source, installation=True)
        self.assertFalse(self.base.marker.exists())
        self.assertFalse(self.base.reloads)
        self.assertEqual(before, self.base.combined.docker.containers)

    def test_manager_failure_precedes_marker_and_gate_writes(self):
        with patch.object(self, "manager", side_effect=ReleaseContractError("manager unavailable")), \
             self.assertRaises(ReleaseContractError):
            self.observe()
        self.assertFalse(self.base.marker.exists())
        self.assertFalse(self.base.reloads)

    def test_changed_generation_after_association_is_preserved_and_blocks_success(self):
        write = installer._installation_task_handoff_write
        def changed(*args):
            result = write(*args)
            self.context["invocationId"] = "f" * 32
            return result
        with patch.object(installer, "_installation_task_handoff_write", side_effect=changed), \
             self.assertRaises(ReleaseContractError):
            self.observe()
        self.assertEqual(json.loads(self.target().read_bytes())["invocationId"], "e" * 32)
        self.assertTrue(self.base.marker.exists())

    def test_sync_unknown_keeps_file_and_marker_without_replay(self):
        write = installer._installation_task_handoff_write
        def failed(*args):
            with patch.object(installer.os, "fsync", side_effect=OSError("modeled sync unknown")):
                return write(*args)
        with patch.object(installer, "_installation_task_handoff_write", side_effect=failed), \
             self.assertRaises(OSError):
            self.observe()
        self.assertTrue(self.target().exists())
        self.assertTrue(self.base.marker.exists())

    def test_unsupervised_writer_entry_never_queries_manager_or_creates_association(self):
        with patch.object(installer, "_installation_task_context", side_effect=AssertionError("manager query")):
            self.saved.observe()
        self.assertFalse(self.target().exists())

    def test_wrong_source_or_missing_writer_stage_refuses_before_marker(self):
        self.source = "f" * 40
        with self.assertRaises(ReleaseContractError):
            self.observe()
        self.assertFalse(self.base.marker.exists())
        with self.assertRaises(ReleaseContractError):
            installer._observe_installed_runtime(self.materials.identity, _task_source_sha="b" * 40)

    def test_missing_manager_observation_cannot_silently_disable_binding(self):
        with patch.object(self, "manager", return_value=None), self.assertRaises(ReleaseContractError):
            self.observe()
        self.assertFalse(self.base.marker.exists())

    def test_full_install_wrapper_passes_explicit_source_without_changing_default(self):
        with patch.object(installer, "_observe_installed_runtime", return_value={}) as observe:
            installer._complete_installation("a" * 64, {}, input_fd=1, output_fd=2, task_source_sha=self.source)
        self.assertEqual(observe.call_args.kwargs["_task_source_sha"], self.source)


if __name__ == "__main__":
    unittest.main()
