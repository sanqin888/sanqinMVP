"""R5-B advisory journal diagnostics; no live journal, AWS or privileged host mutations."""
import contextlib
import io
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import install_minimal_executor as installer
import test_installation_task_context as manager
import test_installation_task_entry as entry
import test_installation_task_submission as submission
from release_contract import ReleaseContractError


class DiagnosticTransportTests(unittest.TestCase):
    def setUp(self):
        self.token = installer._installation_diagnostic_begin(
            "run", manager.SHA, manager.RETENTION, True)
        self.addCleanup(installer._INSTALL_DIAGNOSTIC.reset, self.token)
        self.stack = contextlib.ExitStack()
        self.addCleanup(self.stack.close)
        self.stack.enter_context(patch.object(installer, "ROOT",
            Path("/opt/sanq/install-bootstrap") / manager.SHA))
        self.uid = self.stack.enter_context(patch.object(installer.os, "geteuid", return_value=0))
        self.stack.enter_context(patch.object(installer.sys, "platform", "linux"))
        self.send = self.stack.enter_context(patch.object(installer, "_installation_diagnostic_send"))

    def test_fixed_bounded_payload_no_exception_text_or_protocol_output(self):
        class PrivateFailure(ReleaseContractError):
            def __str__(self):
                raise AssertionError("must not stringify private failure")
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            installer._installation_diagnostic_checkpoint("MANAGER_CONTEXT", "SHOW")
            installer._installation_diagnostic_checkpoint("MANAGER_CONTEXT", "PROPERTY_COMPLETENESS")
            installer._installation_diagnostic_blocked(PrivateFailure("PAT fixture-secret\nFAKE=value"))
        self.assertEqual(self.send.call_count, 2)
        payload = self.send.call_args.args[0]
        self.assertEqual(payload, (
            "MESSAGE=SANQ_INSTALL_DIAGNOSTIC role=manual-run stage=MANAGER_CONTEXT"
            " check=PROPERTY_COMPLETENESS event=BLOCKED reason=CONTRACT_REJECTED"
            " source=" + manager.SHA + " retention=" + manager.RETENTION
            + "\nSYSLOG_IDENTIFIER=sanq-install-diagnostic\nPRIORITY=4\n").encode("ascii"))
        self.assertLessEqual(len(payload), 512)
        self.assertNotIn(b"fixture-secret", payload)
        self.assertEqual((stdout.getvalue(), stderr.getvalue()), ("", ""))

    def test_writer_diagnostics_are_fixed_bounded_advisory_and_never_echo_command_output(self):
        installer._installation_diagnostic_checkpoint("WRITER_FREEZE", "FREEZE_AND_VERIFY")
        installer._writer_action_checkpoint("api", "stop", "ADMISSION")
        installer._writer_action_event("COMMAND_ENTER")
        installer._writer_action_event("COMMAND_ACK")  # Wrong check: must not imply acknowledgement.
        installer._writer_action_checkpoint("api", "stop", "OUTPUT")
        installer._writer_action_event("COMMAND_ACK")
        installer._writer_action_checkpoint("api", "stop", "EXIT")
        installer._installation_diagnostic_failure(ReleaseContractError("private stderr"), "PRIMARY_REJECTED")
        installer._installation_diagnostic_failure(OSError("private path"), "COMMAND_UNKNOWN")  # Not containment.
        installer._installation_diagnostic_checkpoint("WRITER_CONTAINMENT", "CONTAINMENT")
        installer._writer_action_checkpoint("ubereats-worker", "stop", "READ_TIMEOUT")
        installer._installation_diagnostic_failure(OSError("private path"), "COMMAND_UNKNOWN")
        payloads = [call.args[0] for call in self.send.call_args_list]
        self.assertEqual(len(payloads), 6)
        self.assertIn(b"check=API_STOP_ADMISSION event=COMMAND_ENTER reason=NONE", payloads[1])
        self.assertIn(b"check=API_STOP_OUTPUT event=COMMAND_ACK reason=NONE", payloads[2])
        self.assertIn(b"check=API_STOP_EXIT event=PRIMARY_REJECTED reason=CONTRACT_REJECTED", payloads[3])
        self.assertIn(b"stage=WRITER_CONTAINMENT check=CONTAINMENT event=ENTER", payloads[4])
        self.assertIn(b"check=UBEREATS_WORKER_STOP_READ_TIMEOUT event=COMMAND_UNKNOWN reason=IO_ERROR", payloads[5])
        self.assertTrue(all(len(payload) <= 512 and b"private" not in payload for payload in payloads))
        self.send.side_effect = BlockingIOError()
        installer._writer_action_checkpoint("web", "stop", "OUTPUT")
        installer._writer_action_event("COMMAND_ACK")
        self.assertEqual(self.send.call_count, 7)

    def test_normal_budget_diagnostic_is_fixed_bounded_and_advisory(self):
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            installer._installation_budget_diagnostic("TOOL_WRITE", "PROGRESS",
                started=1000.0, deadline=1900.0, now=1250.0, position=9)
            installer._installation_budget_diagnostic("TOOL_WRITE", "PROGRESS",
                started=1000.0, deadline=1900.0, now=1250.0, position=8)
            installer._installation_budget_diagnostic("private", "START",
                started=1000.0, deadline=1900.0, now=1250.0)
        self.send.assert_called_once()
        payload = self.send.call_args.args[0]
        self.assertIn(b"stage=TOOL_WRITE event=PROGRESS elapsedMs=250000 remainingMs=650000 toolItems=9/27", payload)
        self.assertLessEqual(len(payload), 512)
        self.assertEqual((stdout.getvalue(), stderr.getvalue()), ("", ""))
        self.send.side_effect = BlockingIOError()
        installer._installation_budget_diagnostic("COMPLETION", "START",
            started=1000.0, deadline=1300.0, now=1000.0)
        self.assertEqual(self.send.call_count, 2)

    def test_partial_original_observation_uses_only_fixed_bounded_blocked_labels(self):
        token = installer._installation_diagnostic_begin("cleanup", manager.SHA, manager.RETENTION, True)
        try:
            for check in ("INTENT_MARKER_ONLY", "WRITERS_WITHOUT_HANDOFF"):
                installer._installation_diagnostic_checkpoint("STOP_POST", check)
                installer._installation_diagnostic_blocked(ReleaseContractError("private originals"))
                payload = self.send.call_args.args[0]
                self.assertIn(("role=manual-cleanup stage=STOP_POST check=" + check
                               + " event=BLOCKED reason=CONTRACT_REJECTED").encode("ascii"), payload)
                self.assertLessEqual(len(payload), 512)
                self.assertNotIn(b"private originals", payload)
            self.assertEqual(self.send.call_count, 3)
        finally:
            installer._INSTALL_DIAGNOSTIC.reset(token)

    def test_nonroot_wrong_origin_invalid_identity_and_unknown_check_do_not_emit(self):
        self.uid.return_value = 1000
        installer._installation_diagnostic_checkpoint("TASK_ENTRY", "BOOTSTRAP")
        self.uid.return_value = 0
        with patch.object(installer, "ROOT", Path("/tmp")):
            installer._installation_diagnostic_checkpoint("SUBMIT", "BOOTSTRAP")
        for source, retained, role in (("secret", manager.RETENTION, "run"),
                (manager.SHA, "c" * 64 + "\nSECRET", "run"),
                (manager.SHA, manager.RETENTION, "run\nSECRET")):
            token = installer._installation_diagnostic_begin(role, source, retained, True)
            try:
                installer._installation_diagnostic_checkpoint("MANAGER_CONTEXT", "SHOW")
                installer._installation_diagnostic_blocked(OSError("private"))
            finally:
                installer._INSTALL_DIAGNOSTIC.reset(token)
        installer._installation_diagnostic_checkpoint("unknown", "private")
        self.send.assert_not_called()

    def test_journal_unavailable_or_full_is_best_effort_without_fallback(self):
        for error in (FileNotFoundError(), BlockingIOError(), PermissionError(), RuntimeError()):
            self.send.side_effect = error
            installer._installation_diagnostic_blocked(OSError("secret"))
        self.assertEqual(self.send.call_count, 4)

    def test_journal_failure_preserves_failed_role_and_restores_previous_scope(self):
        original = installer._INSTALL_DIAGNOSTIC.get()
        self.send.side_effect = BlockingIOError()
        with patch.object(installer, "_bootstrap_invocation",
                          side_effect=ReleaseContractError("private")):
            self.assertEqual(installer._installation_task_entry(
                "run", manager.RETENTION, manager.SHA, manual=True), 1)
        self.assertIs(installer._INSTALL_DIAGNOSTIC.get(), original)
        # One attempted stage entry and one attempted blocked event; no retries.
        self.assertEqual(self.send.call_count, 2)

    def test_repeated_manager_rechecks_do_not_flood_and_restore_outer_stage(self):
        installer._installation_diagnostic_checkpoint("WRITER_FREEZE", "FREEZE_AND_VERIFY")
        for _ in range(100):
            with installer._installation_diagnostic_nested():
                installer._installation_diagnostic_checkpoint("MANAGER_CONTEXT", "SHOW")
                installer._installation_diagnostic_checkpoint("MANAGER_CONTEXT", "DEADLINE")
        self.assertEqual(self.send.call_count, 2)
        installer._installation_diagnostic_blocked(OSError())
        self.assertIn(b"stage=WRITER_FREEZE check=FREEZE_AND_VERIFY", self.send.call_args.args[0])
        with self.assertRaises(ReleaseContractError):
            with installer._installation_diagnostic_nested():
                installer._installation_diagnostic_checkpoint("MANAGER_CONTEXT", "DBUS_EMPTY_ARRAY")
                raise ReleaseContractError("private")
        installer._installation_diagnostic_blocked(ReleaseContractError("private"))
        self.assertIn(b"stage=MANAGER_CONTEXT check=DBUS_EMPTY_ARRAY", self.send.call_args.args[0])

    def test_real_sender_is_single_nonblocking_fixed_unix_datagram(self):
        # Restore only this function under test; socket factory is always mocked.
        with patch.object(installer.socket, "socket") as factory:
            actual = self._real_send
            client = factory.return_value.__enter__.return_value
            actual(b"fixture")
            factory.assert_called_once_with(installer.socket.AF_UNIX,
                installer.socket.SOCK_DGRAM | installer.socket.SOCK_NONBLOCK)
            client.sendto.assert_called_once_with(b"fixture", "/run/systemd/journal/socket")
            factory.return_value.__exit__.assert_called_once()

    _real_send = staticmethod(installer._installation_diagnostic_send)


