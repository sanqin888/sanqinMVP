"""Private operator peer handoff fixtures: no real SSH/AWS/sudo/systemd."""
import copy
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_install_frames as frames
import sanq_install_live as live
import sanq_install_peer as peer
import test_sanq_deploy_install_evidence as evidence_fixture
import test_sanq_deploy_install_frames as fixture
import test_sanq_deploy_install_live as live_fixture


@unittest.skipIf(os.geteuid() == 0, "Mac operator and off-host ACK require nonroot UID")
class OfflinePeerHandoffTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="sanq-peer-index-")
        self.addCleanup(temp.cleanup)
        self.directory = temp.name
        os.chmod(self.directory, 0o700)
        self.target_raw = frames._canonical(fixture.target())

    def channel(self, *, first=None, extra=False, exit_code=0):
        requests = live_fixture.LocalPipeFixtures.requests()
        if first is not None:
            requests[0] = frames._canonical(first)
        process = subprocess.Popen(
            [sys.executable, "-c", live_fixture.child_source(
                requests, extra=extra, exit_code=exit_code)],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, close_fds=True, start_new_session=True)
        self.addCleanup(lambda: (live.transport._stop_local(process),
                        [stream.close() for stream in
                         (process.stdin, process.stdout, process.stderr)
                         if not stream.closed]))
        review = frames.Review(fixture.SRC, fixture.RET, self.target_raw)
        return live.LiveChannel(process, live_fixture.fake_target(), review)

    @staticmethod
    def supplied_snapshot(round_review):
        return (frames._canonical(evidence_fixture.reply(round_review)),
                evidence_fixture.SENT, evidence_fixture.RECEIVED)

    def execute(self, channel, *, target=None, supplier=None, directory=None,
                operator_confirmed_off_host=True):
        return peer.observe_one_session(
            channel, self.target_raw if target is None else target,
            self.supplied_snapshot if supplier is None else supplier,
            self.directory if directory is None else directory,
            operator_confirmed_off_host=operator_confirmed_off_host)

    def test_one_transaction_binds_original_target_evidence_and_durable_ack(self):
        channel = self.channel()
        report = self.execute(channel)
        self.assertEqual(report["outcome"], "SSH_CHILD_EXIT_ZERO_OBSERVED")
        self.assertTrue(report["liveTransportExitObserved"])
        self.assertEqual(channel.phase, 6)
        self.assertEqual(channel.review.phase, 3)
        index = Path(self.directory) / ("snapshot-index-" + fixture.INSTALL + ".json")
        self.assertTrue(index.exists())
        self.assertIn(b'"installationId":"' + fixture.INSTALL.encode() + b'"', index.read_bytes())
        for field in ("installationComplete", "canExecute",
                      "readyToInstall", "restoreProven"):
            self.assertIs(report[field], False)
        with self.assertRaises(frames.FrameRejected):
            self.execute(channel)  # successful-looking remote reply is never reusable

    def test_no_explicit_offhost_confirmation_blocks_before_writing(self):
        channel = self.channel()
        with self.assertRaises(frames.FrameRejected):
            self.execute(channel, operator_confirmed_off_host=False)
        self.assertTrue(channel.failed)
        self.assertTrue(channel.review.failed)
        self.assertFalse(list(Path(self.directory).iterdir()))

    def test_wrong_or_noncanonical_target_never_returns_original_bytes(self):
        bad = copy.deepcopy(fixture.target())
        bad["sshHostKeySha256"] = "SHA256:" + "B" * 43
        channel = self.channel()
        # sanq_install loads its own isolated transport module; assert its error type.
        with self.assertRaises(peer.observer.transport.ClientError):
            self.execute(channel, target=frames._canonical(bad))
        self.assertTrue(channel.failed)
        self.assertFalse(list(Path(self.directory).iterdir()))
        second = self.channel()
        with self.assertRaises(peer.observer.transport.ClientError):
            self.execute(second, target=self.target_raw[:-1])
        self.assertTrue(second.failed)

    def test_wrong_first_request_consumes_session_no_retry(self):
        corrupted = fixture.first()
        corrupted["retentionId"] = "f" * 64
        channel = self.channel(first=corrupted)
        with self.assertRaises(frames.FrameRejected):
            self.execute(channel)
        self.assertTrue(channel.failed)
        self.assertTrue(channel.review.failed)
        self.assertFalse(list(Path(self.directory).iterdir()))

    def test_claimed_aws_evidence_not_independent_authority(self):
        channel = self.channel()
        report = self.execute(channel)
        self.assertIs(report["installationComplete"], False)
        self.assertFalse(hasattr(peer, "open_live"))
        self.assertFalse(hasattr(peer, "main"))
        self.assertFalse(hasattr(peer, "authenticate_aws"))
        self.assertFalse(hasattr(peer, "create_snapshot"))

    def test_supplier_bad_reply_refuses_third_frame_and_ack(self):
        def corrupted(review):
            value = evidence_fixture.reply(review)
            value["evidence"]["instanceSnapshot"]["state"] = "pending"
            return (frames._canonical(value), evidence_fixture.SENT,
                    evidence_fixture.RECEIVED)

        channel = self.channel()
        with self.assertRaises(frames.FrameRejected):
            self.execute(channel, supplier=corrupted)
        self.assertTrue(channel.failed)
        self.assertTrue(channel.review.failed)
        self.assertFalse(list(Path(self.directory).iterdir()))

    def test_supplier_exception_is_unknown_not_retry_or_clean(self):
        channel = self.channel()
        def interrupted(_round):
            raise KeyboardInterrupt()
        with self.assertRaises(KeyboardInterrupt):
            self.execute(channel, supplier=interrupted)
        self.assertTrue(channel.failed)
        self.assertTrue(channel.review.failed)
        self.assertFalse(list(Path(self.directory).iterdir()))

    def test_existing_index_and_nonzero_exit_preserve_unknown_materials(self):
        existing = Path(self.directory) / ("snapshot-index-" + fixture.INSTALL + ".json")
        existing.write_bytes(b"retained evidence")
        channel = self.channel()
        with self.assertRaises(FileExistsError):
            self.execute(channel)
        self.assertEqual(existing.read_bytes(), b"retained evidence")
        self.assertTrue(channel.failed)

        existing.unlink()
        second = self.channel(exit_code=1)
        with self.assertRaises(frames.FrameRejected):
            self.execute(second)
        self.assertTrue(existing.exists())  # native ACK was created, exit still UNKNOWN
        self.assertTrue(second.failed)

    def test_extra_output_after_ack_is_not_success(self):
        channel = self.channel(extra=True)
        with self.assertRaises(frames.FrameRejected):
            self.execute(channel)
        self.assertTrue(channel.failed)
        self.assertTrue((Path(self.directory) /
                         ("snapshot-index-" + fixture.INSTALL + ".json")).exists())


if __name__ == "__main__":
    unittest.main()
