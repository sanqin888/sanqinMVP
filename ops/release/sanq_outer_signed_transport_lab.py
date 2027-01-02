"""R4-P6-B isolated real OpenSSH + real signed-wire lab.

Run only on the dedicated GitHub-hosted disposable Jammy runner.
Not a production launcher, not a test-discovery module, no real Protection,
production keys, sudo authentication, /etc/sanq or live writer.
"""
import json
import os
from pathlib import Path
import pwd
import re
import secrets
import select
import shlex
import signal
import socket
import stat
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sanq_deploy as transport
import sanq_outer_launch as launch
from sanq_outer_live_signatures import NAMESPACE, TRUST_PRINCIPALS, PinnedMacOpenSSHVerifier
from sanq_outer_perimeter import Journal, PerimeterRejected, Scope, canonical, digest, need
from sanq_outer_public_exchange import PipeFrames, _signed_frame, _verified_frame
from sanq_outer_session_cli import Wire, _mac_hello, _vm_hello, writer

WORKFLOW = "R4-P6B isolated signed SSH lab"
NORMAL = frozenset(("normal", "review-normal"))
BAD_HELLO = frozenset(("hello-ack-missing", "hello-ack-wrong-digest",
                       "hello-ack-wrong-binding", "hello-ack-wrong-signer"))
MODES = ("normal", "review-normal", "wrong-signer", "wrong-binding", "partial-frame",
         "read-deadline", "drop-finish", "kill-ssh", "nonzero-after-finish", "trailing-after-finish",
         "hello-ack-missing", "hello-ack-wrong-digest", "hello-ack-wrong-binding",
         "hello-ack-wrong-signer")
HELLO_ACCEPTED = {"kind": "synthetic-only-hello-accepted", "canExecute": False}
HELLO_ERRORS = {"hello-ack-wrong-digest": "hello acknowledgement differs",
                "hello-ack-wrong-binding": "session message binding differs",
                "hello-ack-wrong-signer": "independent signature verification failed"}
PARTIAL = b'{"statement":'
RESULT = {"outcome": "SYNTHETIC_SIGNED_RESULT", "canExecute": False, "liveMutationEnabled": False}
INTENT = {"kind": "synthetic-only-wire-intent", "canExecute": False}
ACK = {"kind": "synthetic-only-wire-finish", "canExecute": False}
ENV = {"PATH": "/usr/bin:/bin", "LC_ALL": "C", "LANG": "C", "SSH_ASKPASS_REQUIRE": "never"}


def synthetic_scope(mode):
    # No production identity or configured round. Bind the actual wire to this
    # deliberately distinct scope and fail before opening any loopback peer.
    scope = Scope(digest(mode.encode())[:40], "1"*64, "0"*24, "2"*64,
                  "3"*64, "4"*64, "5"*64, "2026-01-01T00:00:00Z",
                  "2026-01-01T01:00:00Z")
    need(writer.live_mutation_enabled(scope) is False
         and writer.live_mutation_enabled(None) is False, "synthetic gate differs")
    try:
        writer.require_live_round(scope)
    except PerimeterRejected as exc:
        need(str(exc) == "LIVE_WRITE_NOT_AUTHORIZED", "unexpected synthetic rejection")
    else:
        raise PerimeterRejected("synthetic scope admitted to writer")
    return scope


def hosted():
    need(sys.platform == "linux" and sys.version_info[:2] == (3, 10)
         and os.geteuid() != 0 and sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode
         and os.environ.get("GITHUB_ACTIONS") == "true"
         and os.environ.get("RUNNER_ENVIRONMENT") == "github-hosted"
         and os.environ.get("GITHUB_REPOSITORY") == "sanqin888/sanqinMVP"
         and os.environ.get("GITHUB_WORKFLOW") == WORKFLOW
         and os.environ.get("GITHUB_EVENT_NAME") == "pull_request",
         "only the dedicated disposable hosted Jammy PR runner may start the SSH lab")
    for binary in ("/usr/bin/ssh", "/usr/bin/ssh-keygen", "/usr/sbin/sshd",
                   "/usr/bin/sudo", "/usr/bin/timeout"):
        need(os.path.isfile(binary) and os.access(binary, os.X_OK), "reviewed lab tool absent: " + binary)
    synthetic_scope("hosted")
    need(Path("/run/sshd").is_dir(), "stock runner sshd privilege-separation directory absent")


