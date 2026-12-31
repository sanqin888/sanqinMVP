"""R4-P4-B exact R3 tagged HTTP evidence, behind the outer adapter gate.

No entrypoint, arbitrary destinations, credentials, redirect following or
deployment authority. The future authenticated Mac transport must supply the
public exchange and the independently protected Origin leaf fingerprint.
Only bounded receipt projections/hashes are persisted, never HTTP bodies,
raw response headers or unrelated access log lines.
"""
from contextlib import ExitStack, contextmanager
import grp
import http.client
import json
import os
from pathlib import Path
import pwd
import re
import secrets
import socket
import ssl
import stat
import subprocess
import time

from sanq_outer_perimeter import Journal, canonical, digest, need, PerimeterRejected
from sanq_outer_live_identity import LivePins
from sanq_outer_nginx_drain import process_snapshot, _master

ISOLATION_HTTPS = (
    ("GET", "sanq.ca", "/health", 200),
    ("GET", "sanq.ca", "/api/v1/ready", 200),
    ("GET", "sanq.ca", "/api/v1/menu/public", 200),
    ("GET", "sanq.ca", "/", 503),
    ("GET", "sanq.ca", "/en", 503),
    ("GET", "sanq.ca", "/en/admin", 503),
    ("GET", "sanq.ca", "/en/pos", 503),
    ("GET", "sanq.ca", "/api/v1/ready?f10=readonly", 503),
    ("HEAD", "sanq.ca", "/health", 503),
    ("GET", "www.sanq.ca", "/health", 503),
    ("GET", "api.sanq.ca", "/api/v1/ready", 503),
    ("POST", "api.sanq.ca", "/api/v1/webhooks/twilio/sms/inbound", 503),
    ("POST", "api.sanq.ca", "/api/v1/webhooks/twilio/sms/status", 503),
    ("POST", "api.sanq.ca", "/api/v1/webhooks/webhooks/sendgrid-email", 503),
    ("POST", "api.sanq.ca", "/api/v1/webhooks/aws/sns", 503),
    ("POST", "api.sanq.ca", "/api/v1/integrations/ubereats/webhook", 503),
)
ISOLATION_HTTP = (("GET", "sanq.ca", "/health", 503),
                  ("GET", "www.sanq.ca", "/health", 503),
                  ("GET", "api.sanq.ca", "/api/v1/ready", 503))
BUSINESS_HTTPS = ISOLATION_HTTPS[:3]  # Never send POST or admin/POS traffic after exit.
READINESS = ((4000, "/api/v1/ready"), (4001, "/ready"), (3000, "/health"))
ACCESS = Path("/var/log/nginx/access.log")
_LOG_ROOT = Path("/")
_PROC_ROOT = Path("/proc")
MAX_NGINX_FDS = 1024
MAX_LOG = 16 * 1024 * 1024
MAX_PUBLIC = 32768
PROBE_SECONDS = 600
HEX24 = re.compile(r"[0-9a-f]{24}\Z")
HEX64 = re.compile(r"[0-9a-f]{64}\Z")
CHALLENGE_FIELDS = {"scopeSha256", "action", "grantNonce", "probeNonce", "originReceiptSha256"}


def _matrix(action):
    need(action in ("isolate", "exit"), "unknown tagged probe action")
    return (ISOLATION_HTTPS, ISOLATION_HTTP) if action == "isolate" else (BUSINESS_HTTPS, ())


def _cases(action, origin):
    https, http = _matrix(action)
    for group, tls, cases in ((("O" if origin else "P"), True, https),
                              (("H" if origin else "Q"), False, http)):
        for index, case in enumerate(cases, 1):
            yield group, index, tls, case


def _tag(nonce, group, index):
    need(type(nonce) is str and HEX24.fullmatch(nonce), "invalid probe nonce")
    return "SanQ-R4-" + nonce + "-" + group + "-" + str(index)


