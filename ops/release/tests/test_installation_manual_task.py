"""D2 manual VM operation identity and owned-flow model; no actual systemd or AWS."""
import contextlib
import copy
import datetime as dt
import io
import json
import os
from pathlib import Path
import sys
import time
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import install_minimal_executor as vm
from release_contract import ReleaseContractError
import test_installation_task_context as manager
import test_installation_task_originals as originals
import test_installation_evidence_query as history
import test_installation_bound_sources as bound
import test_installation_task_entry as entry
import test_installation_offhost_confirmation as confirmation
import test_installation_snapshot_content as content
import test_sanq_deploy_install_manual_protocol as protocol
import sanq_install_frames as frames


class ManualTaskIdentityTests(unittest.TestCase):
    def test_manual_submit_retains_same_unit_and_exact_distinct_roles(self):
        old = vm._installation_task_submit_args(manager.SHA, manager.RETENTION)
        new = vm._installation_task_submit_args(manager.SHA, manager.RETENTION, manual=True)
        self.assertEqual(new, [a.replace("installation-run", "installation-manual-run")
                            .replace("installation-cleanup", "installation-manual-cleanup") for a in old])
        self.assertIn("--unit=" + vm.INSTALL_TASK_PREFIX + manager.RETENTION + ".service", new)

    def test_cli_dispatch_is_exact_and_not_a_legacy_mode_flag(self):
        args = ["--source-sha", manager.SHA, "--retention-id", manager.RETENTION]
        with (mock.patch.object(vm, "_installation_task_submit", return_value=1) as submit,
              mock.patch.object(vm, "_installation_task_entry", return_value=1) as role):
            self.assertEqual(vm.main(["installation-manual-submit", *args]), 1)
            self.assertEqual(submit.call_args.args, (manager.RETENTION, manager.SHA))
            self.assertIs(submit.call_args.kwargs["manual"], True)
            self.assertEqual(vm.main(["installation-submit", *args]), 1)
            self.assertNotIn("manual", submit.call_args.kwargs)
            for kind in ("run", "cleanup"):
                self.assertEqual(vm.main(["installation-manual-" + kind, *args]), 1)
                self.assertEqual(role.call_args.args, (kind, manager.RETENTION, manager.SHA))
                self.assertIs(role.call_args.kwargs["manual"], True)
            submit.reset_mock()
            with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
                self.assertNotEqual(vm.main(["installation-manual-submit", *args[2:], *args[:2]]), 0)
                self.assertNotEqual(vm.main(["installation-manual-submit", *args, *args[:2]]), 0)
            submit.assert_not_called()

    def test_manager_binds_manual_run_cleanup_and_actual_argv(self):
        fixture = manager.InstallationTaskContextTests()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        fixture.props["ExecStart"] = fixture.props["ExecStart"].replace("installation-run", "installation-manual-run")
        fixture.props["ExecStopPost"] = fixture.props["ExecStopPost"].replace("installation-cleanup", "installation-manual-cleanup")
        original_proc = fixture.process.side_effect
        fixture.process.side_effect = lambda name: original_proc(name) if name == "cgroup" else (
            b"\0".join(a.encode() for a in vm._installation_task_argv(
                manager.SHA, manager.RETENTION, fixture.role, manual=True)) + b"\0")
        def observe():
            return vm._installation_task_context(manager.SHA, manager.RETENTION, fixture.role,
                deadline=time.monotonic() + 20, manual=True)
        self.assertEqual(observe()["admissionMode"], frames.MANUAL_METHOD)
        sparse, replies = manager.jammy_shape(fixture.output(), manager.RETENTION)
        fixture.command.side_effect = [sparse, *replies]
        self.assertEqual(observe()["role"], "run")
        fixture.command.side_effect = lambda args, **kwargs: fixture.output()
        with self.assertRaises(ReleaseContractError):
            fixture.context()
        fixture.stop_post()
        self.assertEqual(observe()["role"], "cleanup")
        sparse, replies = manager.jammy_shape(fixture.output(), manager.RETENTION)
        fixture.command.side_effect = [sparse, *replies]
        self.assertEqual(observe()["admissionMode"], frames.MANUAL_METHOD)
        fixture.command.side_effect = lambda args, **kwargs: fixture.output()
        fixture.props["ExecStopPost"] = fixture.props["ExecStopPost"].replace("installation-manual-cleanup", "installation-cleanup")
        with self.assertRaises(ReleaseContractError):
            observe()

    def test_original_binding_versions_cannot_cross_authorize(self):
        fixture = originals.TaskOriginalsTests()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        old = fixture.build()
        fixture.context["admissionMode"] = frames.MANUAL_METHOD
        new = fixture.build()
        self.assertEqual(json.loads(new)["schemaVersion"], 2)
        self.assertEqual(json.loads(new)["admissionMode"], frames.MANUAL_METHOD)
        self.assertTrue(fixture.match(new)["originalRecordsMatched"])
        with self.assertRaises(ReleaseContractError):
            fixture.match(old)
        del fixture.context["admissionMode"]
        self.assertEqual(fixture.build(), old)
        with self.assertRaises(ReleaseContractError):
            fixture.match(new)
        fixture.context["admissionMode"] = "unknown"
        with self.assertRaises(ReleaseContractError):
            fixture.build()

    def test_history_manager_accepts_only_matching_complete_pair(self):
        props = history.manager_fields(loaded=True)
        props["ExecStart"] = props["ExecStart"].replace("installation-run", "installation-manual-run")
        props["ExecStopPost"] = props["ExecStopPost"].replace("installation-cleanup", "installation-manual-cleanup")
        with mock.patch.object(vm, "_bounded_host_client", side_effect=lambda *a, **k: history.wire(props)):
            args = (history.SOURCE, history.RETENTION, history.INVOCATION)
            self.assertTrue(vm._installation_query_manager(*args, manual=True)[1])
            with self.assertRaises(ReleaseContractError):
                vm._installation_query_manager(*args)
            props["ExecStopPost"] = props["ExecStopPost"].replace("installation-manual-cleanup", "installation-cleanup")
            with self.assertRaises(ReleaseContractError):
                vm._installation_query_manager(*args, manual=True)