def local_root(root):
    home = Path(pwd.getpwuid(os.getuid()).pw_dir).resolve()
    s = root.lstat()
    need(root.is_absolute() and root.parent.resolve() == home
         and root.name.startswith("sanq-r4-signed-lab-")
         and stat.S_ISDIR(s.st_mode) and s.st_uid == os.getuid()
         and stat.S_IMODE(s.st_mode) == 0o700,
         "not a private synthetic lab root")


def create_file(path, raw):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, "wb") as f:
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())


def read_meta(root):
    raw = (root / "lab.json").read_bytes()
    value = json.loads(raw)
    need(canonical(value) == raw and set(value) == {"kind", "port", "operatorTrust", "vmTrust"}
         and value["kind"] == "sanq-r4-signed-loopback-lab-v1"
         and type(value["port"]) is int and 1024 < value["port"] < 65536,
         "invalid synthetic lab metadata")
    return value


def verifier(root, meta):
    # Both simulated peers deliberately use the public-byte verifier; the
    # production VM root-only allowed-signers directory is NOT touched.
    return PinnedMacOpenSSHVerifier(
        (root / "operator.allowed_signers").read_bytes(),
        (root / "vm.allowed_signers").read_bytes(),
        operator_allowed_signers_sha256=meta["operatorTrust"],
        vm_allowed_signers_sha256=meta["vmTrust"])


def sign(root, role, raw):
    need(role in ("mac", "vm") and 0 < len(raw) <= 8192, "invalid lab signing request")
    key = root / ("operator" if role == "mac" else "vm")
    result = subprocess.run(["/usr/bin/ssh-keygen", "-Y", "sign", "-f", str(key), "-n", NAMESPACE],
                            input=raw, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            env=ENV, cwd="/", timeout=5, check=False)
    need(result.returncode == 0 and 0 < len(result.stdout) <= 8192,
         "synthetic signature command failed")
    return result.stdout


def binding(meta, mode):
    return {"configSha256": digest(canonical(meta)),
            "scopeSha256": synthetic_scope(mode).sha256,
            "phase": "review" if mode == "review-normal" else "preflight"}


def peer(root):
    # A forced command accepts exactly one invented lab command and only a
    # loopback connection to the independently allocated lab listener.
    local_root(root)
    meta = read_meta(root)
    connection = os.environ.get("SSH_CONNECTION", "").split()
    need(len(connection) == 4 and connection[0] == connection[2] == "127.0.0.1"
         and connection[3] == str(meta["port"]), "not the loopback lab SSH peer")
    command = os.environ.get("SSH_ORIGINAL_COMMAND", "")
    need(command in {"sanq-r4-lab " + mode for mode in MODES}, "unknown lab phase")
    mode = command.removeprefix("sanq-r4-lab ")
    synthetic_scope(mode)
    case = root / ("case-" + mode)
    v = verifier(root, meta)
    deadline = time.monotonic() + 18

    def guard():
        need(time.monotonic() < deadline, "synthetic peer budget elapsed")

    def worker():
        channel = PipeFrames(0, 1)
        common = binding(meta, mode)
        nonce = secrets.token_hex(12)
        ready = dict(kind="session-ready", configSha256=common["configSha256"],
                     scopeSha256=common["scopeSha256"], vmNonce=nonce)
        channel.write(_signed_frame(ready, sign(root, "vm", canonical(ready))), deadline, check=guard)
        request = _verified_frame(channel.read(deadline, check=guard), v, "mac", receipt=False)["statement"]
        client_nonce = request.get("sessionNonce")
        need(type(client_nonce) is str and re.fullmatch(r"[0-9a-f]{24}", client_nonce),
             "invalid synthetic client session nonce")
        common.update(vmNonce=nonce, sessionNonce=client_nonce)
        need(request == dict(common, kind="request", payload={}), "synthetic request binding differs")
        wire = Wire(channel, v, lambda raw: sign(root, "vm", raw), common, deadline, guard, "vm", scope=synthetic_scope(mode))
        with Journal(case / "wire", create=True) as journal:
            journal.append("intent.json", INTENT)
            # Use the actual production hello helpers, even in fault cases.
            try:
                _vm_hello(wire)
            except PerimeterRejected as exc:
                if mode in HELLO_ERRORS:
                    reason = HELLO_ERRORS[mode]
                    need(reason in str(exc), "unexpected hello ACK rejection")
                    with Journal(case / "hello-rejected", create=True) as evidence:
                        evidence.append("rejected.json", {"reason": reason, "canExecute": False})
                raise
            with Journal(case / "hello", create=True) as evidence:
                evidence.append("accepted.json", HELLO_ACCEPTED)
            # Publish only after the accepted original has been fsynced and read back.
            (case / "hello-published").mkdir(mode=0o700)
            need(mode not in BAD_HELLO, "invalid lab acknowledgement reached the result phase")
            if mode in ("kill-ssh", "read-deadline"):
                # A bounded no-response phase; only a synthetic worker and no
                # host actions. The original supervisor owns its lifetime.
                time.sleep(12)
                raise PerimeterRejected("synthetic no-response phase expired")
            if mode == "partial-frame":
                written = os.write(1, PARTIAL)
                need(written == len(PARTIAL), "synthetic partial-frame injection was not complete")
                with Journal(case / "injection", create=True) as evidence:
                    evidence.append("partial.json", {"bytesWritten": written, "sha256": digest(PARTIAL)})
                os._exit(7)
            if mode == "wrong-signer":
                wire.signer = lambda raw: sign(root, "mac", raw)
            if mode == "wrong-binding":
                wire.common = dict(common, sessionNonce="0"*24 if client_nonce != "0"*24 else "1"*24)
            wire.send(common["phase"] + "-result", RESULT)
            wire.common = common
            need(wire.receive("session-finish") == {"received": True}, "synthetic finish differs")
            channel.check_idle()
            journal.append("ack.json", ACK)
            if mode == "nonzero-after-finish":
                os._exit(7)
            if mode == "trailing-after-finish":
                os.write(1, b"unexpected lab trailing bytes\n")

    try:
        launch.supervise_vm(worker, deadline)
    except launch.LaunchRejected:
        with Journal(case / "terminal", create=True) as journal:
            journal.append("exit.json", {"outcome": "LAB_PEER_REJECTED_OR_UNKNOWN", "canExecute": False})
            journal.append("published.json", {"kind": "synthetic-terminal-publication"})
        return 1
    with Journal(case / "terminal", create=True) as journal:
        journal.append("exit.json", {"outcome": "LAB_PEER_EXIT_0", "canExecute": False})
        journal.append("published.json", {"kind": "synthetic-terminal-publication"})
    return 0


