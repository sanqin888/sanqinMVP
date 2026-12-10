"""Private manual transport over local pipes and PTYs; no SSH or AWS."""
import contextlib
import datetime as dt
import errno
import io
import os
from pathlib import Path
import pty
import subprocess
import sys
import tempfile
import time
import tty
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_install as public
import sanq_install_frames as frames
import sanq_install_live as live
import sanq_install_manual_live_peer as manual
import sanq_install_manual_operator as operator
import sanq_install_sudoers as sudoers
import test_sanq_deploy_install_manual_protocol as protocol
import test_sanq_deploy_install_live as fixtures
import test_sanq_deploy_install_status as status
import test_sanq_deploy_install_frames as ff
import test_sanq_deploy_install_evidence as ef


class PrivateIdentityTests(unittest.TestCase):
    def test_exact_manual_operation_is_distinct_from_legacy_grant(self):
        old = live.fixed_operation(ff.SRC, ff.RET)
        new = live.fixed_operation(ff.SRC, ff.RET, manual=True)
        self.assertEqual(new["remote"], old["remote"].replace(
            " installation-submit ", " installation-manual-submit "))
        self.assertNotEqual(new["command"], old["command"])
        self.assertEqual(live.live_ssh_argv(fixtures.fake_target(), new)[-1], new["remote"])
        self.assertEqual(new["remote"], "/usr/bin/sudo -n -- " +
                         sudoers.fixed_command(ff.SRC, ff.RET, "manual-submit"))
        self.assertNotIn(sudoers.fixed_command(ff.SRC, ff.RET, "submit"),
                         sudoers.render(ff.SRC, ff.RET, "manual-submit"))
        with self.assertRaises(frames.FrameRejected):
            live.live_ssh_argv(fixtures.fake_target(), dict(old, remote=new["remote"]))

    def test_public_cli_still_cannot_submit(self):
        for verb in ("submit", "manual-submit", "installation-manual-submit"):
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                public._operation([verb, "--source-sha", ff.SRC, "--retention-id", ff.RET])

    def test_status_only_accepts_complete_matching_manager_pair(self):
        old = status.manager(loaded=True)
        new = old.replace("installation-run", "installation-manual-run").replace(
            "installation-cleanup", "installation-manual-cleanup")
        self.assertEqual(public._observation(status.operation(), old)["schemaVersion"], 1)
        result = public._observation(status.operation(), new)
        self.assertEqual(result["schemaVersion"], 2)
        self.assertEqual(result["admissionMode"], frames.MANUAL_METHOD)
        self.assertFalse(result["canExecute"])
        with self.assertRaises(public.transport.ClientError):
            public._observation(status.operation(), new.replace(
                "installation-manual-cleanup", "installation-cleanup"))

    def test_ambiguous_launch_consumes_manual_review_before_popen(self):
        review = frames.Review(ff.SRC, ff.RET, frames._canonical(ff.target()), manual_protocol=True)
        target = fixtures.fake_target()
        with (mock.patch.object(live.sys, "platform", "darwin"),
              mock.patch.object(live.os, "geteuid", return_value=1000),
              mock.patch.object(live.transport, "_environment", side_effect=OSError("unavailable")),
              mock.patch.object(live.subprocess, "Popen") as launch):
            with self.assertRaises(OSError), live.open_live(target, ff.SRC, ff.RET, review, manual=True):
                self.fail("launch")
            self.assertTrue(review.manual_live_attempted)
            with self.assertRaises(frames.FrameRejected), live.open_live(target, ff.SRC, ff.RET, review, manual=True):
                self.fail("retry")
            launch.assert_not_called()