class RoleDiagnosticTests(unittest.TestCase):
    def setUp(self):
        self.events = []
        def capture(state, event, reason):
            if state is not None:
                self.events.append((state["role"], *state["current"], event, reason))
        sink = patch.object(installer, "_installation_diagnostic_emit", side_effect=capture)
        sink.start()
        self.addCleanup(sink.stop)

    def blocked(self):
        return [row for row in self.events if row[3] == "BLOCKED"]

    def test_manager_property_and_dbus_failure_are_distinct_before_any_transaction(self):
        fixture = manager.InstallationTaskContextTests()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        complete = fixture.output()
        missing_group = "".join(line for line in complete.splitlines(keepends=True)
                                if not line.startswith("Group="))
        sparse, replies = manager.jammy_shape(complete, missing=("ExecStop",))
        for responses, check in (([missing_group], "PROPERTY_COMPLETENESS"),
                                  ([sparse, replies[0], "a(sasbttttuii) 1 foreign\n"], "DBUS_EMPTY_ARRAY")):
            self.events.clear()
            fixture.command.side_effect = responses
            with patch.object(installer, "_private_session", side_effect=AssertionError("transaction")) as private:
                self.assertEqual(installer._installation_task_entry("run", manager.RETENTION, manager.SHA), 1)
                private.assert_not_called()
            self.assertEqual(self.blocked(), [
                ("run", "MANAGER_CONTEXT", check, "BLOCKED", "CONTRACT_REJECTED")])
            self.assertIsNone(installer._INSTALL_DIAGNOSTIC.get())

    def test_submit_quota_and_wait_failures_keep_original_no_retry_contract(self):
        fixture = submission.InstallationSubmissionTests()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        with patch.object(installer.release, "require_vm_api_budget", side_effect=ReleaseContractError("private")):
            result, launched = fixture.submit()
        self.assertEqual(result, 1)
        launched.assert_not_called()
        self.assertEqual(self.blocked(), [
            ("submit", "SUBMIT", "API_BUDGET", "BLOCKED", "CONTRACT_REJECTED")])
        self.events.clear()
        fixture.status = 1
        result, launched = fixture.submit()
        self.assertEqual(result, 1)
        launched.assert_called_once()
        self.assertEqual(self.blocked(), [
            ("submit", "SUBMIT", "WAIT_RESULT", "BLOCKED", "CONTRACT_REJECTED")])
        self.assertIsNone(installer._INSTALL_DIAGNOSTIC.get())

    def test_malformed_target_and_unexpected_completion_exit_remain_blocked(self):
        fixture = entry.InstallationTaskEntryTests()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        status, complete = fixture.enter(reply=b'{"schemaVersion":true}\n')
        self.assertEqual(status, 1)
        complete.assert_not_called()
        self.assertEqual(self.blocked()[0][:4],
                         ("run", "TARGET_EXCHANGE", "TARGET_VALIDATION", "BLOCKED"))
        self.events.clear()
        def fail(*args, **kwargs):
            raise SystemExit(0)
        self.assertEqual(fixture.enter(complete=fail)[0], 1)
        self.assertEqual(self.blocked(), [
            ("run", "HOST_PREFLIGHT", "SWITCHES", "BLOCKED", "INTERRUPTED")])
        self.assertIsNone(installer._INSTALL_DIAGNOSTIC.get())


if __name__ == "__main__":
    unittest.main()
