"""FI-MAC-1B3b privileged read observation; never starts installation services."""
import contextlib
import io
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import install_minimal_executor as installer
import test_installation_bound_sources as bound
import test_installation_task_context as task_context
from release_contract import ReleaseContractError


SOURCE = "b" * 40
RETENTION = "a" * 64
INVOCATION = "e" * 32


def manager_fields(*, loaded=False):
    return {key: "" for key in installer.INSTALL_TASK_KEYS} | {
        "LoadState": "loaded" if loaded else "not-found",
        "Transient": "yes" if loaded else "no",
        "Type": "oneshot" if loaded else "",
        "ActiveState": "inactive",
        "SubState": "dead",
        "Result": "success",
        "ExecMainCode": "0",
        "ExecMainStatus": "0",
        "InvocationID": INVOCATION if loaded else "",
        "ExecStart": ("{ path=/usr/bin/python3 ; argv[]="
                      + " ".join(installer._installation_task_argv(SOURCE, RETENTION, "run"))
                      + " ; ignore_errors=no ; }") if loaded else "",
        "ExecStopPost": ("{ path=/usr/bin/python3 ; argv[]="
                         + " ".join(installer._installation_task_argv(SOURCE, RETENTION, "cleanup"))
                         + " ; ignore_errors=no ; }") if loaded else "",
    }


def wire(values):
    return "\n".join(key + "=" + value for key, value in values.items()) + "\n"


# Production 2026-12-09 Jammy probe reported this exact missing-property set
# and the identity fields above, not the full values of all 34 properties.
# Other values remain synthetic offline fixtures, not a full captured receipt.
JAMMY_MISSING = ("EnvironmentFiles", "ExecCondition", "ExecStart",
                 "ExecStartPost", "ExecStartPre", "ExecStop", "ExecStopPost")


def jammy_not_found():
    return {key: value for key, value in manager_fields().items() if key not in JAMMY_MISSING}


class PrivilegedQueryArgumentTests(unittest.TestCase):
    def args(self):
        return ["installation-evidence-query", "--source-sha", SOURCE,
                "--retention-id", RETENTION]

    def test_exact_cli_never_runs_submit_run_cleanup(self):
        sentinel = {"schemaVersion": 1, "kind": installer.INSTALL_QUERY_KIND,
                    "outcome": "UNKNOWN", "installationComplete": False}
        with patch.object(installer, "_installation_evidence_readonly", return_value=sentinel) as reader, \
             patch.object(installer, "_installation_task_submit", side_effect=AssertionError("submit")), \
             patch.object(installer, "_installation_task_entry", side_effect=AssertionError("task")), \
             contextlib.redirect_stdout(io.StringIO()) as output:
            self.assertEqual(installer.main(self.args()), 0)
        reader.assert_called_once()
        self.assertEqual(reader.call_args.args, (RETENTION, SOURCE))
        self.assertIn('"installationComplete": false'.replace(": ", ":"), output.getvalue())
        self.assertNotIn("GITHUB_TOKEN", output.getvalue())

    def test_duplicate_unknown_and_noncanonical_args_block_without_reading(self):
        variants = [
            self.args() + ["--retention-id", RETENTION],
            ["installation-evidence-query", "--retention-id", RETENTION,
             "--source-sha", SOURCE],
            self.args() + ["--path", "/tmp"],
            ["installation-evidence-query", "--source-sha", "B" * 40,
             "--retention-id", RETENTION],
            ["installation-evidence-query", "--source-sha", SOURCE,
             "--retention-id", RETENTION + ";id"],
        ]
        with patch.object(installer, "_installation_evidence_readonly",
                          side_effect=AssertionError("unexpected query")):
            for argv in variants:
                with self.subTest(argv=argv), contextlib.redirect_stdout(io.StringIO()) as output, \
                     contextlib.redirect_stderr(io.StringIO()):
                    try:
                        code = installer.main(argv)
                    except SystemExit as raised:  # argparse refuses unknown flag
                        code = raised.code
                    self.assertNotEqual(code, 0)
                    self.assertNotIn("installationComplete\":true", output.getvalue())

    def test_fail_closed_report_has_no_secrets_or_authority(self):
        with patch.object(installer, "_installation_evidence_readonly",
                          side_effect=ReleaseContractError("private source SECRET")):
            with contextlib.redirect_stdout(io.StringIO()) as output:
                self.assertEqual(installer.main(self.args()), 1)
        text = output.getvalue()
        self.assertIn('"outcome":"BLOCKED"', text)
        self.assertIn('"installationComplete":false', text)
        self.assertNotIn("SECRET", text)
        self.assertNotIn("sourceSha", text)
        self.assertNotIn("retentionId", text)

    def test_readonly_entry_requires_fixed_bootstrap_root(self):
        with patch.object(installer, "_bootstrap_invocation",
                          side_effect=ReleaseContractError("root bootstrap required")), \
             patch.object(installer, "_private_session",
                          side_effect=AssertionError("opened private storage")):
            with self.assertRaises(ReleaseContractError):
                installer._installation_evidence_readonly(RETENTION, SOURCE)


