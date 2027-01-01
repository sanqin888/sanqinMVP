"""R4-P6-B: real local POSIX process/pipe faults, no production transport.

Subprocesses run this file under the CI interpreter. Each fixture uses only
bounded synthetic workers and descendants.
No SSH, sudo, host command, actual Timer, live writer or trust key is used.
"""
import contextlib
import os
from pathlib import Path
import select
import signal
import subprocess
import sys
import tempfile
import time
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_deploy as transport
import sanq_outer_launch as launch
import sanq_outer_public_exchange as exchange
from sanq_outer_perimeter import Journal, PerimeterRejected, canonical


INTENT = {"kind": "synthetic-transport-intent", "canExecute": False}
ACK = {"kind": "synthetic-transport-ack", "canExecute": False}
CASES = ("success", "stdin-hup", "stdout-hup", "deadline",
         "child-exit", "child-signal", "supervisor-hup", "supervisor-term")


def _supervisor_fixture(mode, root):
    """Only a subprocess test fixture; never call the production entrypoint."""
    if (not root.is_absolute() or root.name != "journal"
            or not root.parent.name.startswith("sanq-r4-transport-")
            or root.parent.is_symlink()
            or root.parent.resolve().parent != Path(tempfile.gettempdir()).resolve()):
        raise ValueError("fixture requires its own temporary journal directory")

    def worker():
        with Journal(root, create=True) as journal:
            journal.append("intent.json", INTENT)
        if mode == "success":
            with Journal(root) as journal:
                journal.append("ack.json", ACK)
            return
        # Model an uncooperative local worker and child that survive TERM.
        # Both have an independent finite lifetime even if teardown regresses.
        signal.signal(signal.SIGTERM, signal.SIG_IGN)
        signal.signal(signal.SIGALRM, signal.SIG_IGN)
        ready_r, ready_w = os.pipe()
        if os.fork() == 0:
            os.close(ready_r)
            os.write(ready_w, b"1")
            os.close(ready_w)
            time.sleep(15)
            os._exit(8)
        os.close(ready_w)
        try:
            if os.read(ready_r, 1) != b"1":
                os._exit(9)
        finally:
            os.close(ready_r)
        # The descendant inherits both actual output pipes. EOF after the
        # supervisor returns is evidence that no such writer remains alive.
        os.write(2, b"FIXTURE_READY\n")
        if mode == "child-exit":
            os._exit(7)
        if mode == "child-signal":
            os.kill(os.getpid(), signal.SIGKILL)
        time.sleep(15)
        os._exit(8)

    try:
        launch.supervise_vm(worker, time.monotonic() + (4 if mode == "deadline" else 8))
    except launch.LaunchRejected as exc:
        os.write(2, ("REJECTED:" + str(exc) + "\n").encode("ascii"))
        return 1
    os.write(2, b"FIXTURE_SUCCESS\n")
    return 0


def _read_until(fd, deadline, *, line=False):
    """Read a readiness line or drain to EOF with an independent wall cap."""
    result = bytearray()
    while True:
        remaining = deadline - time.monotonic()
        if remaining <= 0 or not select.select([fd], [], [], remaining)[0]:
            raise AssertionError("fixture pipe did not reach line/EOF before deadline")
        part = os.read(fd, 1 if line else 4096)
        if not part:
            if line:
                raise AssertionError("fixture exited before readiness")
            return bytes(result)
        result.extend(part)
        if len(result) > 4096:
            raise AssertionError("unexpected fixture output")
        if line and part == b"\n":
            return bytes(result)


class RealSupervisorTests(unittest.TestCase):
    def _observe(self, mode):
        with tempfile.TemporaryDirectory(prefix="sanq-r4-transport-") as tmp:
            root = Path(tmp) / "journal"
            with subprocess.Popen(
                [sys.executable, "-B", str(Path(__file__).resolve()),
                 "--supervisor-fixture", mode, str(root)],
                stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                start_new_session=True, bufsize=0,
            ) as child:
                try:
                    if mode != "success":
                        self.assertEqual(_read_until(
                            child.stderr.fileno(), time.monotonic() + 3, line=True),
                            b"FIXTURE_READY\n")
                    if mode == "stdin-hup":
                        child.stdin.close()
                    elif mode == "stdout-hup":
                        child.stdout.close()
                    elif mode == "supervisor-hup":
                        child.send_signal(signal.SIGHUP)
                    elif mode == "supervisor-term":
                        child.send_signal(signal.SIGTERM)
                    # Do not use communicate(): it would close stdin early and
                    # turn a deadline/child-failure test into a disconnect test.
                    rc = child.wait(timeout=10)
                    end = time.monotonic() + 2
                    diagnostics = _read_until(child.stderr.fileno(), end)
                    if not child.stdout.closed:
                        self.assertEqual(_read_until(child.stdout.fileno(), end), b"")
                    with Journal(root) as journal:
                        self.assertEqual(journal.read("intent.json"), INTENT)
                        self.assertEqual((root / "intent.json").read_bytes(), canonical(INTENT))
                        if mode == "success":
                            self.assertEqual(rc, 0)
                            self.assertEqual(diagnostics, b"FIXTURE_SUCCESS\n")
                            self.assertEqual(journal.names(), {"intent.json", "ack.json"})
                            self.assertEqual(journal.read("ack.json"), ACK)
                        else:
                            self.assertEqual(rc, 1)
                            self.assertEqual(journal.names(), {"intent.json"})
                            expected = {
                                "stdin-hup": b"SSH peer disconnected; outcome UNKNOWN",
                                "stdout-hup": b"SSH peer disconnected; outcome UNKNOWN",
                                "deadline": b"VM session hard deadline exceeded",
                                "child-exit": b"VM session failed or outcome UNKNOWN",
                                "child-signal": b"VM session failed or outcome UNKNOWN",
                                "supervisor-hup": b"session expired or interrupted; preserve receipts",
                                "supervisor-term": b"session expired or interrupted; preserve receipts",
                            }[mode]
                            self.assertEqual(diagnostics, b"REJECTED:" + expected + b"\n")
                            with self.assertRaises(FileExistsError):
                                journal.append("intent.json", INTENT)
                            self.assertEqual((root / "intent.json").read_bytes(), canonical(INTENT))
                finally:
                    if child.poll() is None:
                        child.kill()
                        child.wait(timeout=3)

    def test_real_supervisor_normal_exit(self):
        self._observe("success")

    def test_real_supervisor_stdin_hup(self):
        self._observe("stdin-hup")

    def test_real_supervisor_stdout_hup(self):
        self._observe("stdout-hup")

    def test_real_supervisor_hard_deadline(self):
        self._observe("deadline")

    def test_real_supervisor_process_interruption(self):
        for mode in ("supervisor-hup", "supervisor-term"):
            with self.subTest(mode=mode):
                self._observe(mode)

    def test_real_supervisor_nonzero_or_signaled_child(self):
        for mode in ("child-exit", "child-signal"):
            with self.subTest(mode=mode):
                self._observe(mode)


