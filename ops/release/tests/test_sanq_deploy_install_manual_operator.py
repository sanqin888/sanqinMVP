"""D1 offline human interaction and byte retention; no real SSH or AWS."""
import hashlib
import io
import json
import os
from pathlib import Path
import sys
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_install_manual_operator as operator
import sanq_install_manual_admission as admission
import sanq_install_frames as frames
import sanq_install_offhost as offhost
import sanq_install_live as live
import sanq_install_peer as peer
import sanq_install as public
from release_contract import ReleaseContractError
import test_sanq_deploy_install_manual_protocol as protocol


@unittest.skipIf(os.geteuid() == 0, "Mac originals require unprivileged storage")
class OperatorTests(unittest.TestCase):
    def setUp(self):
        self.model = protocol.ManualProtocolTests()
        self.model.setUp()
        self.addCleanup(self.model.doCleanups)
        self.review = self.model.review
        self.fixture = self.model.local.fixture
        self.directory = Path(self.model.local.directory)
        self.now = self.model.local.now
        self.output = io.StringIO()
        self.write_inputs()

    def write_inputs(self):
        self.parts = self.fixture.raw_aws()
        for name, raw in zip(operator.INPUTS, self.parts):
            path = self.directory / name
            path.write_bytes(raw)
            path.chmod(0o600)
        self.witness = frames._canonical(self.fixture.packet())
        self.digest = hashlib.sha256(self.witness).hexdigest()

    def answers(self, decision="APPROVE"):
        return io.StringIO("WITNESS " + self.digest + "\n" + decision + " " + self.digest + "\n")

    def run_operator(self, reader=None, **changes):
        args = dict(window_start_utc=self.fixture.window_start, window_end_utc=self.fixture.window_end,
                    witnessed_at_utc=self.fixture.observed_at, request_sent_at=self.model.sent,
                    reader=self.answers() if reader is None else reader, writer=self.output)
        args.update(changes)
        with mock.patch.object(operator.dt, "datetime", wraps=operator.dt.datetime) as clock:
            clock.now.side_effect = lambda tz: self.now
            return operator.review_and_build(self.review, str(self.directory), **args)

    def retained(self, kind):
        return self.directory / ("manual-" + kind + "-" + self.review.installation + ".json")

    def test_approved_reply_matches_both_ends_and_retains_exact_originals(self):
        result = self.run_operator()
        raw = result["replyOriginal"]
        self.assertLessEqual(len(raw), 64 * 1024)
        self.assertTrue(result["evidenceReview"].finished)
        self.assertEqual(result["evidenceReview"].round, self.review)
        self.assertFalse(result["vmReplyReceivedProven"])
        self.assertFalse(result["remoteOperationPerformed"])
        self.assertEqual(self.retained("witness").read_bytes(), self.witness)
        for kind, original in zip(("sts", "instance", "snapshot"), self.parts):
            self.assertEqual(self.retained(kind).read_bytes(), original)
            self.assertEqual(self.retained(kind).stat().st_mode & 0o777, 0o600)
        reply = frames._frame(raw, 64 * 1024)
        self.assertEqual(reply["evidence"]["operatorVerification"]["manualAdmissionDecisionOriginal"].encode("ascii"),
                         self.retained("admission").read_bytes())
        self.assertFalse(reply["evidence"]["operatorVerification"]["authenticatedAwsSession"])
        validated = self.model.vm_check(raw, reply_received_at=result["constructedAt"])
        self.assertFalse(validated["canExecute"])
        self.assertIn(self.digest, self.output.getvalue())
        self.assertNotIn("AIDAEXAMPLE", self.output.getvalue())

    def test_approved_reply_excludes_optional_metadata_but_retains_raw(self):
        self.fixture.snapshot["instanceSnapshot"]["supportCode"] = "PRIVATE_MARKER"
        self.write_inputs()
        result = self.run_operator()
        self.assertNotIn(b"PRIVATE_MARKER", result["replyOriginal"])
        self.assertIn(b"PRIVATE_MARKER", self.retained("snapshot").read_bytes())
        self.assertNotIn("PRIVATE_MARKER", self.output.getvalue())

    def test_reject_retained_without_reply(self):
        result = self.run_operator(self.answers("REJECT"))
        self.assertIsNone(result["replyOriginal"])
        self.assertIsNone(result["evidenceReview"])
        self.assertTrue(self.review.failed)
        self.assertEqual(json.loads(self.retained("admission").read_bytes())["decision"], "REJECT")
        with self.assertRaises(frames.FrameRejected):
            self.run_operator()

    def test_first_confirmation_mismatch_or_eof_consumes_round(self):
        with self.assertRaises(frames.FrameRejected):
            self.run_operator(io.StringIO("WITNESS " + "f" * 64 + "\n"))
        self.assertTrue(self.review.failed)
        self.assertFalse(self.retained("witness").exists())
        with self.assertRaises(frames.FrameRejected):
            self.run_operator()

    def test_second_confirmation_eof_leaves_originals_but_no_decision(self):
        with self.assertRaises(frames.FrameRejected):
            self.run_operator(io.StringIO("WITNESS " + self.digest + "\n"))
        self.assertTrue(self.retained("witness").exists())
        self.assertFalse(self.retained("admission").exists())
        self.assertTrue(self.review.failed)

    def test_bad_snapshot_or_wrong_operator_rejected_before_prompt(self):
        self.fixture.sts["Arn"] = "arn:aws:iam::123456789012:root"
        self.write_inputs()
        with self.assertRaises(frames.FrameRejected):
            self.run_operator()
        self.assertEqual(self.output.getvalue(), "")
        self.assertFalse(self.retained("witness").exists())
        self.assertTrue(self.review.failed)

    def test_input_symlink_rejected_without_prompt(self):
        path = self.directory / "sts.json"
        path.rename(self.directory / "elsewhere.json")
        path.symlink_to(self.directory / "elsewhere.json")
        with self.assertRaises((frames.FrameRejected, OSError)):
            self.run_operator()
        self.assertEqual(self.output.getvalue(), "")
        self.assertTrue(self.review.failed)

    def test_oversized_input_rejected_before_prompt(self):
        (self.directory / "sts.json").write_bytes(b"x" * (operator.MAX_AWS + 1))
        with self.assertRaises(frames.FrameRejected):
            self.run_operator()
        self.assertEqual(self.output.getvalue(), "")
        self.assertTrue(self.review.failed)

    def test_insecure_input_mode_rejected_before_prompt(self):
        (self.directory / "sts.json").chmod(0o644)
        with self.assertRaises(frames.FrameRejected):
            self.run_operator()
        self.assertEqual(self.output.getvalue(), "")
        self.assertTrue(self.review.failed)

    def test_existing_retained_original_never_overwritten(self):
        leaf = self.retained("sts")
        leaf.write_bytes(b"prior")
        leaf.chmod(0o600)
        with self.assertRaises(FileExistsError):
            self.run_operator()
        self.assertEqual(leaf.read_bytes(), b"prior")
        self.assertTrue(self.review.failed)
        self.assertFalse(self.retained("admission").exists())

    def test_tamper_during_second_prompt_prevents_approval(self):
        lines = self.answers()
        def read(n):
            line = lines.readline(n)
            if line.startswith("APPROVE"):
                self.retained("snapshot").write_bytes(b"changed")
            return line
        reader = mock.Mock()
        reader.readline.side_effect = read
        with self.assertRaises((frames.FrameRejected, OSError)):
            self.run_operator(reader)
        self.assertTrue(self.review.failed)
        self.assertFalse(self.retained("admission").exists())

    def test_expiry_after_first_prompt_never_writes_materials(self):
        reader = mock.Mock()
        def read(n):
            self.now = self.now.replace(minute=20)
            return "WITNESS " + self.digest + "\n"
        reader.readline.side_effect = read
        with self.assertRaises(frames.FrameRejected):
            self.run_operator(reader)
        self.assertTrue(self.review.failed)
        self.assertFalse(self.retained("witness").exists())

    def test_sync_failure_keeps_partial_original_and_stops(self):
        with mock.patch.object(admission.os, "fsync", side_effect=OSError("injected")):
            with self.assertRaises(OSError):
                self.run_operator()
        self.assertTrue(self.review.failed)
        self.assertTrue(self.retained("sts").exists())
        self.assertFalse(self.retained("admission").exists())

    def test_repeated_success_attempt_is_not_a_retry(self):
        self.run_operator()
        raw = self.retained("admission").read_bytes()
        with self.assertRaises(frames.FrameRejected):
            self.run_operator()
        self.assertEqual(self.retained("admission").read_bytes(), raw)
        self.assertTrue(self.review.failed)

    def test_retained_aws_original_rechecked_before_offhost_ack(self):
        result = self.run_operator()
        raw = result["replyOriginal"]
        transfer = self.model.transfer(raw)
        encoded = frames._canonical(transfer)
        self.review.inspect(encoded)
        self.retained("sts").write_bytes(b"changed")
        with self.assertRaises((frames.FrameRejected, OSError)):
            offhost.retain_index(self.review, result["evidenceReview"], encoded, str(self.directory),
                                 operator_confirmed_off_host=True)
        self.assertTrue(self.review.failed)
        self.assertIsNone(self.review.offhost_ack_sha)

    def test_generated_reply_can_never_advance_default_vm_live_validator(self):
        raw = self.run_operator()["replyOriginal"]
        with self.assertRaises(ReleaseContractError):
            self.model.vm_check(raw, manual_identity=None)


class NoLiveWiringTests(unittest.TestCase):
    def test_public_and_live_modules_do_not_import_operator(self):
        for module in (public, live, peer):
            self.assertNotIn("sanq_install_manual_operator", Path(module.__file__).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