class ManagerOnlyReadTests(unittest.TestCase):
    def test_jammy_collected_unit_preserves_raw_bytes_for_both_modes(self):
        fields = jammy_not_found()
        self.assertEqual(len(fields), 34)
        self.assertEqual(len(installer.INSTALL_TASK_KEYS), 41)
        # All absent, each individually returned empty, and all returned empty.
        shapes = [fields, manager_fields()]
        shapes += [{**fields, key: ""} for key in JAMMY_MISSING]
        for values in shapes:
            raw = wire(values)
            for manual in (False, True):
                with self.subTest(count=len(values), manual=manual), \
                     patch.object(installer, "_bounded_host_client", return_value=raw) as host:
                    self.assertEqual(installer._installation_query_manager(
                        SOURCE, RETENTION, INVOCATION, manual=manual), (raw, False))
                host.assert_called_once()
                self.assertEqual(host.call_args.args[0],
                                 installer._installation_task_show_args(RETENTION))

    def test_collected_unit_missing_base_or_contradictory_properties_block(self):
        initial = jammy_not_found()
        variants = [wire({key: value for key, value in initial.items() if key != missing})
                    for missing in initial]
        variants += [wire({**initial, key: value}) for key, value in (
            ("LoadState", "masked"), ("ActiveState", "active"), ("SubState", "running"),
            ("Transient", "yes"), ("Type", "oneshot"), ("InvocationID", INVOCATION))]
        variants += [wire({**initial, key: "foreign"}) for key in JAMMY_MISSING]
        variants += [wire(initial) + "Unknown=x\n", wire(initial) + "InvocationID=\n",
                     wire(initial) + "ExecStart=\nExecStart=\n"]
        for raw in variants:
            with self.subTest(raw=raw), \
                 patch.object(installer, "_bounded_host_client", return_value=raw), \
                 self.assertRaises(ReleaseContractError):
                installer._installation_query_manager(SOURCE, RETENTION, INVOCATION)

    def test_loaded_manager_never_accepts_unverified_missing_properties(self):
        initial = manager_fields(loaded=True)
        for missing in initial:
            raw = wire({key: value for key, value in initial.items() if key != missing})
            with self.subTest(missing=missing), \
                 patch.object(installer, "_bounded_host_client", return_value=raw), \
                 self.assertRaises(ReleaseContractError):
                installer._installation_query_manager(SOURCE, RETENTION, INVOCATION)

    def test_loaded_jammy_manager_verifies_typed_arrays_and_preserves_raw_observation(self):
        for manual in (False, True):
            initial = manager_fields(loaded=True)
            if manual:
                initial["ExecStart"] = initial["ExecStart"].replace("installation-run", "installation-manual-run")
                initial["ExecStopPost"] = initial["ExecStopPost"].replace("installation-cleanup", "installation-manual-cleanup")
            sparse, replies = task_context.jammy_shape(wire(initial), RETENTION)
            with self.subTest(manual=manual), patch.object(installer, "_bounded_host_client",
                    side_effect=[sparse, *replies]) as host:
                self.assertEqual(installer._installation_query_manager(
                    SOURCE, RETENTION, INVOCATION, manual=manual), (sparse, True))
                self.assertEqual(host.call_count, 8)
                self.assertEqual(len({call.kwargs["deadline"] for call in host.call_args_list}), 1)

    def test_loaded_jammy_history_rejects_nonempty_array_and_generation_drift(self):
        sparse, replies = task_context.jammy_shape(wire(manager_fields(loaded=True)),
                                                    RETENTION, ("ExecStop",))
        for answers in (
            [sparse, replies[0], "a(sasbttttuii) 1 /bin/false\n"],
            [sparse, *replies[:-1], sparse.replace(INVOCATION, "f" * 32)],
            [sparse, replies[0], ReleaseContractError("bus unavailable")],
            [sparse.replace("LoadState=loaded", "LoadState=not-found"), *replies],
        ):
            with patch.object(installer, "_bounded_host_client", side_effect=answers), \
                 self.assertRaises(ReleaseContractError):
                installer._installation_query_manager(SOURCE, RETENTION, INVOCATION)

    def test_absent_collected_unit_is_unknown_not_success(self):
        with patch.object(installer, "_bounded_host_client",
                          return_value=wire(manager_fields())) as host:
            raw, loaded = installer._installation_query_manager(SOURCE, RETENTION, INVOCATION)
        self.assertFalse(loaded)
        self.assertIn("LoadState=not-found", raw)
        host.assert_called_once()
        self.assertEqual(host.call_args.args[0],
                         installer._installation_task_show_args(RETENTION))

    def test_loaded_matching_inactive_unit_does_not_prove_clean_exit(self):
        with patch.object(installer, "_bounded_host_client",
                          return_value=wire(manager_fields(loaded=True))):
            _, loaded = installer._installation_query_manager(SOURCE, RETENTION, INVOCATION)
        self.assertTrue(loaded)

    def test_loading_live_foreign_replaced_or_duplicate_unit_fails_closed(self):
        initial = manager_fields(loaded=True)
        cases = [
            {"ActiveState": "activating"},
            {"InvocationID": "f" * 32},
            {"ExecStart": "/bin/sh -c id"},
            {"Transient": "no"},
            {"Type": "simple"},
        ]
        for changes in cases:
            with self.subTest(changes=changes), \
                 patch.object(installer, "_bounded_host_client",
                              return_value=wire({**initial, **changes})), \
                 self.assertRaises(ReleaseContractError):
                installer._installation_query_manager(SOURCE, RETENTION, INVOCATION)
        with patch.object(installer, "_bounded_host_client",
                          return_value=wire(initial) + "LoadState=loaded\n"), \
             self.assertRaises(ReleaseContractError):
            installer._installation_query_manager(SOURCE, RETENTION, INVOCATION)


