"""Explicit Mac manual first-install command. Not an AWS or sudoers grant.

A separately approved maintenance window, trusted checkout, fixed profile and
exact VM grants are required. Exit zero is an observation, NOT installation
success or restore proof. Never use this command for a dry run.
"""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import re
import sys

# Fixed topological order; lazy imports in evidence/offhost are resolved from
# these same instances. No sys.path insertion, environment, or cwd import.
SIBLINGS = ("sanq_install", "sanq_install_frames", "sanq_install_evidence",
            "sanq_install_aws_metadata", "sanq_install_manual_witness",
            "sanq_install_offhost", "sanq_install_manual_admission",
            "sanq_install_manual_operator", "sanq_install_attempt",
            "sanq_install_live", "sanq_install_manual_live_peer")


def _load_modules():
    if not (sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode):
        raise RuntimeError("use the fixed isolated launcher")
    root = Path(__file__).resolve().parent
    names = (*SIBLINGS, "sanq_deploy")
    if any(name in sys.modules for name in names):
        raise RuntimeError("unexpected preloaded installation module")
    modules = {}
    for name in SIBLINGS:
        path = root / (name + ".py")
        if path.resolve() != path or not path.is_file():
            raise RuntimeError("unexpected fixed sibling path")
        if name == "sanq_install":
            transport_path = root / "sanq_deploy.py"
            if transport_path.resolve() != transport_path or not transport_path.is_file():
                raise RuntimeError("unexpected fixed transport path")
        spec = importlib.util.spec_from_file_location(name, path)
        if spec is None or spec.loader is None:
            raise RuntimeError("fixed sibling unavailable")
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
        if Path(module.__file__) != path:
            raise RuntimeError("fixed sibling identity differs")
        modules[name] = module
        if name == "sanq_install":
            # The read-only observer already loads its fixed transport sibling.
            # Reuse that exact instance under the ordinary import name, so the
            # live peer sees the same signals and exception classes.
            transport = module.transport
            if Path(transport.__file__) != transport_path or "sanq_deploy" in sys.modules:
                raise RuntimeError("unexpected transport identity")
            sys.modules["sanq_deploy"] = transport
            modules["sanq_deploy"] = transport
    peer = modules["sanq_install_manual_live_peer"]
    if not (peer.observer is modules["sanq_install"]
            and peer.attempts is modules["sanq_install_attempt"]
            and peer.live is modules["sanq_install_live"]
            and peer.frames is modules["sanq_install_frames"]
            and peer.live.transport is modules["sanq_deploy"]
            and peer.live.evidence is modules["sanq_install_evidence"]
            and peer.operator.evidence is peer.live.evidence):
        raise RuntimeError("inconsistent installation module instances")
    return modules


def _hex(value, length):
    if re.fullmatch("[a-f0-9]{" + str(length) + "}", value) is None:
        raise argparse.ArgumentTypeError("expected exact lowercase hexadecimal identity")
    return value


def _arguments(argv):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    commands = parser.add_subparsers(dest="command", required=True)
    submit = commands.add_parser("submit-manual", allow_abbrev=False,
        help="ACTIVE installation, requires separately approved VM grants")
    submit.add_argument("--source-sha", required=True, type=lambda s: _hex(s, 40))
    submit.add_argument("--retention-id", required=True, type=lambda s: _hex(s, 64))
    submit.add_argument("--offhost-directory", required=True)
    submit.add_argument("--window-start-utc", required=True)
    submit.add_argument("--window-end-utc", required=True)
    flags = [part.partition("=")[0] for part in argv if part.startswith("--")]
    if len(flags) != len(set(flags)):
        parser.error("duplicate options are not accepted")
    return parser.parse_args(argv)


FALSE_FLAGS = ("installationComplete", "canExecute", "readyToInstall", "restoreProven")


def _report(args, outcome, *, attempt=None, exit_observed=False, evidence=None):
    return {"schemaVersion": 1, "kind": "sanq-install-manual-client-observation",
            "outcome": outcome, "sourceSha": args.source_sha, "retentionId": args.retention_id,
            "localAttemptConsumedOrUnknown": bool(attempt and attempt.consumed),
            "localAttemptDurableObserved": bool(attempt and attempt.durable),
            "launchBoundaryReached": bool(attempt and attempt.launch_boundary_reached),
            "sshChildExitZeroObserved": exit_observed,
            "privilegedEvidenceMatched": evidence is not None,
            "privilegedEvidence": evidence,
            **{key: False for key in FALSE_FLAGS}}