class ManualOwnedFlowTests(unittest.TestCase):
    def setUp(self):
        self.flow = bound.BoundCompleteInstallationTests()
        self.flow.setUp()
        self.addCleanup(self.flow.doCleanups)
        self.flow.context["admissionMode"] = frames.MANUAL_METHOD
        self.clock = dt.datetime(2026, 10, 31, 15, 2, tzinfo=dt.timezone.utc)
        self.actions = []

    @staticmethod
    def stamp(moment):
        return moment.strftime("%Y-%m-%dT%H:%M:%S.%fZ")

    def tick(self):
        self.clock += dt.timedelta(seconds=1)
        return self.stamp(self.clock)

    def reply(self, request, target, *, legacy=False):
        sent = self.clock
        prepared = vm._snapshot_timestamp(request["challengePreparedAt"])
        stamp = self.stamp
        snapshot = content.SnapshotContentValueTests.evidence_for(
            request, target, stamp(sent + dt.timedelta(seconds=1)))
        reply = json.loads(content.SnapshotContentValueTests.reply(request, snapshot))
        if legacy:
            self.clock += dt.timedelta(seconds=3)
            return vm._json(reply)
        # Modeled wire originals: no AWS claim is authenticated by this fixture.
        observed = stamp(sent + dt.timedelta(seconds=2))
        decided = stamp(sent + dt.timedelta(seconds=3))
        deadline = stamp(prepared + dt.timedelta(seconds=1800))
        witness = {"schemaVersion": 1, "kind": "sanq-fi-mac-manual-witness-review",
            "method": "aws-console-cloudshell-human-v1", "sourceSha": self.flow.sha,
            "retentionId": self.flow.materials.identity,
            **{k: request[k] for k in ("installationId", "challenge", "targetInputSha256",
               "intentSha256", "writersSha256", "archiveSha256", "receiptSha256")},
            **request["expectedTarget"], "snapshotName": snapshot["instanceSnapshot"]["name"],
            "snapshotArn": snapshot["instanceSnapshot"]["arn"],
            "operatorIamArn": "arn:aws:iam::" + target["accountId"] + ":user/sanq-operator",
            "windowStartUtc": stamp(prepared), "windowEndUtc": deadline, "witnessedAtUtc": observed,
            "stsPayloadSha256": "a" * 64, "instancePayloadSha256": "b" * 64,
            "snapshotPayloadSha256": "c" * 64,
            **{k: True for k in ("operatorSawAwsConsole", "operatorSawCloudShell", "operatorConfirmedMfa",
               "operatorConfirmedExactSnapshot", "operatorConfirmedNoCredentialsExported", "operatorConfirmedSingleWindow")}}
        witness_raw = frames._canonical(witness)
        observation = {"schemaVersion": 1, "kind": "sanq-fi-mac-manual-witness-observation",
            "outcome": "MANUAL_WITNESS_CLAIM_STRUCTURALLY_REVIEWED",
            **{k: witness[k] for k in ("sourceSha", "retentionId", "installationId", "challenge",
               "stsPayloadSha256", "instancePayloadSha256", "snapshotPayloadSha256")},
            "claimedSnapshotArn": witness["snapshotArn"], "witnessInputSha256": protocol.sha(witness_raw),
            "manualWitnessClaimStructurallyMatched": True,
            **{k: False for k in ("awsOriginAuthenticated", "operatorSessionAuthenticated",
               "manualAttestationAuthorizedForProduction", "snapshotAvailable", "offHostRetentionConfirmed",
               "readyToInstall", "canExecute", "installationComplete", "restoreProven", "remoteOperationPerformed")}}
        decision = {**observation, "kind": "sanq-fi-mac-manual-admission-decision",
            "outcome": "MANUAL_DECISION_RECORDED", "decision": "APPROVE",
            "decidedAtUtc": decided, "decisionDeadlineUtc": deadline, "trustedTimeProven": False,
            "witnessObservationSha256": protocol.sha(frames._canonical(observation)),
            **{k: witness[k] for k in ("targetInputSha256", "intentSha256", "writersSha256", "archiveSha256",
               "receiptSha256", "accountId", "region", "instanceName", "instanceArn", "snapshotName",
               "operatorIamArn", "windowStartUtc", "windowEndUtc", "witnessedAtUtc")}}
        self.clock += dt.timedelta(seconds=3)
        return protocol.manual_reply(reply, witness_raw, frames._canonical(decision))

    def observe(self, *, legacy=False):
        complete = vm._complete_installation
        confirm = confirmation.OffhostConfirmationTests.observe
        def bound_complete(*args, **kwargs):
            kwargs.update(task_source_sha=self.flow.sha, manual=True)
            return complete(*args, **kwargs)
        def modeled_confirm(fixture, *args, **kwargs):
            def first(request, *fds, _request_sent=None, **options):
                _request_sent()
                target = vm._installation_snapshot_target(fixture.base.flow.binding.storage.raw())
                return self.reply(request, target, legacy=legacy)
            def ack(transfer, *fds, _request_sent=None, **options):
                _request_sent()
                req = vm._snapshot_index_transfer_value(transfer)
                index = req["index"]
                self.assertEqual(index["schemaVersion"], 2)
                self.assertEqual(index["verificationMethod"], frames.MANUAL_METHOD)
                return vm._json({"schemaVersion": 1, "kind": "sanq-minimal-snapshot-index-ack",
                    "installationId": index["installationId"], "snapshotReviewSha256": index["snapshotReviewSha256"],
                    "indexSha256": req["indexSha256"], "indexBytes": req["indexBytes"],
                    "transferChallenge": req["transferChallenge"], "operatorConfirmedOffHost": True,
                    "clientIndexDurable": True, "syncMethod": "posix-fsync",
                    "canExecute": False, "recoveryReady": False})
            return confirm(fixture, exchange=ack, first_exchange=first)
        with (mock.patch.object(vm, "_complete_installation", side_effect=bound_complete),
              mock.patch.object(vm, "_installation_task_context", side_effect=self.flow.manager),
              mock.patch.object(vm, "_snapshot_utc_now", side_effect=self.tick),
              mock.patch.object(confirmation.OffhostConfirmationTests, "observe", new=modeled_confirm)):
            return self.flow.complete.observe()

    def cleanup(self, *, manual=True, failed=False):
        fixture = entry.CleanTaskCleanupTests()
        fixture.flow, fixture.actions = self.flow, self.actions
        context = {**self.flow.context, "role": "cleanup"}
        status = {"SERVICE_RESULT": "signal", "EXIT_CODE": "killed", "EXIT_STATUS": "KILL"} if failed else {
            "SERVICE_RESULT": "success", "EXIT_CODE": "exited", "EXIT_STATUS": "0"}
        with (mock.patch.dict(os.environ, status),
              mock.patch.object(vm, "_installation_task_context", return_value=context),
              mock.patch.object(vm, "_installation_writer_command", side_effect=fixture.command),
              mock.patch.object(vm, "_observation_command", side_effect=lambda args, **kwargs:
                                self.flow.application.docker.observe_command(args))):
            return vm._installation_task_cleanup(self.flow.materials.identity, self.flow.sha,
                fetch=self.flow.materials.case.fetch, manual=manual)

    def test_full_manual_owned_model_and_history_keep_observations_inert(self):
        result = self.observe()
        self.assertTrue(result["installationComplete"])
        self.assertFalse(self.flow.gate.marker.exists())
        association = json.loads(self.flow.association().read_bytes())
        self.assertEqual(association["schemaVersion"], 2)
        self.assertEqual(association["admissionMode"], frames.MANUAL_METHOD)
        self.assertFalse(association["canExecute"])
        with mock.patch.object(vm, "_installation_query_manager", return_value=("LoadState=not-found\n", False)) as query:
            report = vm._installation_evidence_readonly(self.flow.materials.identity, self.flow.sha,
                fetch=self.flow.materials.case.fetch)
        self.assertEqual(report["schemaVersion"], 2)
        self.assertEqual(report["admissionMode"], frames.MANUAL_METHOD)
        self.assertIs(query.call_args.kwargs["manual"], True)
        self.assertFalse(report["installationComplete"])
        self.assertFalse(report["canExecute"])
        with self.assertRaises(ReleaseContractError):
            self.cleanup(manual=False)
        self.assertEqual(self.actions, [])
        self.assertEqual(self.cleanup()["outcome"], "CLEAN_INSTALLATION_TASK_EXIT_OBSERVED")
        self.assertEqual(self.actions, [])

    def _model_tool_phase_budget(self, seconds_per_context, *, should_complete, first_member_delay=0,
                                 late_final_progress=False):
        # Only synthetic monotonic cost. The owner uses the normal manual
        # continuation, real disposable original/tool files, and modeled host
        # responses. One fixed 900s stage with separate <=300s member leaves.
        # No production host, real sleeps, or external operations are involved.
        clock = [1000.0]
        active = [False]
        entered = []
        contexts = []
        managers = []
        operations = []
        finished = []
        deadlines = []
        migrations = []
        directories = vm._installation_tool_directories
        filesystem = vm._host_filesystem_snapshot
        write_member = vm._write_installation_tool_member
        migration_snapshot = vm._installation_migration_snapshot
        original_progress = vm._installation_tool_progress_check
        final_checks = []

        def progress(value):
            result = original_progress(value)
            if (active[0] and late_final_progress and value["active"] is None
                    and len(value["completed"]) == len(vm.INSTALL_TOOL_PATHS)):
                final_checks.append(True)
                # Last outer file check is first; the final inventory read
                # after that check is the second. Do not admit a late result.
                if len(final_checks) == 2:
                    clock[0] = 1900.0
            return result

        @contextlib.contextmanager
        def tool_directories(expected):
            with directories(expected) as handles:
                if entered:
                    # Progress checks re-open these same pinned directories.
                    # Do not let them create/reset a synthetic stage clock.
                    yield handles
                    return
                entered.append(True)
                start_managers = self.flow.manager_calls
                active[0] = True
                try:
                    yield handles
                finally:
                    active[0] = False
                    managers.append(self.flow.manager_calls - start_managers)

        def local_context(*, deadline):
            result = filesystem(deadline=deadline)
            if active[0]:
                contexts.append(deadline)
                # Charge the entire modeled local recheck once, not each of
                # its nested calls again. All other modeled costs are zero.
                clock[0] += seconds_per_context
                if first_member_delay and len(operations) == 1 and len(contexts) == 2:
                    clock[0] += first_member_delay
            return result

        def member(parent, path, before, after, **kwargs):
            self.assertTrue(active[0])
            operations.append((path, before != after))
            deadlines.append((clock[0], kwargs["deadline"]))
            result = write_member(parent, path, before, after, **kwargs)
            finished.append(path)
            return result

        def migration(*args, **kwargs):
            result = migration_snapshot(*args, **kwargs)
            migrations.append(True)
            return result

        db = copy.deepcopy(self.flow.application.docker.containers[
            self.flow.application.docker.ids[3]])
        with (mock.patch.object(vm.time, "monotonic", side_effect=lambda: clock[0]),
              mock.patch.object(vm, "_installation_tool_directories", side_effect=tool_directories),
              mock.patch.object(vm, "_installation_tool_progress_check", side_effect=progress),
              mock.patch.object(vm, "_host_filesystem_snapshot", side_effect=local_context),
              mock.patch.object(vm, "_write_installation_tool_member", side_effect=member),
              mock.patch.object(vm, "_installation_migration_snapshot", side_effect=migration),
              mock.patch.object(vm.subprocess, "Popen", side_effect=AssertionError("unmodeled process"))):
            if should_complete:
                result = self.observe()
                self.assertTrue(result["installationComplete"])
                self.assertFalse(self.flow.gate.marker.exists())
            else:
                with self.assertRaisesRegex(ReleaseContractError, "FENCE_UNCONFIRMED"):
                    self.observe()
                self.assertTrue(self.flow.gate.marker.exists())
                self.assertEqual(self.flow.application.starts, [])
                self.flow.complete.assert_contained()
                self.assertFalse(self.flow.complete.receipt)
        self.assertEqual(entered, [True])
        self.assertEqual(migrations, [True] * 7)
        self.assertEqual(contexts[0], 1900.0)
        self.assertTrue(all(deadline == min(1900.0, start + 300.0)
                            for start, deadline in deadlines))
        self.assertTrue(all(deadline <= 1900.0 for deadline in contexts))
        self.assertTrue(set(contexts[1:]) <= {deadline for _, deadline in deadlines})
        self.assertIsNone(vm._INSTALL_NORMAL_DEADLINE.get())
        self.assertEqual(db, self.flow.application.docker.containers[
            self.flow.application.docker.ids[3]])
        return contexts, managers, operations, finished, clock[0] - 1000.0

    def test_stage_budget_counts_complete_manual_tool_write_contexts(self):
        contexts, managers, operations, finished, elapsed = self._model_tool_phase_budget(
            8.0, should_complete=True)
        self.assertEqual([path for path, _ in operations], list(vm.INSTALL_TOOL_PATHS))
        self.assertEqual(finished, list(vm.INSTALL_TOOL_PATHS))
        self.assertEqual(len(operations), 27)
        changed = sum(changed for _, changed in operations)
        self.assertGreaterEqual(changed, 10)
        self.assertLessEqual(changed, 12)
        # Initial check, two checks within each unchanged member / three
        # within each changed member, and one outer check after each member.
        self.assertEqual(len(contexts), 1 + 3 * len(operations) + changed)
        # Each write-context contains five owned checks, each brackets
        # its observations with two task-generation checks.
        self.assertEqual(managers, [10 * len(contexts)])
        self.assertEqual(elapsed, 8.0 * len(contexts))
        self.assertGreater(elapsed, 300.0)
        self.assertLess(elapsed, 900.0)

    def test_stage_budget_slow_tool_context_blocks_without_start_or_completion(self):
        contexts, managers, operations, finished, elapsed = self._model_tool_phase_budget(
            10.0, should_complete=False)
        self.assertGreater(len(finished), 0)
        self.assertLess(len(finished), len(vm.INSTALL_TOOL_PATHS))
        self.assertGreaterEqual(len(operations), len(finished))
        self.assertGreater(len(contexts), 80)
        self.assertGreaterEqual(elapsed, 900.0)
        self.assertEqual(self.flow.gate.marker.is_file(), True)
        self.assertEqual(self.flow.application.starts, [])

    def test_single_member_deadline_cannot_use_unused_stage_budget(self):
        contexts, managers, operations, finished, elapsed = self._model_tool_phase_budget(
            0.0, should_complete=False, first_member_delay=301.0)
        self.assertEqual(len(operations), 1)
        self.assertEqual(finished, [])
        self.assertEqual(elapsed, 301.0)
        self.assertEqual(contexts, [1900.0, 1300.0])

    def test_expired_final_tool_inventory_cannot_reset_for_gate_handover(self):
        contexts, managers, operations, finished, elapsed = self._model_tool_phase_budget(
            0.0, should_complete=False, late_final_progress=True)
        self.assertEqual(finished, list(vm.INSTALL_TOOL_PATHS))
        self.assertEqual(elapsed, 900.0)
        self.assertEqual(self.flow.application.starts, [])

    def test_initial_budget_covers_seventh_snapshot_without_refresh_before_freeze(self):
        # Seven deliberately slow 86s observations exhaust the new 600s
        # initial budget. No late completion, handoff or writer action.
        clock = [1000.0]
        snapshots = []
        migration = vm._installation_migration_snapshot
        docker = self.flow.application.docker
        before = copy.deepcopy(docker.containers)

        def charged(*args, **kwargs):
            result = migration(*args, **kwargs)
            snapshots.append(True)
            clock[0] += 86.0
            return result

        with (mock.patch.object(vm.time, "monotonic", side_effect=lambda: clock[0]),
              mock.patch.object(vm, "_installation_migration_snapshot", side_effect=charged),
              mock.patch.object(vm.subprocess, "Popen", side_effect=AssertionError("unmodeled process")),
              mock.patch.object(vm, "_write_installation_tool_member", side_effect=AssertionError("tool write"))):
            with self.assertRaises(ReleaseContractError):
                self.observe()
        self.assertEqual(snapshots, [True] * 7)
        self.assertEqual(clock[0] - 1000.0, 602.0)
        self.assertTrue(self.flow.gate.marker.exists())
        self.assertTrue(self.flow.gate.intent_path().with_name("writers.json").is_file())
        self.assertFalse(self.flow.association().exists())
        self.assertEqual(self.flow.application.phase.actions, [])
        self.assertEqual(docker.containers, before)

    def test_initial_manager_is_clipped_to_remaining_phase_and_late_result_cannot_write(self):
        clock = [1000.0]
        snapshots = []
        migration = vm._installation_migration_snapshot
        manager = self.flow.manager
        observed = []

        def charged(*args, **kwargs):
            result = migration(*args, **kwargs)
            snapshots.append(True)
            clock[0] += 290.0
            return result

        def late(*args, **kwargs):
            observed.append(kwargs["deadline"])
            result = manager(*args, **kwargs)
            clock[0] = kwargs["deadline"]
            return result

        with (mock.patch.object(vm.time, "monotonic", side_effect=lambda: clock[0]),
              mock.patch.object(vm, "_installation_migration_snapshot", side_effect=charged),
              mock.patch.object(self.flow, "manager", side_effect=late),
              mock.patch.object(vm, "_installation_record_write", side_effect=AssertionError("late record write"))):
            with self.assertRaisesRegex(ReleaseContractError, "deadline"):
                self.observe()
        self.assertEqual(snapshots, [True, True])
        self.assertEqual(observed, [1600.0])
        self.assertFalse(self.flow.gate.marker.exists())
        self.assertFalse((self.flow.materials.state / "installation-runs").exists())
        self.assertIsNone(vm._INSTALL_NORMAL_DEADLINE.get())

    def test_initial_formal_budget_can_finish_after_old_300_seconds(self):
        clock = [1000.0]
        snapshots = []
        migration = vm._installation_migration_snapshot

        def charged(*args, **kwargs):
            result = migration(*args, **kwargs)
            snapshots.append(True)
            clock[0] += 43.0
            return result

        with (mock.patch.object(vm.time, "monotonic", side_effect=lambda: clock[0]),
              mock.patch.object(vm, "_installation_migration_snapshot", side_effect=charged)):
            result = self.observe()
        self.assertEqual(snapshots, [True] * 7)
        self.assertEqual(clock[0], 1301.0)
        self.assertTrue(result["installationComplete"])
        self.assertFalse(self.flow.gate.marker.exists())
        self.assertIsNone(vm._INSTALL_NORMAL_DEADLINE.get())

    def _model_late_challenge(self, *, task_deadline, expected_wait_end):
        clock = [1000.0]
        observed = []
        reply = self.reply
        observe = vm._observe_installed_runtime

        def cap(*args, **kwargs):
            kwargs["_task_deadline"] = task_deadline
            return observe(*args, **kwargs)

        def delayed(*args, **kwargs):
            result = reply(*args, **kwargs)
            deadline = vm._INSTALL_NORMAL_DEADLINE.get()()
            observed.append(deadline)
            clock[0] = deadline
            return result

        with (mock.patch.object(vm.time, "monotonic", side_effect=lambda: clock[0]),
              mock.patch.object(vm, "_observe_installed_runtime", side_effect=cap),
              mock.patch.object(self, "reply", side_effect=delayed),
              mock.patch.object(vm, "_snapshot_review_write", side_effect=AssertionError("late snapshot write")),
              mock.patch.object(vm, "_write_installation_tool_member", side_effect=AssertionError("tool write"))):
            with self.assertRaisesRegex(ReleaseContractError, "FENCE_UNCONFIRMED"):
                self.observe()
        self.assertEqual(observed, [expected_wait_end])
        self.assertTrue(self.flow.gate.marker.exists())
        self.assertTrue(self.flow.association().exists())
        self.flow.complete.assert_contained()
        self.assertEqual(self.flow.application.starts, [])
        self.assertFalse(self.flow.complete.receipt)
        self.assertIsNone(vm._INSTALL_NORMAL_DEADLINE.get())

    def test_late_challenge_reply_cannot_open_fresh_normal_phase(self):
        self._model_late_challenge(task_deadline=8200.0, expected_wait_end=2800.0)

    def test_challenge_wait_is_clipped_by_global_task_deadline(self):
        self._model_late_challenge(task_deadline=1400.0, expected_wait_end=1400.0)

    def test_expired_completion_does_not_publish_record_or_clear_marker(self):
        clock = [1000.0]
        original = vm._installation_completion_bytes
        observed = []

        def late(*args, **kwargs):
            result = original(*args, **kwargs)
            deadline = vm._INSTALL_NORMAL_DEADLINE.get()()
            observed.append(deadline)
            clock[0] = deadline
            return result

        with (mock.patch.object(vm.time, "monotonic", side_effect=lambda: clock[0]),
              mock.patch.object(vm, "_installation_completion_bytes", side_effect=late)):
            with self.assertRaisesRegex(ReleaseContractError, "FENCE_UNCONFIRMED"):
                self.observe()
        self.assertEqual(observed, [1300.0])
        self.assertTrue(self.flow.gate.marker.exists())
        self.assertFalse(self.flow.gate.intent_path().with_name(vm.INSTALL_COMPLETION_FILE).exists())
        # Containment still has its independent budget after the normal owner expires.
        self.flow.complete.assert_contained()
        self.assertIsNone(vm._INSTALL_NORMAL_DEADLINE.get())

    def test_manual_owner_refuses_legacy_reply_before_tool_write(self):
        with mock.patch.object(vm, "_write_installation_tool_member", side_effect=AssertionError("tool write")) as write:
            with self.assertRaises(ReleaseContractError):
                self.observe(legacy=True)
        write.assert_not_called()
        self.assertTrue(self.flow.gate.marker.exists())

    def test_manual_failed_stop_post_contains_only_original_writers(self):
        self.observe()
        self.assertEqual(self.cleanup(failed=True)["outcome"], "FAILED_INSTALLATION_ORIGINAL_WRITERS_STOPPED")
        self.assertEqual(len(self.actions), 6)
        self.assertEqual({action[2] for action in self.actions}, set(self.flow.application.docker.ids[:3]))
        self.flow.complete.assert_contained()


if __name__ == "__main__":
    unittest.main()