class ExistingOwnerFixtureTests(unittest.TestCase):
    """Real protected-directory fixture with existing owner checks; no VM or cloud."""

    def setUp(self):
        self.flow = bound.BoundCompleteInstallationTests()
        self.flow.setUp()
        self.addCleanup(self.flow.doCleanups)
        self.flow.observe()

    def query(self):
        with patch.object(installer, "_installation_query_manager",
                          return_value=("LoadState=not-found\n", False)), \
             patch.object(installer, "_private_write", side_effect=AssertionError("write")), \
             patch.object(installer, "_installation_record_write", side_effect=AssertionError("write")), \
             patch.object(installer, "_installation_task_submit", side_effect=AssertionError("submit")):
            return installer._installation_evidence_readonly(
                self.flow.materials.identity, self.flow.sha, fetch=self.flow.materials.case.fetch)

    def test_same_generation_post_marker_clear_yields_structural_observation_only(self):
        report = self.query()
        self.assertEqual(report["outcome"], "STRUCTURALLY_CONSISTENT_UNDER_PRIVILEGED_READ")
        self.assertEqual(report["requestedSourceSha"], self.flow.sha)
        self.assertTrue(report["maintenanceMarkerAbsentAtRead"])
        self.assertTrue(report["privilegedOriginalsStructurallyMatched"])
        self.assertFalse(report["managerUnitLoaded"])
        for key in ("managerHistoricalCleanExitProven", "verificationFactsRecomputed",
                    "awsOriginAuthenticated", "offHostRestoreProven", "installationComplete",
                    "canExecute", "readyToInstall", "restoreProven"):
            self.assertIs(report[key], False)

    def test_collected_jammy_manager_runs_real_parser_during_originals_read(self):
        raw = wire(jammy_not_found())
        with patch.object(installer, "_bounded_host_client", return_value=raw) as host, \
             patch.object(installer, "_private_write", side_effect=AssertionError("write")), \
             patch.object(installer, "_installation_record_write", side_effect=AssertionError("write")), \
             patch.object(installer, "_installation_task_submit", side_effect=AssertionError("submit")):
            report = installer._installation_evidence_readonly(
                self.flow.materials.identity, self.flow.sha, fetch=self.flow.materials.case.fetch)
        self.assertGreaterEqual(host.call_count, 2)
        for call in host.call_args_list:
            self.assertEqual(call.args[0], installer._installation_task_show_args(self.flow.materials.identity))
        self.assertEqual(report["outcome"], "STRUCTURALLY_CONSISTENT_UNDER_PRIVILEGED_READ")
        self.assertTrue(report["privilegedOriginalsStructurallyMatched"])
        self.assertFalse(report["managerUnitLoaded"])
        for key in ("managerHistoricalCleanExitProven", "verificationFactsRecomputed",
                    "awsOriginAuthenticated", "offHostRestoreProven", "installationComplete",
                    "canExecute", "readyToInstall", "restoreProven"):
            self.assertIs(report[key], False)

    def test_same_source_partial_or_foreign_record_blocks(self):
        path = self.flow.association()
        original = path.read_bytes()
        for replacement in (original + b"x", b'{}\n'):
            path.write_bytes(replacement)
            with self.subTest(raw=replacement[:30]), self.assertRaises(
                    (ReleaseContractError, ValueError)):
                self.query()
        path.write_bytes(original)

    def test_tampered_preclear_completion_blocks_without_success(self):
        path = self.flow.complete.path()
        original = path.read_bytes()
        path.write_bytes(original.replace(b'"installationComplete":false',
                                          b'"installationComplete":true'))
        with self.assertRaises(ReleaseContractError):
            self.query()

    def test_manager_changes_during_read_block_observation(self):
        with patch.object(installer, "_installation_query_manager", side_effect=[
                ("LoadState=not-found\n", False), ("LoadState=loaded\n", True)]), \
             self.assertRaises(ReleaseContractError):
            installer._installation_evidence_readonly(
                self.flow.materials.identity, self.flow.sha,
                fetch=self.flow.materials.case.fetch)

    def test_marker_present_blocks_before_materials_query(self):
        marker = self.flow.gate.marker
        marker.write_bytes(b'{}\n')
        marker.chmod(0o600)
        with self.assertRaises(ReleaseContractError):
            self.query()

    def test_second_transaction_blocks_without_choosing_latest(self):
        runs = self.flow.gate.namespace
        self.assertTrue(runs.is_dir())
        another = runs / ("f" * 64)
        another.mkdir(mode=0o700)
        with self.assertRaises(ReleaseContractError):
            self.query()


if __name__ == "__main__":
    unittest.main()