class BoundedInputTests(unittest.TestCase):
    def _pty_pair(self):
        master, slave = pty.openpty()
        self.addCleanup(os.close, master)
        self.addCleanup(os.close, slave)
        self.assertTrue(os.isatty(slave))
        tty.setraw(slave)
        for fd in (master, slave):
            os.set_blocking(fd, False)
        return master, slave

    def test_real_pty_read_write_without_default_selector(self):
        master, slave = self._pty_pair()
        deadline = time.monotonic() + 5
        guard = lambda: deadline - time.monotonic()
        terminal = manual._BoundedText(slave, slave, guard)
        operator_side = manual._BoundedText(master, master, guard)
        # Reproduce the unavailable Darwin default backend even on Linux.
        # Both sides still perform actual nonblocking IO on the PTY pair.
        with mock.patch.object(manual.selectors, "DefaultSelector",
                               side_effect=OSError(errno.EINVAL, "TTY unsupported")) as default:
            self.assertEqual(terminal.write("TTY-PROBE\n"), len("TTY-PROBE\n"))
            self.assertEqual(operator_side.readline(128), "TTY-PROBE\n")
            self.assertEqual(operator_side.write("ACK\n"), len("ACK\n"))
            self.assertEqual(terminal.readline(128), "ACK\n")
            default.assert_not_called()

    def test_real_pty_no_input_expires_shared_deadline(self):
        _, slave = self._pty_pair()
        deadline = time.monotonic() + 0.1
        terminal = manual._BoundedText(slave, slave, lambda: deadline - time.monotonic())
        with self.assertRaises(frames.FrameRejected):
            terminal.readline(128)
        self.assertGreaterEqual(time.monotonic(), deadline)
        # A subsequent write cannot start a fresh budget.
        with self.assertRaises(frames.FrameRejected):
            terminal.write("late\n")

    def test_eof_control_bytes_and_overlong_line_rejected(self):
        for payload in (b"", b"bad\x00\n", b"a" * 128):
            with self.subTest(payload=payload):
                r, w = os.pipe()
                os.set_blocking(r, False)
                os.set_blocking(w, False)
                try:
                    if payload:
                        os.write(w, payload)
                    terminal = manual._BoundedText(r, w, lambda: 5)
                    os.close(w)
                    w = None
                    with self.assertRaises(frames.FrameRejected):
                        terminal.readline(128)
                finally:
                    os.close(r)
                    if w is not None:
                        os.close(w)

    def test_expired_guard_rejects_even_ready_input(self):
        r, w = os.pipe()
        self.addCleanup(os.close, r)
        self.addCleanup(os.close, w)
        os.set_blocking(r, False)
        os.set_blocking(w, False)
        os.write(w, b"READY\n")
        with self.assertRaises(frames.FrameRejected):
            manual._BoundedText(r, w, lambda: 0).readline(128)


