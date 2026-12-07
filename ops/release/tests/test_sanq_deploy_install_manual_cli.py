"""D3-A regression: isolated loader and local attempt guard, no real SSH/AWS."""
import contextlib
import datetime as dt
import io
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_install as observer
import sanq_install_attempt as attempts
import sanq_install_frames as frames
import sanq_install_live as live
import sanq_install_manual_cli as cli
import sanq_install_manual_live_peer as peer
import test_sanq_deploy_install_frames as ff
import test_sanq_deploy_install_live as fixtures

SCRIPT = Path(cli.__file__).resolve()
EXIT_REPORT = {"schemaVersion": 1, "kind": "sanq-install-live-transport-observation",
               "outcome": "SSH_CHILD_EXIT_ZERO_OBSERVED", "liveTransportExitObserved": True,
               **{key: False for key in cli.FALSE_FLAGS}}


def stamp(moment):
    return moment.isoformat(timespec="microseconds").replace("+00:00", "Z")


def arguments(directory="/private/offhost", start="2026-12-05T14:00:00.000000Z",
              end="2026-12-05T14:30:00.000000Z"):
    return ["submit-manual", "--source-sha", ff.SRC, "--retention-id", ff.RET,
            "--offhost-directory", directory, "--window-start-utc", start,
            "--window-end-utc", end]


class EntryTests(unittest.TestCase):
    def test_fixed_launcher_and_old_observer_remain_distinct(self):
        launcher = SCRIPT.with_name("sanq-install-manual.sh").read_text()
        self.assertIn("/Library/Frameworks/Python.framework/Versions/3.14/bin/python3.14", launcher)
        self.assertIn("-I -S -B -X pycache_prefix=/dev/null", launcher)
        self.assertIn('"$SCRIPT_DIR/sanq_install_manual_cli.py" "$@"', launcher)
        self.assertNotIn("sudo", launcher.split("exec ", 1)[1])
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            observer._operation(arguments())

    def test_parser_only_accepts_exact_named_manual_operation_and_arguments(self):
        args = cli._arguments(arguments())
        self.assertEqual((args.source_sha, args.retention_id), (ff.SRC, ff.RET))
        invalid = [arguments() + ["--source-sha", ff.SRC],
                   arguments() + ["--host", "evil"],
                   arguments() + ["--auto-approve"],
                   arguments() + ["--mode", "legacy"],
                   arguments() + ["--reply", "/tmp/reply"],
                   ["submit", *arguments()[1:]],
                   ["submit-manual", *arguments()[1:3], "--retention", ff.RET, *arguments()[5:]],
                   arguments()[:2] + ["F" * 40] + arguments()[3:]]
        for argv in invalid:
            with self.subTest(argv=argv), contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                cli._arguments(argv)

    def test_isolated_real_help_ignores_cwd_and_pythonpath(self):
        with tempfile.TemporaryDirectory() as d:
            directory = Path(d)
            for name in (*cli.SIBLINGS, "sanq_deploy"):
                (directory / (name + ".py")).write_text("raise RuntimeError('WRONG MODULE')\n")
            env = {**os.environ, "PYTHONPATH": d}
            run = subprocess.run([sys.executable, "-I", "-S", "-B", "-X", "pycache_prefix=/dev/null",
                str(SCRIPT), "--help"], cwd=d, env=env, capture_output=True, text=True, timeout=15)
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertIn("submit-manual", run.stdout)
            self.assertNotIn("WRONG MODULE", run.stderr)
            self.assertFalse((directory / "__pycache__").exists())

    def test_isolated_module_instances_and_search_path_are_exact(self):
        code = (
            "import importlib.util,sys\n"
            "spec=importlib.util.spec_from_file_location('entry',sys.argv[1])\n"
            "entry=importlib.util.module_from_spec(spec); spec.loader.exec_module(entry)\n"
            "before=list(sys.path); m=entry._load_modules()\n"
            "assert before==sys.path\n"
            "assert m['sanq_install'].transport is m['sanq_install_live'].transport\n"
            "assert m['sanq_install_manual_live_peer'].attempts is m['sanq_install_attempt']\n"
            "assert m['sanq_install_manual_operator'].evidence is m['sanq_install_evidence']\n"
            "assert m['sanq_install_manual_admission'].frames is m['sanq_install_frames']\n"
            "try: entry._load_modules()\n"
            "except RuntimeError: pass\n"
            "else: raise AssertionError('duplicate load accepted')\n"
        )
        run = subprocess.run([sys.executable, "-I", "-S", "-B", "-c", code, str(SCRIPT)],
                             capture_output=True, text=True, timeout=15)
        self.assertEqual(run.returncode, 0, run.stderr)

    def test_nonisolated_launcher_refuses_even_help(self):
        run = subprocess.run([sys.executable, "-S", "-B", str(SCRIPT), "--help"],
                             capture_output=True, text=True, timeout=15)
        self.assertNotEqual(run.returncode, 0)
        self.assertNotIn("usage:", run.stdout)

    def test_nonmac_active_entry_rejects_before_profile_or_peer(self):
        transport = observer.transport
        modules = {"sanq_deploy": transport, "sanq_install_manual_live_peer": peer,
                   "sanq_install_attempt": attempts}
        with (mock.patch.object(cli, "sys", SimpleNamespace(platform="linux", stderr=io.StringIO())),
              mock.patch.object(transport, "_profile") as profile,
              mock.patch.object(peer, "run_manual_session") as run,
              contextlib.redirect_stdout(io.StringIO()) as out):
            self.assertEqual(cli._run(cli._arguments(arguments()), modules), 1)
        profile.assert_not_called()
        run.assert_not_called()
        self.assertFalse(json.loads(out.getvalue())["launchBoundaryReached"])


