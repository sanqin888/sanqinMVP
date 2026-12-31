"""Standalone, separately reviewed R4 source launcher (NOT a Kit member).

Install only after independent review of the launcher bytes and config. Never
resolve project imports from an operator-writable checkout on the VM.
"""
import hashlib
import importlib.abc
import importlib.util
import json
import os
from pathlib import Path
import pwd
import re
import select
import signal
import stat
import sys
import time


VM_ROOT = Path("/opt/sanq/perimeter-entry")
MAC_NAME = ".sanq-perimeter-entry"
MAX_SESSION = 1800
SOURCE_PATHS = tuple("ops/release/" + name + ".py" for name in (
    "sanq_deploy", "sanq_outer_session_cli", "sanq_outer_history",
    "sanq_outer_timer_exit", "sanq_outer_perimeter", "sanq_outer_bound_entry",
    "sanq_outer_live_mutations", "sanq_outer_live_authority",
    "sanq_outer_live_signatures", "sanq_outer_live_identity",
    "sanq_outer_live_probe", "sanq_outer_protection_binding",
    "sanq_outer_public_exchange", "sanq_outer_tagged_http",
    "sanq_outer_nginx_drain", "sanq_outer_clover_generation",
    "sanq_outer_live_foundation", "install_minimal_executor", "release_contract",
)) + tuple("ops/runtime/" + name + ".py" for name in (
    "build_bundle", "versioned_release_contract", "runtime_trust"))
CONFIG_FIELDS = {"kind", "sourceCommit", "sourceFiles", "scopeSha256",
                 "candidateSha256", "sshHostKeySha256", "targetHost",
                 "operatorAllowedSignersSha256", "vmAllowedSignersSha256"}
PHASES = ("preflight", "witness", "isolate", "review", "exit")


class LaunchRejected(RuntimeError):
    pass


def require(ok, reason):
    if not ok:
        raise LaunchRejected(reason)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
            + "\n").encode("ascii")


def stamp(s):
    return (s.st_dev, s.st_ino, s.st_mode, s.st_uid, s.st_gid,
            s.st_nlink, s.st_size, s.st_mtime_ns, s.st_ctime_ns)


def directory(path, uid, *, private=True):
    s = path.lstat()
    require(stat.S_ISDIR(s.st_mode) and s.st_uid == uid
            and (uid != 0 or s.st_gid == 0)
            and not stat.S_IMODE(s.st_mode) & 0o022
            and (not private or stat.S_IMODE(s.st_mode) == 0o700),
            "untrusted entry directory")
    return s


def private_file(path, uid, maximum):
    directory(path.parent, uid)
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC)
    try:
        before = os.fstat(fd)
        require(stat.S_ISREG(before.st_mode) and before.st_uid == uid
                and (uid != 0 or before.st_gid == 0) and before.st_nlink == 1
                and stat.S_IMODE(before.st_mode) in (0o400, 0o600)
                and 0 < before.st_size <= maximum, "untrusted entry original")
        raw = bytearray()
        while len(raw) < before.st_size:
            piece = os.read(fd, min(65536, before.st_size-len(raw)))
            require(bool(piece), "short entry original")
            raw.extend(piece)
        require(stamp(before) == stamp(os.fstat(fd)) == stamp(path.lstat()),
                "entry original changed")
        return bytes(raw)
    finally:
        os.close(fd)


def config_value(raw):
    value = json.loads(raw)
    require(type(value) is dict and set(value) == CONFIG_FIELDS
            and value["kind"] == "sanq-r4-perimeter-entry-v1"
            and canonical(value) == raw, "invalid independently reviewed config")
    hex64 = lambda x: type(x) is str and re.fullmatch(r"[0-9a-f]{64}", x)
    require(type(value["sourceCommit"]) is str
            and re.fullmatch(r"[0-9a-f]{40}", value["sourceCommit"])
            and type(value["sourceFiles"]) is dict
            and set(value["sourceFiles"]) == set(SOURCE_PATHS)
            and all(hex64(p) for p in value["sourceFiles"].values())
            and type(value["candidateSha256"]) is dict
            and set(value["candidateSha256"]) == {"api", "web"}
            and all(hex64(p) for p in value["candidateSha256"].values())
            and all(hex64(value[k]) for k in ("scopeSha256", "sshHostKeySha256",
                "operatorAllowedSignersSha256", "vmAllowedSignersSha256"))
            and value["operatorAllowedSignersSha256"] != value["vmAllowedSignersSha256"]
            and type(value["targetHost"]) is str
            and re.fullmatch(r"[a-z0-9][a-z0-9.-]{0,252}", value["targetHost"]),
            "config pin inventory differs")
    return value