def _challenge(value):
    need(type(value) is dict and set(value) == CHALLENGE_FIELDS
         and value["action"] in ("isolate", "exit"), "invalid Mac public challenge")
    for key in ("scopeSha256", "originReceiptSha256"):
        need(type(value[key]) is str and HEX64.fullmatch(value[key]), "invalid challenge digest")
    for key in ("grantNonce", "probeNonce"):
        need(type(value[key]) is str and HEX24.fullmatch(value[key]), "invalid challenge nonce")


def _origin_status(case, tls, tag, certificate_sha256):
    need((tls and case in ISOLATION_HTTPS) or
         (not tls and case in ISOLATION_HTTP), "unreviewed Origin request")
    need(type(certificate_sha256) is str and HEX64.fullmatch(certificate_sha256),
         "missing independently protected Origin leaf fingerprint")
    method, host, path, _ = case
    sock = socket.create_connection(("127.0.0.1", 443 if tls else 80), timeout=15)
    try:
        if tls:
            ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
            # Private Cloudflare Origin CA: authenticate the exact protected
            # DER leaf before any HTTP request, not an arbitrary public CA.
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
            sock = ctx.wrap_socket(sock, server_hostname=host)
            need(digest(sock.getpeercert(binary_form=True)) == certificate_sha256,
                 "Origin TLS leaf differs; no HTTP sent")
        headers = [method + " " + path + " HTTP/1.1", "Host: " + host,
                   "User-Agent: " + tag, "Cache-Control: no-cache", "Connection: close"]
        if method == "POST":
            headers.append("Content-Length: 0")
        sock.sendall(("\r\n".join(headers) + "\r\n\r\n").encode("ascii"))
        response = http.client.HTTPResponse(sock, method=method)
        try:
            response.begin()
            return response.status
        finally:
            response.close()
    finally:
        sock.close()


def _readiness():
    rows = {}
    for port, path in READINESS:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=15)
        try:
            conn.request("GET", path, headers={"Connection": "close"})
            response = conn.getresponse()
            try:
                need(response.status == 200, "protected backend readiness differs")
                rows[str(port)] = response.status
            finally:
                response.close()
        finally:
            conn.close()
    return rows


def _public_response(raw, case, tls, tag):
    need(type(raw) is bytes and 0 < len(raw) <= 65536, "invalid public headers")
    text = raw.decode("iso-8859-1").replace("\r", "")
    end = re.search(r"\nSANQ_STATUS=([0-9]{3})\n\Z", text)
    need(end is not None, "missing public HTTP status")
    status = int(end.group(1))
    blocks = [s for s in text[:end.start()].split("\n\n") if s.startswith("HTTP/")]
    need(bool(blocks), "missing public HTTP response")
    lines = blocks[-1].splitlines()
    match = re.fullmatch(r"HTTP/[0-9.]+ ([0-9]{3})(?: .*|)", lines[0])
    need(match is not None and int(match.group(1)) == status, "public header/status mismatch")
    selected = {}
    for line in lines[1:]:
        if ":" not in line:
            need(not line.strip(), "ambiguous public response header")
            continue
        key, value = line.split(":", 1)
        key = key.lower()
        if key in ("cf-cache-status", "age", "location"):
            need(key not in selected, "duplicate public response header")
            selected[key] = value.strip()
    cache = selected.get("cf-cache-status", "").upper()
    age = selected.get("age", "0")
    need(age.isascii() and age.isdecimal() and len(age) <= 20, "invalid public Age")
    hit = cache in {"HIT", "STALE", "UPDATING", "REVALIDATED"} or int(age) > 0
    method, host, path, _ = case
    return {"tag": tag, "method": method, "host": host, "path": path,
            "status": status, "tlsVerified": tls, "cacheHit": hit,
            "location": "" if tls or status == 503 else selected.get("location", "")}