@unittest.skipIf(os.geteuid() == 0, "local guard requires an unprivileged operator")
class AttemptTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.home = Path(self.temp.name).resolve()
        self.directory = self.home / "offhost"
        self.directory.mkdir(mode=0o700)
        self.target = {**fixtures.fake_target(), "home": self.home,
                       "directory": self.home / ".sanq-deploy"}
        now = dt.datetime.now(dt.timezone.utc)
        self.start, self.end = stamp(now-dt.timedelta(minutes=1)), stamp(now+dt.timedelta(minutes=10))
        self.raw = frames._canonical(ff.target())

    def attempt(self, *, source=ff.SRC, directory=None, start=None, end=None):
        return attempts.Attempt(self.target, source, ff.RET,
            str(self.directory) if directory is None else directory,
            window_start_utc=self.start if start is None else start,
            window_end_utc=self.end if end is None else end)

    def bind(self, attempt):
        attempt.bind(frames.Review(attempt.source, ff.RET, self.raw, manual_protocol=True))
        return attempt

    def test_durable_attempt_bound_to_target_and_retention_across_new_review(self):
        a = self.bind(self.attempt())
        self.assertFalse(a.root.exists())
        a.consume()
        path = a.root / a.leaf
        original = path.read_bytes()
        value = frames._frame(original, 32768)
        self.assertEqual(value["targetInputSha256"], a.review.target_sha)
        self.assertEqual(value["offHostDirectory"], str(self.directory))
        self.assertEqual(value["retentionId"], ff.RET)
        self.assertEqual(value["windowStartUtc"], self.start)
        self.assertEqual(value["windowEndUtc"], self.end)
        self.assertEqual(path.stat().st_mode & 0o777, 0o600)
        self.assertEqual(a.root.stat().st_mode & 0o777, 0o700)
        self.assertFalse(value["remoteLaunchProven"])
        self.assertFalse(value["canExecute"])
        a.before_launch()
        with self.assertRaises(frames.FrameRejected):
            a.before_launch()
        # Different source or fresh process/review cannot reopen same slot.
        b = self.bind(self.attempt(source="f" * 40))
        with self.assertRaises(FileExistsError):
            b.consume()
        self.assertEqual(path.read_bytes(), original)
        self.assertFalse(b.launch_boundary_reached)

    def test_existing_partial_original_and_symlink_are_not_replaced(self):
        a = self.bind(self.attempt())
        a.root.mkdir(mode=0o700)
        path = a.root / a.leaf
        path.write_bytes(b"partial")
        path.chmod(0o600)
        with self.assertRaises(FileExistsError):
            a.consume()
        self.assertEqual(path.read_bytes(), b"partial")
        path.unlink()  # fixture only, never a client operation
        path.symlink_to(self.directory)
        b = self.bind(self.attempt())
        with self.assertRaises(FileExistsError):
            b.consume()
        self.assertTrue(path.is_symlink())

    def test_attempt_root_symlink_is_rejected(self):
        a = self.bind(self.attempt())
        a.root.symlink_to(self.directory)
        with self.assertRaises((frames.FrameRejected, OSError)):
            a.consume()
        self.assertFalse(a.launch_boundary_reached)
        self.assertEqual(list(self.directory.iterdir()), [])

    def test_sync_failure_preserves_unknown_original_and_does_not_launch(self):
        a = self.bind(self.attempt())
        real_fsync = os.fsync
        def fsync(fd):
            if stat.S_ISREG(os.fstat(fd).st_mode):
                raise OSError("modeled uncertain sync")
            return real_fsync(fd)
        # Inject exactly at create-only file retention, after file creation.
        with mock.patch.object(attempts.admission.os, "fsync", side_effect=fsync):
            with self.assertRaises(OSError):
                a.consume()
        self.assertTrue(a.consumed)
        self.assertFalse(a.durable)
        self.assertTrue((a.root / a.leaf).exists())
        self.assertFalse(a.launch_boundary_reached)

    def test_changed_record_or_offhost_directory_blocks_launch(self):
        a = self.bind(self.attempt())
        a.consume()
        path = a.root / a.leaf
        path.write_bytes(a.raw + b" ")
        with self.assertRaises(frames.FrameRejected):
            a.before_launch()
        self.assertFalse(a.launch_boundary_reached)
        b = self.bind(self.attempt())
        self.directory.rename(self.home / "old-offhost")
        self.directory.mkdir(mode=0o700)
        with self.assertRaises(frames.FrameRejected):
            b.consume()

    def test_expired_window_and_overlapping_private_paths_reject_before_record(self):
        now = dt.datetime.now(dt.timezone.utc)
        for kw in ({"start": stamp(now-dt.timedelta(hours=2)), "end": stamp(now-dt.timedelta(hours=1))},
                   {"directory": str(self.home)}, {"directory": str(self.home / ".sanq-install-attempts")},
                   {"start": "2026-12-05T14:00:00Z"}):
            with self.subTest(kw=kw), self.assertRaises(frames.FrameRejected):
                self.attempt(**kw)
        self.assertFalse((self.home / attempts.ROOT_NAME).exists())

    def peer_session(self, attempt, *, decline=False, changed=False, expire=False):
        fd, writer = os.pipe()
        os.set_blocking(fd, False)
        self.addCleanup(os.close, fd)
        self.addCleanup(os.close, writer)
        @contextlib.contextmanager
        def open_model(*args, **kwargs):
            if expire:
                attempt.end = stamp(dt.datetime.now(dt.timezone.utc)-dt.timedelta(seconds=1))
            kwargs["before_launch"]()
            yield object()
        raw = [self.raw, self.raw + b" " if changed else self.raw]
        with (mock.patch.object(peer, "sys", SimpleNamespace(platform="darwin")),
              mock.patch.object(peer, "_terminal", return_value=contextlib.nullcontext(fd)),
              mock.patch.object(peer.observer, "_target_bytes", side_effect=raw),
              mock.patch.object(peer.operator, "_prompt", side_effect=frames.FrameRejected("decline") if decline else None),
              mock.patch.object(live, "open_live", side_effect=open_model) as opening,
              mock.patch.object(peer, "observe_manual_session", return_value=EXIT_REPORT) as observe):
            if decline or changed or expire:
                with self.assertRaises(frames.FrameRejected):
                    peer.run_manual_session(self.target, ff.SRC, ff.RET, str(self.directory),
                        window_start_utc=self.start, window_end_utc=self.end, attempt=attempt)
                observe.assert_not_called()
                if decline:
                    opening.assert_not_called()
            else:
                result = peer.run_manual_session(self.target, ff.SRC, ff.RET, str(self.directory),
                    window_start_utc=self.start, window_end_utc=self.end, attempt=attempt)
                self.assertEqual(result, EXIT_REPORT)
                observe.assert_called_once()

    def test_decline_before_start_never_consumes_slot(self):
        a = self.attempt()
        self.peer_session(a, decline=True)
        self.assertFalse(a.consumed)
        self.assertFalse(a.root.exists())

    def test_start_persists_before_launch_boundary(self):
        a = self.attempt()
        self.peer_session(a)
        self.assertTrue(a.durable)
        self.assertTrue(a.launch_boundary_reached)

    def test_target_change_before_popen_preserves_attempt_but_blocks_launch(self):
        a = self.attempt()
        self.peer_session(a, changed=True)
        self.assertTrue(a.durable)
        self.assertFalse(a.launch_boundary_reached)

    def test_window_expiry_after_agent_selection_blocks_launch(self):
        a = self.attempt()
        self.peer_session(a, expire=True)
        self.assertTrue(a.durable)
        self.assertFalse(a.launch_boundary_reached)

    def test_transport_invokes_guard_after_agent_and_before_popen(self):
        review = frames.Review(ff.SRC, ff.RET, self.raw, manual_protocol=True)
        events = []
        @contextlib.contextmanager
        def agent(*args):
            events.append("agent")
            yield None
        def guard():
            events.append("guard")
            raise frames.FrameRejected("expired")
        with (mock.patch.object(live, "sys", SimpleNamespace(platform="darwin")),
              mock.patch.object(live.transport, "_environment", return_value={}),
              mock.patch.object(live.transport, "_agent_identity", side_effect=agent),
              mock.patch.object(live.subprocess, "Popen") as launch):
            with self.assertRaises(frames.FrameRejected), live.open_live(
                    self.target, ff.SRC, ff.RET, review, manual=True, before_launch=guard):
                self.fail("unexpected launch")
            launch.assert_not_called()
        self.assertEqual(events, ["agent", "guard"])