class SourceLoader(importlib.abc.MetaPathFinder, importlib.abc.Loader):
    """Compile only bytes captured AFTER checking the complete pinned inventory."""
    def __init__(self, root, uid, pins):
        self.root, self.uid, self.pins = root, uid, pins
        self.sources = self.capture()

    def capture(self):
        tree = {self.root: {"ops"}, self.root/"ops": {"release", "runtime"}}
        for p in SOURCE_PATHS:
            path = self.root/p
            tree.setdefault(path.parent, set()).add(path.name)
        for folder, expected in tree.items():
            directory(folder, self.uid)
            require(set(os.listdir(folder)) == expected, "source tree inventory differs")
        result = {}
        for p in SOURCE_PATHS:
            path = self.root/p
            raw = private_file(path, self.uid, 2*1024*1024)
            require(sha(raw) == self.pins[p], "reviewed source bytes differ: " + p)
            require(path.stem not in result, "ambiguous source module")
            result[path.stem] = (path, raw)
        for folder, expected in tree.items():
            require(set(os.listdir(folder)) == expected, "source inventory changed")
        return result

    def check(self):
        require(self.capture() == self.sources, "verified source changed")

    def find_spec(self, fullname, path=None, target=None):
        if fullname in self.sources:
            source = self.sources[fullname][0]
            return importlib.util.spec_from_loader(fullname, self, origin=str(source))
        return None

    def create_module(self, spec):
        return None

    def exec_module(self, module):
        path, raw = self.sources[module.__name__]
        module.__file__ = str(path)
        # Some of the original installer helpers add source paths. Restore
        # sys.path immediately; project imports resolve to captured bytes only.
        before = list(sys.path)
        try:
            exec(compile(raw, str(path), "exec"), module.__dict__)
        finally:
            sys.path[:] = before


def _budget(seconds):
    def stop(*_):
        raise LaunchRejected("session expired or interrupted; preserve receipts")
    for sig in (signal.SIGALRM, signal.SIGHUP, signal.SIGTERM, signal.SIGINT):
        signal.signal(sig, stop)
    signal.setitimer(signal.ITIMER_REAL, seconds)


def _kill_group(pid, *, include_pid=True):
    # A systemd or Docker action accepted before disconnect may still finish;
    # terminating local processes never constitutes reversal/proof of no effect.
    for sig in (signal.SIGTERM, signal.SIGKILL):
        try:
            os.killpg(pid, sig)
        except ProcessLookupError:
            pass
        if include_pid:
            try:
                os.kill(pid, sig)
            except ProcessLookupError:
                pass
        if sig == signal.SIGTERM:
            time.sleep(0.5)


def supervise_vm(call, deadline):
    """Own a VM process group; HUP/EOF/hard wall cap kill the whole local group."""
    remaining = deadline-time.monotonic()
    require(remaining > 0, "VM entry deadline exhausted before launch")
    pid = os.fork()
    if pid == 0:
        try:
            os.setsid()
            _budget(max(0.001,deadline-time.monotonic()))
            call()
        except BaseException:
            os._exit(1)
        os._exit(0)
    done = False
    try:
        poll = select.poll()
        poll.register(0, select.POLLHUP | select.POLLERR | select.POLLNVAL)
        poll.register(1, select.POLLHUP | select.POLLERR | select.POLLNVAL)
        _budget(max(0.001,deadline-time.monotonic()+2))
        while time.monotonic() < deadline:
            child, status = os.waitpid(pid, os.WNOHANG)
            if child:
                done = True
                if not (os.WIFEXITED(status) and os.WEXITSTATUS(status) == 0):
                    _kill_group(pid, include_pid=False)
                require(os.WIFEXITED(status) and os.WEXITSTATUS(status) == 0,
                        "VM session failed or outcome UNKNOWN")
                return
            require(not poll.poll(200), "SSH peer disconnected; outcome UNKNOWN")
        raise LaunchRejected("VM session hard deadline exceeded")
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        if not done:
            _kill_group(pid)
            try:
                os.waitpid(pid, 0)
            except ChildProcessError:
                pass


def main():
    require(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode,
            "use reviewed CPython with -I -S -B")
    deadline = time.monotonic()+MAX_SESSION
    _budget(MAX_SESSION)
    uid = os.geteuid()
    argv = sys.argv[1:]
    vm = sys.platform == "linux" and uid == 0 and argv == ["vm"]
    mac = sys.platform == "darwin" and uid != 0 and len(argv) == 2 and argv[0] == "mac" and argv[1] in PHASES
    require(vm or mac, "unsupported host or fixed entry action")
    if vm:
        require(sys.version_info[:2] == (3, 10), "VM interpreter not reviewed")
        for parent in (Path("/"), Path("/opt"), Path("/opt/sanq")):
            directory(parent, 0, private=False)
        root = VM_ROOT
    else:
        require(sys.version_info[:3] == (3,14,10), "Mac interpreter not reviewed")
        home = Path(pwd.getpwuid(uid).pw_dir)
        directory(home, uid, private=False)
        root = home/MAC_NAME
    directory(root, uid)
    require(Path(__file__).absolute() == root/"sanq_outer_launch.py",
            "launcher not at the fixed reviewed location")
    launch = private_file(root/"sanq_outer_launch.py", uid, 128*1024)
    cfg_raw = private_file(root/"config.json", uid, 65536)
    config = config_value(cfg_raw)
    loader = SourceLoader(root/"source", uid, config["sourceFiles"])
    require(not set(loader.sources).intersection(sys.modules), "source module preloaded")
    sys.meta_path.insert(0, loader)
    def check():
        require(private_file(root/"config.json", uid, 65536) == cfg_raw
                and private_file(root/"sanq_outer_launch.py", uid, 128*1024) == launch,
                "entry configuration/launcher changed")
        loader.check()
    def run():
        import sanq_outer_session_cli as cli
        check()
        cli.run(root, config, sha(cfg_raw), check, private_file, directory,
                vm=vm, phase=None if vm else argv[1])
        check()
    if vm:
        supervise_vm(run,deadline)
    else:
        run()


if __name__ == "__main__":
    try:
        main()
    except BaseException:
        # Don't emit unreviewed output/secret-bearing exception strings on wire.
        print("R4 ENTRY STOP; PRESERVE ORIGINALS; NO RETRY OR START; OUTCOME MAY BE UNKNOWN",
              file=sys.stderr, flush=True)
        sys.exit(1)