def run_checked(argv, *, timeout=10):
    result = subprocess.run(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            env=ENV, cwd="/", timeout=timeout, check=False)
    if result.returncode != 0:
        print("LAB_PREPARATION_FAILED", Path(argv[0]).name,
              result.stderr[:2048].decode("utf-8", errors="replace"), file=sys.stderr, flush=True)
        raise PerimeterRejected("lab preparation command failed")
    return result.stdout


def create_materials(root):
    for name in ("host", "login", "operator", "vm"):
        run_checked(["/usr/bin/ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(root / name)])
    def pub(name):
        parts = (root / (name + ".pub")).read_bytes().split()
        need(len(parts) >= 2 and parts[0] == b"ssh-ed25519", "unexpected synthetic key type")
        return b" ".join(parts[:2])
    operator = TRUST_PRINCIPALS["mac"].encode() + b" " + pub("operator") + b"\n"
    vm = TRUST_PRINCIPALS["vm"].encode() + b" " + pub("vm") + b"\n"
    create_file(root / "operator.allowed_signers", operator)
    create_file(root / "vm.allowed_signers", vm)
    create_file(root / "known_hosts", transport.ALIAS.encode() + b" " + pub("host") + b"\n")
    create_file(root / "authorized_keys", b"restrict " + pub("login") + b"\n")
    # No listener exists until the independently scoped SSH daemon starts.
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    meta = {"kind": "sanq-r4-signed-loopback-lab-v1", "port": port,
            "operatorTrust": digest(operator), "vmTrust": digest(vm)}
    create_file(root / "lab.json", canonical(meta))
    return meta


def daemon_config(root, meta, user):
    need(re.fullmatch(r"[a-z_][a-z0-9_-]*", user) and user != "root", "lab login is not unprivileged")
    # Root daemon only on the disposable CI runner; its config and keys live
    # entirely in this private fresh directory, with a single forced command.
    command = "exec " + shlex.join([sys.executable, "-I", "-S", "-B",
                                   str(Path(__file__).resolve()), "--peer", str(root)])
    for p in (root, Path(__file__).resolve(), Path(sys.executable)):
        need(not any(ch.isspace() or ch in '\"\\' for ch in str(p)), "unsupported lab path")
    config = "\n".join((
        "AddressFamily inet", "ListenAddress 127.0.0.1", "Port " + str(meta["port"]),
        "HostKey " + str(root / "host"), "PidFile " + str(root / "sshd.pid"),
        "AuthorizedKeysFile " + str(root / "authorized_keys"), "StrictModes yes",
        "AllowUsers " + user, "PermitRootLogin no", "PubkeyAuthentication yes",
        "PasswordAuthentication no", "KbdInteractiveAuthentication no",
        "AuthenticationMethods publickey", "UsePAM yes", "PermitEmptyPasswords no",
        "DisableForwarding yes", "PermitTTY no", "PermitUserEnvironment no",
        "PermitUserRC no", "PrintMotd no", "PrintLastLog no", "LogLevel ERROR",
        "ForceCommand " + command, "",
    ))
    path = root / "sshd_config"
    create_file(path, config.encode("ascii"))
    return path


def wait_listener(process, port):
    end = time.monotonic() + 10
    while time.monotonic() < end:
        need(process.poll() is None, "isolated sshd exited before readiness")
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.2):
                return
        except OSError:
            time.sleep(0.1)
    raise PerimeterRejected("isolated sshd listener deadline")


def eof(stream, deadline):
    need(time.monotonic() < deadline and bool(select.select(
        [stream], [], [], max(0, deadline - time.monotonic()))[0]), "SSH trailing read deadline")
    return os.read(stream.fileno(), 1) == b""


def wait_terminal(case):
    end = time.monotonic() + 12
    while time.monotonic() < end:
        if (case / "terminal" / "published.json").is_file():
            with Journal(case / "terminal") as journal:
                return journal.read("exit.json")
        time.sleep(0.1)
    raise PerimeterRejected("remote lab supervisor terminal evidence missing; UNKNOWN")


def run_case(root, meta, user, mode):
    case = root / ("case-" + mode)
    case.mkdir(mode=0o700)
    target = {"directory": root, "host": "127.0.0.1"}
    argv = transport._ssh_argv(target, {"remote": "sanq-r4-lab " + mode}, root / "login")
    need(argv[:5] == ["/usr/bin/ssh", "-F", "/dev/null", "-n", "-T"],
         "original SSH option prefix differs")
    del argv[3]  # preserve pipes as in the original R4 session
    argv[argv.index("-p") + 1] = str(meta["port"])
    argv[argv.index("-l") + 1] = user
    # Lab-only destination/login/forced command/key; no production profile or agent.
    deadline = time.monotonic() + 20
    v = verifier(root, meta)
    receipt = None
    rejection = None
    with subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          env=ENV, cwd="/", start_new_session=True, bufsize=0) as proc:
        try:
            def guard():
                need(time.monotonic() < deadline and proc.poll() is None, "lab SSH ended")
                need(not select.select([proc.stderr], [], [], 0)[0], "lab SSH diagnostic or disconnect")
            channel = PipeFrames(proc.stdout.fileno(), proc.stdin.fileno())
            common = binding(meta, mode)
            ready = _verified_frame(channel.read(deadline, check=guard), v, "vm", receipt=False)["statement"]
            nonce = ready.get("vmNonce")
            need(type(nonce) is str and re.fullmatch(r"[0-9a-f]{24}", nonce)
                 and ready == {"kind": "session-ready", "configSha256": common["configSha256"],
                               "scopeSha256": common["scopeSha256"], "vmNonce": nonce},
                 "unexpected lab readiness")
            common.update(vmNonce=nonce, sessionNonce=secrets.token_hex(12))
            wire = Wire(channel, v, lambda raw: sign(root, "mac", raw), common, deadline, guard, "mac", scope=synthetic_scope(mode))
            wire.send("request", {})
            if mode in BAD_HELLO:
                # Deliberately bypass the client helper only to inject a bad
                # acknowledgement into the actual VM helper over OpenSSH.
                hello = wire.receive("hello")
                need(set(hello) == {"liveMutationEnabled", "helloNonce"}
                     and hello["liveMutationEnabled"] is False
                     and type(hello["helloNonce"]) is str
                     and re.fullmatch(r"[0-9a-f]{24}", hello["helloNonce"]),
                     "synthetic challenge differs")
                channel.check_idle()
                if mode != "hello-ack-missing":
                    hello_sha = digest(canonical(hello))
                    if mode == "hello-ack-wrong-digest":
                        hello_sha = ("0" if hello_sha[0] != "0" else "1") + hello_sha[1:]
                    if mode == "hello-ack-wrong-binding":
                        wire.common = dict(common, sessionNonce="0"*24 if common["sessionNonce"] != "0"*24 else "1"*24)
                    if mode == "hello-ack-wrong-signer":
                        wire.signer = lambda raw: sign(root, "vm", raw)
                    wire.send("hello-ack", {"helloSha256": hello_sha})
                    # Observe peer rejection before closing stdin, so an EOF
                    # cannot masquerade as rejection of the sent invalid ACK.
                    need(proc.wait(timeout=8) != 0, "invalid signed hello ACK returned success")
                rejection = "EXPECTED_HELLO_ACK_REJECTION"
            else:
                _mac_hello(wire)
            if mode in BAD_HELLO:
                pass
            elif mode == "kill-ssh":
                # A true forced loss of the already authenticated local SSH
                # process, not a simulated return code.
                # Local synthetic journal observation only; no extra wire frame.
                end = time.monotonic() + 5
                while not (case / "hello-published").is_dir():
                    guard()
                    need(time.monotonic() < end, "peer hello admission not observed")
                    time.sleep(0.02)
                os.killpg(proc.pid, signal.SIGKILL)
                need(proc.wait(timeout=5) == -signal.SIGKILL, "local SSH kill not observed")
                rejection = "REAL_SSH_KILLED_BEFORE_RESULT"
            else:
                if mode == "read-deadline":
                    wire.deadline = time.monotonic() + 0.5
                try:
                    received = wire.receive(common["phase"] + "-result")
                except PerimeterRejected as exc:
                    message = str(exc)
                    predicates = {
                        "wrong-signer": ("independent signature verification failed",),
                        "wrong-binding": ("session message binding differs",),
                        "partial-frame": ("disconnected", "SSH ended", "SSH diagnostic"),
                        "read-deadline": ("transport deadline exceeded",),
                    }
                    need(mode in predicates and any(p in message for p in predicates[mode]),
                         "unexpected signed-result rejection")
                    rejection = "EXPECTED_SIGNED_RESULT_REJECTION"
                else:
                    need(received == RESULT, "synthetic result differs")
                    if mode == "drop-finish":
                        rejection = "SIGNED_RESULT_WITHOUT_FINISH"
                    else:
                        need(mode in NORMAL or mode in ("nonzero-after-finish", "trailing-after-finish"),
                             "fault unexpectedly produced an accepted result")
                        wire.send("session-finish", {"received": True})
                        rc = proc.wait(timeout=8)
                        end = time.monotonic() + 2
                        stdout_eof = eof(proc.stdout, end)
                        stderr_eof = eof(proc.stderr, end)
                        if mode in NORMAL:
                            need(rc == 0 and stdout_eof and stderr_eof, "normal signed SSH final exit differs")
                            receipt = RESULT
                        elif mode == "nonzero-after-finish":
                            need(rc != 0, "valid frames incorrectly masked nonzero SSH exit")
                            rejection = "SIGNED_FINISH_BUT_NONZERO_EXIT"
                        else:
                            need(rc == 0 and not stdout_eof and stderr_eof, "trailing-byte fault not observed")
                            rejection = "SIGNED_FINISH_BUT_TRAILING_BYTES"
            if rejection:
                if proc.poll() is None:
                    proc.stdin.close()
                    proc.wait(timeout=12)
                if mode != "trailing-after-finish":
                    need(proc.returncode != 0, "aborted signed session returned success")
        finally:
            if not proc.stdin.closed:
                proc.stdin.close()
            transport._stop_local(proc)
            if proc.poll() is None:
                proc.kill()
                proc.wait(timeout=3)
                raise PerimeterRejected("local SSH teardown exceeded bound")
    terminal = wait_terminal(case)
    if mode in BAD_HELLO:
        need(not (case / "hello").exists() and not (case / "hello-published").exists(),
             "invalid ACK reached the accepted hello phase")
        if mode in HELLO_ERRORS:
            with Journal(case / "hello-rejected") as evidence:
                need(evidence.names() == {"rejected.json"} and evidence.read("rejected.json") ==
                     {"reason": HELLO_ERRORS[mode], "canExecute": False},
                     "precise signed hello rejection evidence differs")
    else:
        need((case / "hello-published").is_dir(), "hello admission publication missing")
        with Journal(case / "hello") as evidence:
            need(evidence.names() == {"accepted.json"}
                 and evidence.read("accepted.json") == HELLO_ACCEPTED,
                 "signed hello admission evidence differs")
    if mode == "partial-frame":
        with Journal(case / "injection") as evidence:
            need(evidence.names() == {"partial.json"} and evidence.read("partial.json") ==
                 {"bytesWritten": len(PARTIAL), "sha256": digest(PARTIAL)},
                 "partial-frame injection evidence differs")
    with Journal(case / "wire") as journal:
        need(journal.read("intent.json") == INTENT
             and (case / "wire" / "intent.json").read_bytes() == canonical(INTENT), "lab intent changed")
        ack = mode in NORMAL or mode in ("nonzero-after-finish", "trailing-after-finish")
        expected_names = {"intent.json", "ack.json"} if ack else {"intent.json"}
        need(journal.names() == expected_names, "unexpected synthetic ack inventory")
        if ack:
            need(journal.read("ack.json") == ACK, "lab ack differs")
        try:
            journal.append("intent.json", INTENT)
        except FileExistsError:
            pass
        else:
            raise PerimeterRejected("synthetic intent unexpectedly overwritten")
        need((case / "wire" / "intent.json").read_bytes() == canonical(INTENT), "lab intent altered after reject")
    expected_terminal = "LAB_PEER_EXIT_0" if mode in NORMAL or mode == "trailing-after-finish" else "LAB_PEER_REJECTED_OR_UNKNOWN"
    need(terminal == {"outcome": expected_terminal, "canExecute": False}, "remote supervisor terminal differs")
    need((receipt == RESULT and rejection is None) if mode in NORMAL else
         (receipt is None and rejection is not None), "synthetic result incorrectly accepted")
    print(canonical({"mode": mode, "client": "SIGNED_SSH_EXIT_0" if receipt else rejection,
                     "peer": expected_terminal, "intentPreserved": True, "ackObserved": ack,
                     "helloAccepted": mode not in BAD_HELLO,
                     "canExecute": False}).decode("ascii"), end="", flush=True)