def _public_case(case, tls, tag):
    need((tls and case in ISOLATION_HTTPS) or
         (not tls and case in ISOLATION_HTTP), "unreviewed public request")
    method, host, path, _ = case
    scheme = "https" if tls else "http"
    argv = ["/usr/bin/curl", "--disable", "--silent", "--show-error", "--noproxy", "*",
            "--proto", "=" + scheme, "--connect-timeout", "10", "--max-time", "25",
            "--http1.1", "--path-as-is", "--user-agent", tag,
            "--header", "Cache-Control: no-cache", "--dump-header", "-", "--output", "/dev/null",
            "--write-out", "\nSANQ_STATUS=%{http_code}\n"]
    if method == "HEAD":
        argv += ["--head"]
    elif method == "POST":
        argv += ["--request", "POST", "--data", ""]
    else:
        argv += ["--request", method]
    argv += [scheme + "://" + host + path]
    result = subprocess.run(argv, cwd="/", env={"PATH": "/usr/bin:/bin", "LC_ALL": "C"},
                            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, timeout=30, check=False)
    need(result.returncode == 0 and len(result.stderr) <= 65536, "public curl failed")
    return _public_response(result.stdout, case, tls, tag)


def _validate_public_row(row, case, tls, tag):
    method, host, path, expected = case
    need(type(row) is dict and set(row) ==
         {"tag", "method", "host", "path", "status", "tlsVerified", "cacheHit", "location"}
         and (row["tag"], row["method"], row["host"], row["path"]) == (tag, method, host, path)
         and type(row["status"]) is int and row["tlsVerified"] is tls
         and row["cacheHit"] is False and type(row["location"]) is str,
         "public case identity, TLS or cache differs")
    if row["status"] == expected:
        need(row["location"] == "", "unexpected public redirect")
        return (method, path, expected)
    need(not tls and row["status"] in (301, 302, 307, 308)
         and row["location"] == "https://" + host + path,
         "public HTTP matrix differs")
    return None  # Edge-only HTTPS upgrade does not prove origin reachability.


def collect_public(challenge, guard):
    """Mac candidate collector; guard/transport authentication belongs to P4-C.

    The caller must not call this with unauthenticated or expired challenges.
    Never exposed as a CLI. All destinations, methods and statuses are fixed.
    """
    _challenge(challenge)
    rows = []
    deadline = time.monotonic() + PROBE_SECONDS
    for group, index, tls, case in _cases(challenge["action"], False):
        guard()
        need(time.monotonic() < deadline, "public probe deadline exceeded")
        tag = _tag(challenge["probeNonce"], group, index)
        row = _public_case(case, tls, tag)
        _validate_public_row(row, case, tls, tag)
        rows.append(row)
    guard()
    need(time.monotonic() < deadline, "public probe deadline exceeded")
    return canonical({"challenge": challenge, "rows": rows})


def validate_public(raw, challenge):
    _challenge(challenge)
    need(type(raw) is bytes and 0 < len(raw) <= MAX_PUBLIC, "invalid Mac receipt size")
    try:
        value = json.loads(raw)
    except (ValueError, UnicodeError) as exc:
        raise PerimeterRejected("invalid Mac public receipt") from exc
    need(type(value) is dict and set(value) == {"challenge", "rows"}
         and canonical(value) == raw and value["challenge"] == challenge
         and type(value["rows"]) is list, "public receipt challenge differs")
    cases = list(_cases(challenge["action"], False))
    need(len(value["rows"]) == len(cases), "public matrix incomplete")
    expected = {}
    redirects = 0
    for row, (group, index, tls, case) in zip(value["rows"], cases):
        tag = _tag(challenge["probeNonce"], group, index)
        hit = _validate_public_row(row, case, tls, tag)
        if hit is None:
            redirects += 1
        else:
            expected[tag] = hit
    return expected, redirects


def _metadata(st):
    # No size/mtime in the identity: unrelated traffic may append to the log.
    return [st.st_dev, st.st_ino, st.st_uid, st.st_gid, st.st_mode]


