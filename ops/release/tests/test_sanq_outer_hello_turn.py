"""R4-P6-C signed hello turn-taking on real anonymous pipes; synthetic keys only."""
import hashlib
import hmac
import os
from pathlib import Path
import queue
import select
import sys
import threading
import time
import unittest
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_outer_session_cli as cli
import sanq_outer_public_exchange as exchange
from sanq_outer_perimeter import PerimeterRejected, canonical, digest
from test_sanq_outer_live_admission import SyntheticVerifier


class HelloTurnTests(unittest.TestCase):
    def pair(self, phase="preflight", seconds=5):
        a, b = os.pipe()
        c, d = os.pipe()
        fds = {a, b, c, d}

        def close(fd):
            if fd in fds:
                os.close(fd)
                fds.remove(fd)

        self.addCleanup(lambda: [close(fd) for fd in tuple(fds)])
        verifier = SyntheticVerifier()

        def signer(role):
            return lambda raw: hmac.new(verifier.keys[role], raw, hashlib.sha256).digest()

        common = {"scopeSha256": "1"*64, "configSha256": "2"*64,
                  "phase": phase, "vmNonce": "3"*24, "sessionNonce": "4"*24}
        deadline = time.monotonic() + seconds
        mac = cli.Wire(exchange.PipeFrames(a, d), verifier, signer("mac"),
                       common.copy(), deadline, lambda: None, "mac")
        vm = cli.Wire(exchange.PipeFrames(c, b), verifier, signer("vm"),
                      common.copy(), deadline, lambda: None, "vm")
        return SimpleNamespace(mac=mac, vm=vm, signer=signer, close=close)

    def worker(self, target):
        result = queue.Queue()

        def work():
            try:
                target()
            except BaseException as exc:
                result.put(exc)
            else:
                result.put(None)

        thread = threading.Thread(target=work, daemon=True)
        thread.start()
        self.addCleanup(thread.join, 6)

        def finish():
            thread.join(6)
            self.assertFalse(thread.is_alive(), "synthetic peer did not terminate")
            return result.get_nowait()

        return finish

    def frame(self, wire, kind, payload):
        statement = dict(wire.common, kind=kind, payload=payload)
        return exchange._signed_frame(statement, wire.signer(canonical(statement)))

    def ack(self, hello):
        return {"helloSha256": digest(canonical(hello))}

    def assert_idle(self, wire):
        self.assertFalse(select.select([wire.channel.read_fd], [], [], 0)[0])

    def test_two_valid_old_frames_in_single_read_still_rejected_and_latched(self):
        for phase in ("preflight", "review"):
            with self.subTest(phase=phase):
                p = self.pair(phase)
                hello = self.frame(p.vm, "hello", {"liveMutationEnabled": False})
                result = self.frame(p.vm, phase+"-result", {"canExecute": False})
                self.assertLessEqual(len(hello+result), 4096)
                self.assertEqual(os.write(p.vm.channel.write_fd, hello+result), len(hello+result))
                with self.assertRaisesRegex(PerimeterRejected, "unexpected extra public frame"):
                    p.mac.receive("hello")
                self.assertTrue(p.mac.channel.failed)
                with self.assertRaisesRegex(PerimeterRejected, "already failed"):
                    p.mac.receive(phase+"-result")

    def test_both_read_only_helpers_complete_with_immediate_vm_result(self):
        for phase in ("preflight", "review"):
            with self.subTest(phase=phase):
                p = self.pair(phase)
                result = {"canExecute": False, "liveMutationEnabled": False}

                def serve():
                    cli._vm_hello(p.vm)
                    p.vm.send(phase+"-result", result)
                    self.assertEqual(p.vm.receive("session-finish"), {"received": True})
                    p.vm.channel.check_idle()

                finish = self.worker(serve)
                cli._mac_hello(p.mac)
                self.assertEqual(p.mac.receive(phase+"-result"), result)
                p.mac.send("session-finish", {"received": True})
                self.assertIsNone(finish())

    def test_vm_waits_for_current_hello_digest_before_admission(self):
        nonces = []
        for phase in ("preflight", "review"):
            p = self.pair(phase)
            admitted = threading.Event()

            def serve():
                cli._vm_hello(p.vm)
                admitted.set()

            finish = self.worker(serve)
            hello = p.mac.receive("hello")
            self.assertEqual(set(hello), {"liveMutationEnabled", "helloNonce"})
            self.assertIs(hello["liveMutationEnabled"], False)
            self.assertRegex(hello["helloNonce"], r"^[0-9a-f]{24}$")
            nonces.append(hello["helloNonce"])
            self.assertFalse(admitted.is_set())
            self.assert_idle(p.mac)
            p.mac.send("hello-ack", self.ack(hello))
            self.assertIsNone(finish())
            self.assertTrue(admitted.is_set())
        self.assertNotEqual(*nonces)

    def test_invalid_signed_ack_prevents_vm_admission(self):
        for mode in ("wrong-digest", "stale-challenge", "extra-field", "missing-field", "wrong-type", "wrong-config",
                     "wrong-scope", "wrong-vm-nonce", "wrong-session", "wrong-phase",
                     "wrong-signer", "wrong-kind", "duplicate", "extra-frame"):
            with self.subTest(mode=mode):
                p = self.pair()
                finish = self.worker(lambda: cli._vm_hello(p.vm))
                hello = p.mac.receive("hello")
                payload = self.ack(hello)
                kind = "hello-ack"
                if mode == "wrong-digest":
                    sha = payload["helloSha256"]
                    payload["helloSha256"] = ("0" if sha[0] != "0" else "1") + sha[1:]
                elif mode == "stale-challenge":
                    nonce = hello["helloNonce"]
                    old = dict(hello, helloNonce=("0" if nonce[0] != "0" else "1") + nonce[1:])
                    payload = self.ack(old)
                elif mode == "extra-field":
                    payload["canExecute"] = False
                elif mode == "missing-field":
                    payload = {}
                elif mode == "wrong-type":
                    payload["helloSha256"] = 0
                elif mode == "wrong-config":
                    p.mac.common["configSha256"] = "5"*64
                elif mode == "wrong-scope":
                    p.mac.common["scopeSha256"] = "5"*64
                elif mode == "wrong-vm-nonce":
                    p.mac.common["vmNonce"] = "5"*24
                elif mode == "wrong-session":
                    p.mac.common["sessionNonce"] = "5"*24
                elif mode == "wrong-phase":
                    p.mac.common["phase"] = "review"
                elif mode == "wrong-signer":
                    p.mac.signer = p.signer("vm")
                elif mode == "wrong-kind":
                    kind = "session-finish"
                if mode in ("duplicate", "extra-frame"):
                    frame = self.frame(p.mac, kind, payload)
                    raw = frame + (frame if mode == "duplicate" else
                                   self.frame(p.mac, "session-finish", {"received": True}))
                    self.assertLessEqual(len(raw), 4096)
                    self.assertEqual(os.write(p.mac.channel.write_fd, raw), len(raw))
                else:
                    p.mac.send(kind, payload)
                error = finish()
                self.assertIsInstance(error, PerimeterRejected)
                if mode == "wrong-signer":
                    expected = "independent signer invalid"
                elif mode in ("wrong-config", "wrong-scope", "wrong-vm-nonce",
                              "wrong-session", "wrong-phase", "wrong-kind"):
                    expected = "session message binding differs"
                elif mode in ("duplicate", "extra-frame"):
                    expected = "unexpected extra public frame"
                else:
                    expected = "hello acknowledgement differs"
                self.assertIn(expected, str(error))
                self.assert_idle(p.mac)

    def test_vm_rejects_prequeued_ack_not_bound_to_new_nonce(self):
        p = self.pair()
        # Prequeue an ACK for an earlier challenge, before VM generates hello.
        stale = {"liveMutationEnabled": False, "helloNonce": "0"*24}
        p.mac.send("hello-ack", self.ack(stale))
        with patch.object(cli.secrets, "token_hex", return_value="f"*24):
            with self.assertRaisesRegex(PerimeterRejected, "acknowledgement differs"):
                cli._vm_hello(p.vm)
        self.assertEqual(p.mac.receive("hello")["helloNonce"], "f"*24)
        self.assert_idle(p.mac)

    def test_missing_ack_deadline_and_disconnect(self):
        p = self.pair(seconds=1)
        finish = self.worker(lambda: cli._vm_hello(p.vm))
        p.mac.receive("hello")
        error = finish()
        self.assertIsInstance(error, PerimeterRejected)
        self.assertIn("deadline exceeded", str(error))
        self.assertTrue(p.vm.channel.failed)
        self.assert_idle(p.mac)
        p = self.pair()
        finish = self.worker(lambda: cli._vm_hello(p.vm))
        p.mac.receive("hello")
        p.close(p.mac.channel.write_fd)
        error = finish()
        self.assertIsInstance(error, PerimeterRejected)
        self.assertIn("disconnected", str(error))

    def test_mac_rejects_wrong_hello_without_sending_ack(self):
        good = {"liveMutationEnabled": False, "helloNonce": "a"*24}
        for malformed in ({"liveMutationEnabled": False},
                          dict(good, helloNonce="a"*23), dict(good, helloNonce="G"*24),
                          dict(good, helloNonce=24), dict(good, liveMutationEnabled=0),
                          dict(good, liveMutationEnabled=True), dict(good, extra=False)):
            with self.subTest(hello=malformed):
                p = self.pair()
                p.vm.send("hello", malformed)
                with self.assertRaisesRegex(PerimeterRejected, "hello or gate differs"):
                    cli._mac_hello(p.mac)
                self.assert_idle(p.vm)

    def test_mac_rejects_early_result_and_vm_rejects_pending_frame_at_idle_check(self):
        # Deliberately model a separate queued frame after a complete read,
        # independently of whether OS coalesces both frames in a single read.
        p = self.pair()
        p.vm.send("hello", {"liveMutationEnabled": False, "helloNonce": "a"*24})
        receive = p.mac.receive

        def receive_then_extra(kind):
            payload = receive(kind)
            p.vm.send("preflight-result", {"canExecute": False})
            return payload

        with patch.object(p.mac, "receive", side_effect=receive_then_extra):
            with self.assertRaisesRegex(PerimeterRejected, "unexpected frame"):
                cli._mac_hello(p.mac)
        self.assert_idle(p.vm)

        p = self.pair()
        receive = p.vm.receive

        def receive_then_extra(kind):
            payload = receive(kind)
            p.mac.send("session-finish", {"received": True})
            return payload

        with patch.object(p.vm, "receive", side_effect=receive_then_extra):
            finish = self.worker(lambda: cli._vm_hello(p.vm))
            cli._mac_hello(p.mac)
            error = finish()
        self.assertIsInstance(error, PerimeterRejected)
        self.assertIn("unexpected frame", str(error))

    def test_other_three_phases_keep_legacy_hello_and_no_ack(self):
        for phase in ("witness", "isolate", "exit"):
            with self.subTest(phase=phase):
                p = self.pair(phase)
                cli._vm_hello(p.vm)  # must not wait for a new acknowledgement
                self.assertEqual(p.mac.receive("hello"), {"liveMutationEnabled": False})
                self.assert_idle(p.vm)
                p.vm.send("hello", {"liveMutationEnabled": False})
                cli._mac_hello(p.mac)
                self.assert_idle(p.vm)
                p.vm.send("hello", {"liveMutationEnabled": False, "helloNonce": "a"*24})
                with self.assertRaisesRegex(PerimeterRejected, "VM gate differs"):
                    cli._mac_hello(p.mac)
                self.assert_idle(p.vm)


if __name__ == "__main__":
    unittest.main()