def wait_listener_closed(port):
    end = time.monotonic() + 3
    while time.monotonic() < end:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.2):
                pass
        except ConnectionRefusedError:
            return
        time.sleep(0.1)
    raise PerimeterRejected("disposable sshd listener still present or unknown")


def main():
    hosted()
    user = pwd.getpwuid(os.getuid()).pw_name
    with tempfile.TemporaryDirectory(prefix="sanq-r4-signed-lab-", dir=pwd.getpwuid(os.getuid()).pw_dir) as tmp:
        root = Path(tmp)
        local_root(root)
        meta = create_materials(root)
        cfg = daemon_config(root, meta, user)
        run_checked(["/usr/bin/sudo", "-n", "/usr/sbin/sshd", "-t", "-f", str(cfg)])
        # Expiry independent of Python parent teardown. No service units,
        # machine-wide config, firewall or accounts altered.
        with open(root / "daemon.stderr", "xb") as log:
            with subprocess.Popen(["/usr/bin/sudo", "-n", "/usr/bin/timeout", "-k", "5s", "180s",
                                   "/usr/sbin/sshd", "-D", "-e", "-f", str(cfg)],
                                  stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=log,
                                  env=ENV, cwd="/", start_new_session=True) as daemon:
                try:
                    wait_listener(daemon, meta["port"])
                    for mode in MODES:
                        print("LAB_BEGIN", mode, flush=True)
                        run_case(root, meta, user, mode)
                except BaseException:
                    # Only bounded daemon diagnostics, not any generated key files.
                    print("LAB_DAEMON_DIAGNOSTICS", (root / "daemon.stderr").read_bytes()[-4096:]
                          .decode("utf-8", errors="replace"), file=sys.stderr, flush=True)
                    raise
                finally:
                    if daemon.poll() is None:
                        daemon.terminate()
                        try:
                            daemon.wait(timeout=8)
                        except subprocess.TimeoutExpired:
                            daemon.kill()
                            daemon.wait(timeout=3)
                            raise PerimeterRejected("disposable sshd teardown uncertain")
        wait_listener_closed(meta["port"])
        print("R4_P6C_ISOLATED_SIGNED_HELLO_SSH_LAB_PASS; CAN_EXECUTE_FALSE", flush=True)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--peer":
        sys.exit(peer(Path(sys.argv[2])))
    need(len(sys.argv) == 1, "unsupported lab entry")
    main()