def _parent_policy(path, st):
    mode = stat.S_IMODE(st.st_mode)
    need(stat.S_ISDIR(st.st_mode) and st.st_uid == 0,
         "untrusted Nginx log parent")
    if not mode & 0o022:
        return
    # The one reviewed Ubuntu/Jammy exception. Never accept another writable
    # ancestor, world-write, alternate mode or an arbitrary numeric GID.
    need(path == "/var/log" and mode == 0o775 and st.st_gid > 0,
         "untrusted Nginx log parent")
    try:
        group = grp.getgrnam("syslog")
        account = pwd.getpwnam("syslog")
        reverse = grp.getgrgid(st.st_gid)
        primary = {(user.pw_name, user.pw_uid) for user in pwd.getpwall()
                   if user.pw_gid == st.st_gid}
    except KeyError as exc:
        raise PerimeterRejected("untrusted Nginx log syslog identity") from exc
    need(group.gr_gid == st.st_gid and reverse.gr_name == "syslog"
         and account.pw_uid > 0 and account.pw_gid == st.st_gid
         and primary == {("syslog", account.pw_uid)}
         and set(group.gr_mem) <= {"syslog"} and set(reverse.gr_mem) <= {"syslog"},
         "untrusted Nginx log syslog identity")


def _directories(chain):
    identities = []
    for index, (path, name, fd) in enumerate(chain):
        st = os.fstat(fd)
        linked = (os.stat(_LOG_ROOT, follow_symlinks=False) if index == 0 else
                  os.stat(name, dir_fd=chain[index - 1][2], follow_symlinks=False))
        _parent_policy(path, st)
        need(_metadata(st) == _metadata(linked), "Nginx log parent identity changed")
        identities.append(_metadata(st))
    return identities


@contextmanager
def _log_fd():
    # Keep the entire no-follow directory chain alive until the observation
    # completes; never reopen the final file through an absolute pathname.
    directory_flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
    try:
        with ExitStack() as stack:
            root = os.open(_LOG_ROOT, directory_flags)
            stack.callback(os.close, root)
            chain = [("/", "", root)]
            _parent_policy("/", os.fstat(root))
            for name in ACCESS.parts[1:-1]:
                fd = os.open(name, directory_flags, dir_fd=chain[-1][2])
                stack.callback(os.close, fd)
                path = chain[-1][0].rstrip("/") + "/" + name
                _parent_policy(path, os.fstat(fd))
                chain.append((path, name, fd))
            directories = _directories(chain)
            fd = os.open(ACCESS.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK |
                         os.O_CLOEXEC, dir_fd=chain[-1][2])
            stack.callback(os.close, fd)
            yield fd, chain, directories
    except OSError as exc:
        raise PerimeterRejected("Nginx log path or writer unavailable") from exc


def _file_policy(st):
    need(stat.S_ISREG(st.st_mode) and st.st_nlink == 1 and st.st_uid in (0, 33)
         and not stat.S_IMODE(st.st_mode) & 0o022, "untrusted Nginx access log")


def _log_stat(fd, chain, directories):
    st = os.fstat(fd)
    linked = os.stat(ACCESS.name, dir_fd=chain[-1][2], follow_symlinks=False)
    _file_policy(st)
    need(_metadata(st) == _metadata(linked) and linked.st_nlink == 1,
         "Nginx access log identity changed")
    need(_directories(chain) == directories, "Nginx log parent identity changed")
    return st