@unittest.skipIf(os.geteuid() == 0, "Mac originals require unprivileged storage")
class ManualPipeTests(unittest.TestCase):
    def setUp(self):
        self.model = protocol.ManualProtocolTests()
        self.model.setUp()
        self.addCleanup(self.model.doCleanups)
        self.fixture = self.model.local.fixture
        self.raw = self.model.approve()
        self.transfer = frames._canonical(self.model.transfer(self.raw))
        self.target_raw = frames._canonical(ff.target())
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name).resolve()
        for name, raw in zip(operator.INPUTS, self.fixture.raw_aws()):
            path = self.directory / name
            path.write_bytes(raw)
            path.chmod(0o600)
        self.now = dt.datetime.fromisoformat(ef.SENT.replace("Z", "+00:00"))
        self.review = frames.Review(ff.SRC, ff.RET, self.target_raw, manual_protocol=True)

    def channel(self):
        requests = [frames._canonical(ff.first()), frames._canonical(self.model.request), self.transfer]
        process = subprocess.Popen([sys.executable, "-c", fixtures.child_source(requests)],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            close_fds=True, start_new_session=True)
        def cleanup():
            live.transport._stop_local(process)
            for f in (process.stdin, process.stdout, process.stderr):
                if not f.closed:
                    f.close()
        self.addCleanup(cleanup)
        return live.LiveChannel(process, fixtures.fake_target(), self.review, manual=True)

    def terminal(self, decision):
        r, w = os.pipe()
        self.addCleanup(os.close, r)
        os.set_blocking(r, False)
        digest = protocol.sha(self.model.local.raw)
        os.write(w, ("READY " + ff.CHALLENGE + " " + self.fixture.observed_at + "\n"
                     + "WITNESS " + digest + "\n" + decision + " " + digest + "\n").encode())
        os.close(w)
        # A local temporary file avoids output-pipe backpressure in this fixture.
        output = tempfile.TemporaryFile()
        self.addCleanup(output.close)
        # Selectors on regular files are not portable; only the output is modeled.
        out_r, out_w = os.pipe()
        self.addCleanup(os.close, out_r)
        self.addCleanup(os.close, out_w)
        os.set_blocking(out_w, False)
        terminal = manual._BoundedText(r, out_w, lambda: 5)
        def write(message):
            terminal._remaining()
            output.write(message.encode("ascii"))
            return len(message)
        read = terminal.readline
        def readline(maximum):
            line = read(maximum)
            if line.startswith("READY "):
                self.now = self.model.local.now
            return line
        terminal.write = write
        terminal.readline = readline
        return terminal, output

    def session(self, channel, terminal):
        with mock.patch.object(operator.dt, "datetime", wraps=operator.dt.datetime) as clock:
            clock.now.side_effect = lambda tz: self.now
            return manual.observe_manual_session(channel, self.target_raw, str(self.directory),
                window_start_utc=self.fixture.window_start, window_end_utc=self.fixture.window_end,
                terminal=terminal)

    def test_approved_three_rounds_retain_originals_without_success_claim(self):
        channel = self.channel()
        terminal, output = self.terminal("APPROVE")
        result = self.session(channel, terminal)
        self.assertEqual(channel.phase, 6)
        self.assertEqual(result["outcome"], "SSH_CHILD_EXIT_ZERO_OBSERVED")
        for key in ("canExecute", "installationComplete", "readyToInstall", "restoreProven"):
            self.assertFalse(result[key])
        self.assertEqual(self.review.manual_original[2], self.model.local.leaf.read_bytes())
        index = self.directory / ("snapshot-index-" + ff.INSTALL + ".json")
        self.assertEqual(index.read_bytes(), frames._canonical(frames._frame(self.transfer, 32768)["index"]))
        output.seek(0)
        shown = output.read()
        self.assertIn(b"ACTIVE PRIVATE INSTALLATION", shown)
        self.assertIn(ff.CHALLENGE.encode(), shown)
        self.assertNotIn(b"AIDAEXAMPLE", shown)

    def test_reject_is_retained_and_never_advances_to_evidence_write(self):
        channel = self.channel()
        terminal, _ = self.terminal("REJECT")
        with self.assertRaises(frames.FrameRejected):
            self.session(channel, terminal)
        self.assertTrue(channel.failed)
        self.assertTrue(self.review.failed)
        self.assertEqual(channel.phase, 3)
        path = self.directory / ("manual-admission-" + ff.INSTALL + ".json")
        self.assertEqual(frames._frame(path.read_bytes(), 16384)["decision"], "REJECT")
        self.assertIsNone(self.review.offhost_ack_sha)

    def test_changed_durable_material_before_reply_blocks_the_write(self):
        channel = self.channel()
        terminal, _ = self.terminal("APPROVE")
        write = channel.write_frame
        def tamper(raw, timeout, **kwargs):
            if channel.phase == 3:
                path = self.directory / ("manual-sts-" + ff.INSTALL + ".json")
                path.write_bytes(path.read_bytes() + b" ")
            return write(raw, timeout, **kwargs)
        with mock.patch.object(channel, "write_frame", side_effect=tamper):
            with self.assertRaises(frames.FrameRejected):
                self.session(channel, terminal)
        self.assertTrue(channel.failed)
        self.assertEqual(channel.phase, 3)
        self.assertIsNone(self.review.offhost_ack_sha)

    def test_changed_durable_index_before_ack_blocks_the_write(self):
        channel = self.channel()
        terminal, _ = self.terminal("APPROVE")
        write = channel.write_frame
        def tamper(raw, timeout, **kwargs):
            if channel.phase == 5:
                path = self.directory / ("snapshot-index-" + ff.INSTALL + ".json")
                path.write_bytes(path.read_bytes() + b" ")
            return write(raw, timeout, **kwargs)
        with mock.patch.object(channel, "write_frame", side_effect=tamper):
            with self.assertRaises(frames.FrameRejected):
                self.session(channel, terminal)
        self.assertTrue(channel.failed)
        self.assertEqual(channel.phase, 5)

    def test_round_budget_is_not_reset_by_next_read_or_write(self):
        channel = self.channel()
        channel.read_frame(4096, 5)
        channel.write_frame(self.target_raw, 5)
        deadline = channel.round_deadline
        channel.read_frame(65536, 5)
        self.assertEqual(channel.round_deadline, deadline)
        channel.round_deadline = time.monotonic() - 1
        with self.assertRaises(frames.FrameRejected):
            channel.write_frame(self.raw, 1800)
        self.assertTrue(channel.failed)
        self.assertEqual(channel.phase, 3)


if __name__ == "__main__":
    unittest.main()