def _local_process_fixture():
    """Synthetic SSH-like local group, not an SSH invocation."""
    signal.signal(signal.SIGTERM, signal.SIG_IGN)
    r, w = os.pipe()
    if os.fork() == 0:
        os.close(r)
        os.write(w, b"1")
        os.close(w)
        time.sleep(15)
        os._exit(9)
    os.close(w)
    try:
        if os.read(r, 1) != b"1":
            os._exit(9)
    finally:
        os.close(r)
    os.write(2, b"FIXTURE_READY\n")
    time.sleep(15)
    return 9


class RealLocalTransportStopTests(unittest.TestCase):
    def test_resistant_live_local_process_group_is_killed(self):
        with subprocess.Popen(
            [sys.executable, "-B", str(Path(__file__).resolve()), "--local-process-fixture"],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            start_new_session=True, bufsize=0,
        ) as child:
            try:
                self.assertEqual(_read_until(child.stderr.fileno(), time.monotonic() + 3, line=True),
                                 b"FIXTURE_READY\n")
                # Exercise the original Mac transport teardown helper, with a
                # live TERM-resistant group leader; no production SSH process.
                transport._stop_local(child)
                self.assertEqual(child.wait(timeout=2), -signal.SIGKILL)
                end = time.monotonic() + 2
                self.assertEqual(_read_until(child.stderr.fileno(), end), b"")
                self.assertEqual(_read_until(child.stdout.fileno(), end), b"")
            finally:
                if child.poll() is None:
                    child.kill()
                    child.wait(timeout=3)


@contextlib.contextmanager
def _pipes():
    with contextlib.ExitStack() as stack:
        r, w = os.pipe()
        incoming = stack.enter_context(os.fdopen(r, "rb", buffering=0))
        peer_send = stack.enter_context(os.fdopen(w, "wb", buffering=0))
        r, w = os.pipe()
        peer_receive = stack.enter_context(os.fdopen(r, "rb", buffering=0))
        outgoing = stack.enter_context(os.fdopen(w, "wb", buffering=0))
        yield exchange.PipeFrames(incoming.fileno(), outgoing.fileno()), peer_send, peer_receive


class RealPipeTests(unittest.TestCase):
    def test_partial_frame_then_eof_latches_failed(self):
        with _pipes() as (channel, peer, _):
            peer.write(b'{"partial":')
            peer.close()
            with self.assertRaisesRegex(PerimeterRejected, "disconnected"):
                channel.read(time.monotonic() + 2)
            self.assertTrue(channel.failed)
            with self.assertRaisesRegex(PerimeterRejected, "already failed"):
                channel.read(time.monotonic() + 2)

    def test_real_read_deadline_latches_failed_without_peer_disconnect(self):
        with _pipes() as (channel, _, _peer):
            with self.assertRaisesRegex(PerimeterRejected, "deadline"):
                channel.read(time.monotonic() + 0.1)
            self.assertTrue(channel.failed)
            with self.assertRaisesRegex(PerimeterRejected, "already failed"):
                channel.write(canonical({"retry": False}), time.monotonic() + 2)

    def test_broken_write_latches_failed(self):
        with _pipes() as (channel, _, peer):
            peer.close()
            with self.assertRaises(BrokenPipeError):
                channel.write(canonical({"synthetic": True}), time.monotonic() + 2)
            self.assertTrue(channel.failed)
            with self.assertRaisesRegex(PerimeterRejected, "already failed"):
                channel.write(canonical({"retry": False}), time.monotonic() + 2)

    def test_idle_guard_refuses_unsolicited_bytes_or_eof(self):
        for fault in ("unsolicited", "eof"):
            with self.subTest(fault=fault), _pipes() as (channel, peer, _):
                channel.check_idle()
                if fault == "unsolicited":
                    peer.write(canonical({"unexpected": True}))
                else:
                    peer.close()
                with self.assertRaisesRegex(PerimeterRejected, "disconnected or unexpected"):
                    channel.check_idle()


if __name__ == "__main__":
    if sys.argv[1:] == ["--local-process-fixture"]:
        sys.exit(_local_process_fixture())
    if len(sys.argv) == 4 and sys.argv[1] == "--supervisor-fixture" and sys.argv[2] in CASES:
        sys.exit(_supervisor_fixture(sys.argv[2], Path(sys.argv[3])))
    unittest.main()
