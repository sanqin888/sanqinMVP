"""Private manual first-install peer; not a CLI or a production permission.

With the exact, independently approved VM sudoers operation this can advance
a real root install. Never launch it for an offline rehearsal. No AWS calls,
credential handling, retries, or remote reset. The VM remains authoritative.
"""
import contextlib
import datetime as dt
import hashlib
import os
import selectors
import sys
import time

import sanq_install as observer
import sanq_install_attempt as attempts
import sanq_install_frames as frames
import sanq_install_live as live
import sanq_install_manual_operator as operator
import sanq_install_manual_witness as witness
import sanq_install_offhost as offhost


def _need(condition):
    frames._need(condition)


def _now():
    return dt.datetime.now(dt.timezone.utc)


class _BoundedText:
    """Nonblocking FD adapter. No background input thread or refreshed timeout.

    Production caller opens the local controlling tty; pipe fixtures may use
    nonblocking local FDs. guard returns seconds remaining in the same budget.
    """
    def __init__(self, input_fd, output_fd, guard):
        _need(type(input_fd) is int and type(output_fd) is int and callable(guard)
              and not os.get_blocking(input_fd) and not os.get_blocking(output_fd))
        self.input_fd, self.output_fd, self.guard = input_fd, output_fd, guard

    def _remaining(self):
        remaining = self.guard()
        _need(type(remaining) in (int, float) and 0 < remaining <= 1800)
        return remaining

    def _wait(self, fd, event):
        # Darwin's default kqueue rejects read/write registration on /dev/tty.
        # Use the select backend verified on the real operator terminal; the
        # same nonblocking FD and shared deadline checks still apply.
        with selectors.SelectSelector() as poll:
            poll.register(fd, event)
            while True:
                remaining = self._remaining()
                ready = poll.select(min(remaining, 0.2))
                self._remaining()
                if ready:
                    return

    def readline(self, maximum):
        _need(type(maximum) is int and 1 <= maximum <= 128)
        value = bytearray()
        while len(value) < maximum:
            self._wait(self.input_fd, selectors.EVENT_READ)
            try:
                chunk = os.read(self.input_fd, 1)
            except BlockingIOError:
                continue
            self._remaining()
            _need(chunk and (chunk == b"\n" or 32 <= chunk[0] < 127))
            value.extend(chunk)
            if chunk == b"\n":
                return value.decode("ascii")
        raise frames.FrameRejected("manual operator line exceeds budget")

    def write(self, message):
        _need(type(message) is str)
        data = message.encode("ascii")
        _need(0 < len(data) <= 24 * 1024)
        offset = 0
        while offset < len(data):
            self._wait(self.output_fd, selectors.EVENT_WRITE)
            try:
                count = os.write(self.output_fd, data[offset:offset + 4096])
            except BlockingIOError:
                continue
            _need(count > 0)
            offset += count
            self._remaining()
        return len(message)

    def flush(self):
        self._remaining()


def _window(start, end):
    first, last = witness._utc(start), witness._utc(end)
    now = _now()
    _need(first <= now < last and dt.timedelta(0) < last - first <= dt.timedelta(hours=1))
    return first, last


def _wall_remaining(last):
    remaining = (last - _now()).total_seconds()
    _need(remaining > 0)
    return remaining


def _target_check(original_target, target, review):
    target["check"]()
    observation = observer._target_value(original_target, target)
    _need(observation["fixedHostKeyMatched"] is True
          and hashlib.sha256(original_target).hexdigest() == review.target_sha
          and frames._frame(original_target, 65536) == review.target)
    target["check"]()


