"""D2 manual VM operation identity and owned-flow model; no actual systemd or AWS."""
import contextlib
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