def _exit_matched(report):
    return (type(report) is dict and set(report) == {
        "schemaVersion", "kind", "outcome", "liveTransportExitObserved", *FALSE_FLAGS}
        and type(report["schemaVersion"]) is int and report["schemaVersion"] == 1
        and report["kind"] == "sanq-install-live-transport-observation"
        and report["outcome"] == "SSH_CHILD_EXIT_ZERO_OBSERVED"
        and report["liveTransportExitObserved"] is True
        and all(report[key] is False for key in FALSE_FLAGS))


def _readback(args, target, attempt, report, modules):
    observer = modules["sanq_install"]
    frames = modules["sanq_install_frames"]
    transport = modules["sanq_deploy"]
    review = attempt.review
    frames._need(_exit_matched(report) and attempt.launch_boundary_reached and type(review) is frames.Review
        and review.manual_protocol and review.phase == 3 and not review.failed
        and frames._hex(review.installation, 64) and frames._hex(review.offhost_ack_sha, 64)
        and (review.source, review.retention) == (args.source_sha, args.retention_id))
    attempt.verify()
    frames._need(observer._target_bytes(target) == frames._canonical(review.target))
    # Separate fixed read-only root grant. Never submit a second time; no query
    # on failed/unknown live exit. The original VM owns this evidence.
    operation = observer._operation(["evidence", "--source-sha", args.source_sha,
                                     "--retention-id", args.retention_id])
    code, output, _ = transport._execute(target, operation)
    frames._need(type(code) is int and code == 0)
    value = observer._evidence_observation(operation, output)
    frames._need(value["schemaVersion"] == 2 and value["admissionMode"] == frames.MANUAL_METHOD
                 and value["installationId"] == review.installation)
    attempt.verify()
    frames._need(observer._target_bytes(target) == frames._canonical(review.target))
    return value


def _run(args, modules):
    transport = modules["sanq_deploy"]
    peer = modules["sanq_install_manual_live_peer"]
    attempts = modules["sanq_install_attempt"]
    attempt = None
    exit_observed = False
    try:
        transport._need(sys.platform == "darwin" and os.geteuid() > 0
                        and sys.implementation.name == "cpython"
                        and sys.version_info[:2] == (3, 14),
                        "active manual install requires the unprivileged Mac CPython 3.14 launcher")
        with transport._signals(), transport._profile() as target:
            attempt = attempts.Attempt(target, args.source_sha, args.retention_id,
                args.offhost_directory, window_start_utc=args.window_start_utc,
                window_end_utc=args.window_end_utc)
            report = peer.run_manual_session(target, args.source_sha, args.retention_id,
                args.offhost_directory, window_start_utc=args.window_start_utc,
                window_end_utc=args.window_end_utc, attempt=attempt)
            # Only the exact peer exit observation may cause readback. A readback
            # failure never changes an observed exit into durable install success.
            exit_observed = _exit_matched(report)
            value = _readback(args, target, attempt, report, modules)
        result = _report(args, "SSH_EXIT_AND_PRIVILEGED_ORIGINALS_MATCHED",
                         attempt=attempt, exit_observed=True, evidence=value)
        code = 0
    except transport.ClientInterrupted as error:
        result = _report(args, "BLOCKED_OR_UNKNOWN_NO_RESUBMIT", attempt=attempt,
                         exit_observed=exit_observed)
        code = 128 + error.number
    except (transport.ClientError, OSError, ValueError, RuntimeError, TypeError,
            KeyError, NotImplementedError, transport.subprocess.SubprocessError):
        result = _report(args, "BLOCKED_OR_UNKNOWN_NO_RESUBMIT", attempt=attempt,
                         exit_observed=exit_observed)
        code = 1
    # No raw errors, AWS material, credentials or arbitrary remote output.
    print(json.dumps(result, sort_keys=True, separators=(",", ":"), ensure_ascii=True))
    if code:
        print("本次受阻或远端结果未知；禁止重交。使用原身份的只读 status/evidence 核查；"
              "未到达本次启动边界也不代表既往任务不存在。", file=sys.stderr)
    else:
        print("SSH 退出及 VM 原件结构已核对；不证明历史 clean exit、安装完成或可恢复。", file=sys.stderr)
    return code


def main(argv=None):
    # Help is deliberately after module loading: it exercises the real isolated
    # import graph without inspecting profiles, starting SSH or writing files.
    try:
        modules = _load_modules()
    except (ImportError, OSError, RuntimeError, ValueError, AttributeError, SyntaxError):
        print("固定隔离模块加载失败；未发起安装。", file=sys.stderr)
        return 1
    return _run(_arguments(sys.argv[1:] if argv is None else argv), modules)


if __name__ == "__main__":
    raise SystemExit(main())