def observe_manual_session(channel, original_target, directory, *,
                           window_start_utc, window_end_utc, terminal):
    """One already-open manual channel; no generic snapshot supplier or raw reply input."""
    _need(type(channel) is live.LiveChannel and type(terminal) is _BoundedText)
    review = channel.review
    try:
        _need(channel.manual is True and review.manual_protocol is True
              and review.phase == channel.phase == 0 and not channel.failed
              and not review.failed and not review.manual_attempted and not review.offhost_attempted)
        _, last = _window(window_start_utc, window_end_utc)
        _target_check(original_target, channel.target, review)
        channel.read_frame(4096, 30)
        _wall_remaining(last)
        channel.write_frame(original_target, 30)
        # The transport started this conservative budget before the target write.
        channel.read_frame(65536, 1800)
        observed_request = _now()
        prepared = witness._utc(review.snap["challengePreparedAt"])
        last = min(last, prepared + dt.timedelta(seconds=1800))
        _need(witness._utc(window_start_utc) <= prepared <= observed_request < last)
        channel.round_deadline = min(channel.round_deadline,
            time.monotonic() + _wall_remaining(last))

        def guard():
            return min(channel.check_manual_wait(), _wall_remaining(last))

        terminal.guard = guard
        target = review.target
        terminal.write("ACTIVE PRIVATE INSTALLATION: VM is awaiting evidence.\n"
            "Account: " + ascii(target["accountId"]) + " Region: " + ascii(target["region"]) +
            "\nInstance: " + ascii(target["instanceName"]) + " " + ascii(target["instanceArn"]) +
            "\nExact new snapshot name: sanq-runtime-" + review.challenge +
            "\nLocal upper deadline (UTC): " + operator._stamp(last) +
            "\nUse only separately authorized AWS identities; this tool never calls AWS.\n"
            "Place exact sts.json, instance.json, snapshot.json (0600) in " + ascii(directory) +
            "\nAfter observing the exact available snapshot type READY " + review.challenge +
            " <canonical UTC witnessedAt, YYYY-MM-DDTHH:MM:SS.ffffffZ> followed by Enter.\n")
        terminal.flush()
        line = terminal.readline(128)
        prefix = "READY " + review.challenge + " "
        _need(line.startswith(prefix) and line.endswith("\n"))
        witnessed_at = line[len(prefix):-1]
        _need(observed_request < witness._utc(witnessed_at) <= _now())
        guard()
        result = operator.review_and_build(review, directory,
            window_start_utc=window_start_utc, window_end_utc=window_end_utc,
            witnessed_at_utc=witnessed_at, request_sent_at=operator._stamp(observed_request),
            reader=terminal, writer=terminal, budget_check=guard, live_context=True)
        _need(type(result["replyOriginal"]) is bytes and result["evidenceReview"] is not None)
        # No constructedAt is represented as the VM's receive time. The VM checks
        # its own actual send/receive timestamps and its own monotonic deadline.
        guard()
        channel.write_frame(result["replyOriginal"], channel.remaining(),
                            evidence_review=result["evidenceReview"])
        transfer = channel.read_frame(32768, 1800)
        channel.remaining()
        ack = offhost.retain_index(review, result["evidenceReview"], transfer, directory,
                                   operator_confirmed_off_host=True)
        channel.write_frame(ack, channel.remaining())
        report = channel.exit_observation(10000)
        _need(report["outcome"] == "SSH_CHILD_EXIT_ZERO_OBSERVED"
              and all(report[key] is False for key in
                      ("installationComplete", "canExecute", "readyToInstall", "restoreProven")))
        return report
    except BaseException:
        channel.failed = True
        review.failed = True
        raise


@contextlib.contextmanager
def _terminal():
    fd = os.open("/dev/tty", os.O_RDWR | os.O_NOCTTY | os.O_CLOEXEC | os.O_NOFOLLOW | os.O_NONBLOCK)
    try:
        _need(os.isatty(fd))
        os.set_blocking(fd, False)
        yield fd
    finally:
        os.close(fd)


def run_manual_session(target, source_sha, retention_id, directory, *,
                       window_start_utc, window_end_utc, attempt):
    """Private Mac entry; caller owns the accepted profile and separately approved window.

    Requires a local tty confirmation before SSH can start. Not a public CLI.
    No sudoers is installed here; the exact remote grant must already exist.
    """
    _need(sys.platform == "darwin" and os.geteuid() > 0
          and type(attempt) is attempts.Attempt and attempt.target is target
          and (attempt.source, attempt.retention, attempt.directory, attempt.start, attempt.end)
              == (source_sha, retention_id, directory, window_start_utc, window_end_utc))
    _, last = _window(window_start_utc, window_end_utc)
    original_target = observer._target_bytes(target)
    review = frames.Review(source_sha, retention_id, original_target, manual_protocol=True)
    _target_check(original_target, target, review)
    attempt.bind(review)
    with _terminal() as fd:
        # This is pre-submit confirmation, not a reset of any VM exchange budget.
        preflight = time.monotonic() + min(1800, _wall_remaining(last))
        def guard():
            return min(preflight - time.monotonic(), _wall_remaining(last))
        terminal = _BoundedText(fd, fd, guard)
        try:
            token = "START " + source_sha + " " + retention_id
            operator._prompt(terminal, terminal,
                "ACTIVE ROOT INSTALLATION, NOT A DRY RUN. Confirm the independently "
                "approved source/retention and maintenance window, exact target and off-host directory.\n"
                + ascii(review.target["instanceArn"]) + "\n" + ascii(directory) +
                "\nA durable local attempt slot will be consumed before SSH; no retry/reset. "
                "An exact independent VM evidence grant is needed for result readback." +
                "\nWindow ends UTC: " + window_end_utc + "\nType " + token + " to begin.",
                (token + "\n",))
            terminal.flush()
            target["check"]()
            _need(guard() > 0)
            attempt.consume()
            _need(guard() > 0)

            def before_launch():
                _target_check(original_target, target, review)
                _need(observer._target_bytes(target) == original_target)
                attempt.before_launch()
                _need(guard() > 0)

            with live.open_live(target, source_sha, retention_id, review, manual=True,
                                before_launch=before_launch) as channel:
                return observe_manual_session(channel, original_target, directory,
                    window_start_utc=window_start_utc, window_end_utc=window_end_utc, terminal=terminal)
        except BaseException:
            review.failed = True
            raise