class ReadbackTests(unittest.TestCase):
    def setUp(self):
        self.args = cli._arguments(arguments())
        self.raw = frames._canonical(ff.target())
        self.review = frames.Review(ff.SRC, ff.RET, self.raw, manual_protocol=True)
        self.review.phase = 3
        self.review.installation = ff.INSTALL
        self.review.offhost_ack_sha = "e" * 64
        self.attempt = SimpleNamespace(review=self.review, launch_boundary_reached=True,
                                       verify=mock.Mock(), consumed=True, durable=True)
        self.modules = {"sanq_deploy": observer.transport, "sanq_install": observer,
                        "sanq_install_frames": frames, "sanq_install_attempt": attempts,
                        "sanq_install_manual_live_peer": peer}
        self.target = fixtures.fake_target()
        self.value = {"schemaVersion": 2, "admissionMode": frames.MANUAL_METHOD,
            "kind": "sanq-minimal-install-privileged-read-observation",
            "outcome": "STRUCTURALLY_CONSISTENT_UNDER_PRIVILEGED_READ",
            "requestedSourceSha": ff.SRC, "retentionId": ff.RET,
            "installationId": ff.INSTALL, "preclearCompletionSha256": "d" * 64,
            "privilegedOriginalsStructurallyMatched": True, "maintenanceMarkerAbsentAtRead": True,
            "managerUnitLoaded": False, "managerHistoricalCleanExitProven": False,
            "verificationFactsRecomputed": False, "awsOriginAuthenticated": False,
            "offHostRestoreProven": False, **{key: False for key in cli.FALSE_FLAGS}}

    def read(self, value=None, *, report=EXIT_REPORT, code=0):
        raw = frames._canonical(self.value if value is None else value).decode("ascii")
        with (mock.patch.object(observer, "_target_bytes", return_value=self.raw),
              mock.patch.object(observer.transport, "_execute", return_value=(code, raw, "")) as execute):
            result = cli._readback(self.args, self.target, self.attempt, report, self.modules)
        execute.assert_called_once()
        operation = execute.call_args.args[1]
        self.assertEqual(operation["command"], "installation-evidence-query")
        self.assertEqual(operation["sourceSha"], ff.SRC)
        self.assertEqual(operation["retentionId"], ff.RET)
        return result

    def test_readback_exact_same_installation_is_non_authoritative(self):
        result = self.read()
        self.assertEqual(result, self.value)
        for key in cli.FALSE_FLAGS:
            self.assertIs(result[key], False)

    def test_wrong_installation_legacy_or_authority_claim_rejected(self):
        old = dict(self.value, schemaVersion=1)
        del old["admissionMode"]
        for value in (old, dict(self.value, installationId="f" * 64),
                      dict(self.value, requestedSourceSha="f" * 40),
                      dict(self.value, installationComplete=True)):
            with self.subTest(value=value), self.assertRaises((frames.FrameRejected, observer.transport.ClientError)):
                self.read(value)
        with self.assertRaises(frames.FrameRejected):
            self.read(code=1)

    def test_bad_exit_does_not_issue_readback(self):
        with mock.patch.object(observer.transport, "_execute") as query:
            for report in (None, dict(EXIT_REPORT, installationComplete=True),
                           dict(EXIT_REPORT, liveTransportExitObserved=1)):
                with self.assertRaises(frames.FrameRejected):
                    cli._readback(self.args, self.target, self.attempt, report, self.modules)
            query.assert_not_called()

    def run_model(self, *, interrupt=False, bad_readback=False):
        transport = observer.transport
        result = frames._canonical(self.value).decode("ascii")
        with (mock.patch.object(cli, "sys", SimpleNamespace(platform="darwin", implementation=SimpleNamespace(name="cpython"),
                    version_info=(3, 14), stderr=io.StringIO())),
              mock.patch.object(cli.os, "geteuid", return_value=1000),
              mock.patch.object(transport, "_signals", return_value=contextlib.nullcontext()),
              mock.patch.object(transport, "_profile", return_value=contextlib.nullcontext(self.target)),
              mock.patch.object(attempts, "Attempt", return_value=self.attempt),
              mock.patch.object(peer, "run_manual_session", return_value=EXIT_REPORT,
                                side_effect=transport.ClientInterrupted(2) if interrupt else None) as run,
              mock.patch.object(observer, "_target_bytes", return_value=self.raw),
              mock.patch.object(transport, "_execute", return_value=(1 if bad_readback else 0, result, "SECRET")) as query,
              contextlib.redirect_stdout(io.StringIO()) as out):
            rc = cli._run(self.args, self.modules)
        run.assert_called_once()
        self.assertEqual(query.call_count, 0 if interrupt else 1)
        self.assertNotIn("SECRET", out.getvalue())
        return rc, json.loads(out.getvalue())

    def test_valid_exit_and_readback_return_observation_not_success(self):
        rc, report = self.run_model()
        self.assertEqual(rc, 0)
        self.assertTrue(report["privilegedEvidenceMatched"])
        self.assertFalse(report["installationComplete"])

    def test_failed_readback_retains_exit_observation_and_unknown(self):
        rc, report = self.run_model(bad_readback=True)
        self.assertEqual(rc, 1)
        self.assertTrue(report["sshChildExitZeroObserved"])
        self.assertTrue(report["localAttemptConsumedOrUnknown"])
        self.assertFalse(report["privilegedEvidenceMatched"])

    def test_signal_never_queries_or_retries(self):
        rc, report = self.run_model(interrupt=True)
        self.assertEqual(rc, 130)
        self.assertTrue(report["launchBoundaryReached"])
        self.assertFalse(report["sshChildExitZeroObserved"])
        self.assertFalse(report["installationComplete"])


if __name__ == "__main__":
    unittest.main()