def _append_fd(pid, st):
    """Kernel inode association, not a pathname/readlink or process-name claim."""
    proc = _PROC_ROOT / str(pid)
    identity = (st.st_dev, st.st_ino)
    with os.scandir(proc / "fd") as entries:
        count = 0
        for entry in entries:
            count += 1
            need(count <= MAX_NGINX_FDS and entry.name.isascii() and entry.name.isdecimal(),
                 "Nginx master fd inventory outside bound")
            try:
                target = os.stat(entry.path)
            except FileNotFoundError:
                continue
            if not stat.S_ISREG(target.st_mode) or (target.st_dev, target.st_ino) != identity:
                continue
            with (proc / "fdinfo" / entry.name).open("rb") as info:
                raw = info.read(4097)
            flags = re.findall(rb"^flags:\s*([0-7]+)$", raw, re.MULTILINE)
            need(len(raw) <= 4096 and len(flags) == 1, "invalid Nginx master fd flags")
            mode = int(flags[0], 8)
            if ((mode & os.O_ACCMODE) not in (os.O_WRONLY, os.O_RDWR)
                    or not mode & os.O_APPEND):
                continue
            again = os.stat(entry.path)
            if stat.S_ISREG(again.st_mode) and (again.st_dev, again.st_ino) == identity:
                return True
    raise PerimeterRejected("protected Nginx master does not append to access log")


def _writer_identity(runner, pins, st):
    need(type(pins) is LivePins and callable(runner), "missing protected Nginx generation")
    before = process_snapshot(runner, pins)
    master = _master(before)
    _append_fd(master["pid"], st)
    after = process_snapshot(runner, pins)
    need(before["bootId"] == after["bootId"] and before["manager"] == after["manager"]
         and master == _master(after), "Nginx log writer generation changed")
    return {"bootId": before["bootId"], "invocationId": pins.nginx_invocation_id,
            "pid": master["pid"], "ticks": master["ticks"]}


def _log_observation(fd, chain, directories, runner, pins):
    st = _log_stat(fd, chain, directories)
    writer = _writer_identity(runner, pins, st)
    after = _log_stat(fd, chain, directories)
    need(_metadata(st) == _metadata(after) and after.st_size >= st.st_size,
         "Nginx access log identity changed during writer observation")
    return st, writer


def _tail(fd, offset):
    size = min(offset, 128)
    raw = os.pread(fd, size, offset - size)
    need(len(raw) == size and (not raw or raw.endswith(b"\n")),
         "Nginx log anchor not at complete line")
    return digest(raw)


def log_anchor(runner, pins):
    with _log_fd() as (fd, chain, directories):
        st, writer = _log_observation(fd, chain, directories, runner, pins)
        tail = _tail(fd, st.st_size)
        after, after_writer = _log_observation(fd, chain, directories, runner, pins)
        need(_metadata(st) == _metadata(after) and after.st_size >= st.st_size
             and writer == after_writer and _tail(fd, st.st_size) == tail,
             "Nginx log changed during anchor")
        final = _log_stat(fd, chain, directories)
        need(_metadata(final) == _metadata(st) and final.st_size >= after.st_size,
             "Nginx log changed during anchor")
        return {"device": st.st_dev, "inode": st.st_ino, "offset": st.st_size,
                "tailSha256": tail, "directories": directories,
                "fileIdentity": _metadata(st), "writer": writer}


def log_matches(raw, nonce, expected):
    need(type(raw) is bytes and len(raw) <= MAX_LOG, "Nginx log exceeds bound")
    prefix = ("SanQ-R4-" + nonce + "-").encode("ascii")
    hits = {}
    for line in raw.splitlines():
        if prefix not in line:
            continue
        m = re.search(rb'"([A-Z]+) ([^" ]+) HTTP/[0-9.]+" ([0-9]{3}) [^"]*"[^"]*" "([^"]*)"(?:\s|$)', line)
        need(m is not None, "tagged access log format differs")
        method, path, status, agent = m.groups()
        try:
            tag = agent.decode("ascii")
            actual = (method.decode("ascii"), path.decode("ascii"), int(status))
        except (UnicodeError, ValueError) as exc:
            raise PerimeterRejected("malformed tagged access log") from exc
        need(tag in expected and tag not in hits and actual == expected[tag],
             "unexpected, duplicate or mismatching tagged log")
        hits[tag] = digest(line)
    need(set(hits) == set(expected), "tagged access log proof incomplete")
    return hits


