"""Private first-install peer handoff, using an already-open reviewed live channel.

This module NEVER opens SSH, reads a cloud credential, authenticates AWS,
creates a snapshot, or exposes a CLI. A caller that can open a real channel must
first satisfy the independently reviewed operator approval / AWS source gates.
Passing claimed snapshot fields is NOT AWS-origin authentication.
CRITICAL: if given a real live channel, this code DOES write SSH reply frames
and can advance a root installation. It is NOT a dry-run or public operator API.

One session; no reconnect, no retry, no remote cleanup or permission to
conclude installation. All provenance still belongs to the existing VM owner.
"""
import hashlib

import sanq_install as observer
import sanq_install_evidence as evidence
import sanq_install_frames as frames
import sanq_install_live as live
import sanq_install_offhost as offhost


def _need(value):
    frames._need(value)


def observe_one_session(channel, original_target, snapshot_reply_supplier,
                        offhost_directory, *, operator_confirmed_off_host=False):
    """Bridge the existing three guarded frames; never create/submit a live child.

    snapshot_reply_supplier(round_review) -> (original_reply_bytes,
    request_sent_at, reply_received_at). The callable MUST obtain an independently
    authenticated, operator-reviewed AWS response before returning. This
    private peer cannot prove its origin; the public installation CLI remains
    explicitly disabled until a separate source-authenticated caller exists.
    """
    _need(type(channel) is live.LiveChannel)
    try:
        review = channel.review
        _need(type(review) is frames.Review and review.phase == 0
              and not review.failed and channel.phase == 0 and not channel.failed
              and not review.offhost_attempted and not review.manual_protocol and not channel.manual
              and type(original_target) is bytes
              and callable(snapshot_reply_supplier)
              and operator_confirmed_off_host is True)
        # The original bytes must have been loaded through the already reviewed
        # Mac protected target-file FD path by the eventual public caller.
        channel.target["check"]()
        observation = observer._target_value(original_target, channel.target)
        _need(observation["fixedHostKeyMatched"] is True
              and hashlib.sha256(original_target).hexdigest() == review.target_sha
              and frames._frame(original_target, 65536) == review.target)
        channel.target["check"]()

        # All remote requests are validated by the same Review instance in the
        # existing LiveChannel before a reply is emitted.
        channel.read_frame(4096, 30)
        channel.write_frame(original_target, 30)

        channel.read_frame(65536, 1800)
        _need(review.phase == 2)
        reply = snapshot_reply_supplier(review)
        _need(type(reply) is tuple and len(reply) == 3
              and type(reply[0]) is bytes
              and type(reply[1]) is str and type(reply[2]) is str)
        snapshot_claim = evidence.EvidenceReview(review)
        snapshot_claim.inspect(reply[0], request_sent_at=reply[1],
                               reply_received_at=reply[2])
        # A valid claim is structural only, NEVER evidence of AWS authority.
        channel.write_frame(reply[0], 1800, evidence_review=snapshot_claim)

        transfer_raw = channel.read_frame(32768, 1800)
        ack = offhost.retain_index(review, snapshot_claim, transfer_raw,
                                   offhost_directory,
                                   operator_confirmed_off_host=True)
        # The ACK exists only after the create-only durable file, fsync,
        # optional Darwin F_FULLFSYNC, and exact readback have succeeded.
        channel.write_frame(ack, 1800)
        report = channel.exit_observation(10000)
        _need(report["outcome"] == "SSH_CHILD_EXIT_ZERO_OBSERVED"
              and all(report[name] is False for name in
                      ("installationComplete", "canExecute",
                       "readyToInstall", "restoreProven")))
        return report
    except BaseException:
        # Unknown remote effects are retained: do not stop an unproven manager
        # unit, reset state, clear marker, reconnect, or attempt again.
        channel.failed = True
        channel.review.failed = True
        raise