def read_log_proof(anchor, nonce, expected, runner, pins):
    need(type(anchor) is dict and set(anchor) == {"device", "inode", "offset",
         "tailSha256", "directories", "fileIdentity", "writer"},
         "missing protected Nginx log anchor")
    with _log_fd() as (fd, chain, directories):
        st, writer = _log_observation(fd, chain, directories, runner, pins)
        need(directories == anchor["directories"] and _metadata(st) == anchor["fileIdentity"]
             and writer == anchor["writer"], "Nginx log directory, file or writer changed")
        size = st.st_size - anchor["offset"]
        need((st.st_dev, st.st_ino) == (anchor["device"], anchor["inode"])
             and 0 <= size <= MAX_LOG and _tail(fd, anchor["offset"]) == anchor["tailSha256"],
             "Nginx log rotated, truncated or exceeds read bound")
        raw = bytearray()
        while len(raw) < size:
            part = os.pread(fd, min(65536, size - len(raw)), anchor["offset"] + len(raw))
            need(bool(part), "incomplete Nginx log read")
            raw.extend(part)
        need(not raw or raw.endswith(b"\n"), "incomplete Nginx log line")
        after, after_writer = _log_observation(fd, chain, directories, runner, pins)
        need(_metadata(st) == _metadata(after) and after_writer == writer
             and after.st_size >= st.st_size and _tail(fd, anchor["offset"]) == anchor["tailSha256"],
             "Nginx log changed during proof")
        hits = log_matches(bytes(raw), nonce, expected)
        final = _log_stat(fd, chain, directories)
        need(_metadata(final) == _metadata(st) and final.st_size >= after.st_size,
             "Nginx log changed during proof")
        return hits


class TaggedProbes:
    """Same-process Origin/Public proof. No authenticated transport supplied here."""

    def __init__(self, scope, grant, journal_root, certificate_sha256, exchange, guard, stage,
                 *, runner, pins):
        need(type(certificate_sha256) is str and HEX64.fullmatch(certificate_sha256)
             and callable(exchange), "missing protected Origin pin or Mac exchange")
        need(type(pins) is LivePins and pins.scope_sha256 == scope.sha256 and callable(runner),
             "missing protected log writer context")
        self.runner, self.pins = runner, pins
        action_root = Path(journal_root)
        round_root = action_root if grant.action == "isolate" else action_root.parent
        self.root = round_root.parent / ("tagged-http-" + scope.round_id + "-" + grant.nonce)
        self.binding = {"scopeSha256": scope.sha256, "protectionSha256": scope.protection_sha256,
                        "approvalSha256": grant.approval_sha256, "nonce": grant.nonce,
                        "action": grant.action, "canExecute": False, "restoreProven": False}
        self.scope, self.grant = scope, grant
        self.certificate_sha256, self.exchange = certificate_sha256, exchange
        self.guard, self.stage = guard, stage
        self.nonce = secrets.token_hex(12)
        self.deadline = None
        self.prepared = self.origin = self.public = None
        self.origin_expected = self.public_expected = None

    def _check(self):
        self.guard()
        need(self.deadline is not None and time.monotonic() < self.deadline,
             "tagged HTTP evidence expired")

    def _stage(self):
        observed = self.stage()
        need(type(observed) is str and HEX64.fullmatch(observed),
             "missing live probe stage identity")
        if self.prepared is not None:
            need(observed == self.prepared["stageSha256"],
                 "live probe stage changed")
        return observed

    def verify_origin(self):
        need(self.deadline is None, "Origin matrix already consumed")
        self.deadline = time.monotonic() + PROBE_SECONDS
        self._check()
        stage_sha = self._stage()
        anchor = log_anchor(self.runner, self.pins)
        self.prepared = dict(self.binding, probeNonce=self.nonce, anchor=anchor,
                             stageSha256=stage_sha,
                             originCertificateSha256=self.certificate_sha256)
        with Journal(self.root, create=True) as journal:
            journal.append("prepared.json", self.prepared)
        ready = _readiness()
        expected = {}
        for group, index, tls, case in _cases(self.grant.action, True):
            self._check()
            tag = _tag(self.nonce, group, index)
            # The only POST cases are the R3 isolation matrix; recheck
            # maintenance state before every such request.
            if case[0] == "POST":
                self._stage()
            status = _origin_status(case, tls, tag, self.certificate_sha256)
            need(status == case[3], "Origin matrix status differs")
            expected[tag] = (case[0], case[2], status)
        self._check()
        self._stage()
        hits = read_log_proof(anchor, self.nonce, expected, self.runner, self.pins)
        self.origin = dict(self.binding, probeNonce=self.nonce, readiness=ready,
                           preparedSha256=digest(canonical(self.prepared)),
                           matches=hits, matrixCount=len(hits))
        with Journal(self.root) as journal:
            need(journal.names() == {"prepared.json"} and
                 journal.read("prepared.json") == self.prepared, "Origin preparation changed")
            journal.append("origin.json", self.origin)
        self.origin_expected = expected
        return self.current(public=False)

    def verify_public(self):
        need(self.origin is not None and self.public is None, "missing or consumed Origin evidence")
        self.current(public=False)
        self._stage()
        challenge = {"scopeSha256": self.scope.sha256, "action": self.grant.action,
                     "grantNonce": self.grant.nonce, "probeNonce": self.nonce,
                     "originReceiptSha256": digest(canonical(self.origin))}
        # Consumed before exchange, even if the Mac channel/response is lost.
        with Journal(self.root) as journal:
            need(journal.names() == {"prepared.json", "origin.json"}, "public exchange already consumed")
            journal.append("public-intent.json", dict(self.binding, challenge=challenge))
        raw = self.exchange(challenge, timeout=max(1, int(self.deadline - time.monotonic())))
        self._check()
        public_expected, redirects = validate_public(raw, challenge)
        expected = dict(self.origin_expected, **public_expected)
        hits = read_log_proof(self.prepared["anchor"], self.nonce, expected, self.runner, self.pins)
        need(all(hits[k] == v for k, v in self.origin["matches"].items()),
             "Origin log evidence changed during public exchange")
        self._stage()
        self.public = dict(self.binding, challenge=challenge, publicReceiptSha256=digest(raw),
                           matches=hits, edgeRedirectCount=redirects)
        with Journal(self.root) as journal:
            need(journal.names() == {"prepared.json", "origin.json", "public-intent.json"}
                 and journal.read("public-intent.json") == dict(self.binding, challenge=challenge),
                 "public intent changed")
            journal.append("public.json", self.public)
        self.public_expected = expected
        return self.current(public=True)

    def current(self, *, public):
        self._check()
        need(self.origin is not None and (not public or self.public is not None),
             "missing tagged HTTP proof")
        self._stage()
        with Journal(self.root) as journal:
            wanted = {"prepared.json", "origin.json"}
            need(journal.read("prepared.json") == self.prepared and
                 journal.read("origin.json") == self.origin, "Origin evidence changed")
            if public:
                wanted |= {"public-intent.json", "public.json"}
                need(journal.read("public-intent.json") == dict(self.binding, challenge=self.public["challenge"])
                     and journal.read("public.json") == self.public, "public evidence changed")
            need(journal.names() == wanted, "tagged HTTP evidence incomplete or unknown")
        expected = self.public_expected if public else self.origin_expected
        observed = read_log_proof(self.prepared["anchor"], self.nonce, expected, self.runner, self.pins)
        need(observed == (self.public if public else self.origin)["matches"],
             "tagged HTTP log evidence changed")
        self._stage()
        self._check()
        return True
