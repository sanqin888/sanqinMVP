"""R4-P4-B regressions. No real process, HTTP, Docker, SSH or Nginx operations."""
import os
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_outer_perimeter as outer
import sanq_outer_live_probe as live
import sanq_outer_live_mutations as writer
import sanq_outer_nginx_drain as drain
import sanq_outer_tagged_http as http


def scope():
    return outer.Scope("a"*40, "b"*64, "c"*24, "d"*64, "e"*64, "f"*64,
                       "5"*64, "2026-12-27T01:00:00Z", "2026-12-27T07:00:00Z")


def grant(action="isolate"):
    return SimpleNamespace(action=action, approval_sha256="a"*64, nonce="b"*24)


def stat_row(pid, parent, ticks):
    return (str(pid) + " (nginx) S " + str(parent) + " " +
            " ".join(["0"]*17) + " " + str(ticks) + "\n").encode()


def snapshot(worker=20, ticks=101, master_ticks=90):
    return {"bootId": "a"*36, "manager": {"MainPID": "10"},
            "processes": [{"pid": 10, "parent": 1, "uid": 0, "ticks": master_ticks},
                          {"pid": worker, "parent": 10, "uid": 33, "ticks": ticks}]}


class WorkerDrainTests(unittest.TestCase):
    def test_fixed_ps_read_allowlist(self):
        self.assertTrue(live._allowed_argv(live.NGINX_PS))
        self.assertFalse(live._allowed_argv(("/usr/bin/ps", "-ef")))
        self.assertFalse(live._allowed_argv(("/usr/bin/kill", "20")))

    def test_proc_start_tick_not_pid_alone(self):
        self.assertEqual(drain._proc_stat(stat_row(20, 10, 101), 20), (10, 101))
        old, new = snapshot(), snapshot(20, 201)
        with patch.object(drain, "_read_proc", return_value=stat_row(20, 10, 201)):
            self.assertTrue(drain.drained(old, new))
        with patch.object(drain, "_read_proc", return_value=stat_row(20, 10, 101)):
            self.assertFalse(drain.drained(old, snapshot(21, 201)))
        self.assertFalse(drain.drained(old, old))

    def test_manager_or_boot_drift_rejected(self):
        for after in (snapshot(21, 201, master_ticks=91),
                      dict(snapshot(21, 201), bootId="b"*36)):
            with self.subTest(after=after), self.assertRaisesRegex(
                    outer.PerimeterRejected, "master generation"):
                drain.drained(snapshot(), after)

    def test_snapshot_reads_exact_manager_and_proc_metadata(self):
        pins = SimpleNamespace(nginx_main_pid=10, nginx_invocation_id="a"*32)
        props = {"Id": "nginx.service", "LoadState": "loaded", "ActiveState": "active",
                 "SubState": "running", "MainPID": "10", "ControlPID": "0",
                 "NeedDaemonReload": "no", "InvocationID": "a"*32}
        manager = ("\n".join(k+"="+props[k] for k in live.NGINX_PROPERTIES)+"\n").encode()
        def runner(argv, **kwargs):
            if argv == drain.MANAGER:
                return manager
            self.assertEqual(argv, live.NGINX_PS)
            return b" 10 1 0 nginx\n 20 10 33 nginx\n"
        with patch.object(drain, "_boot_id", return_value="a"*36), patch.object(
                drain, "_read_proc", side_effect=lambda p: stat_row(p, 1 if p==10 else 10, p+90)):
            observed = drain.process_snapshot(runner, pins)
        self.assertEqual(observed["processes"][1]["ticks"], 110)
        with patch.object(drain, "_boot_id", return_value="a"*36), patch.object(
                drain, "_read_proc", return_value=stat_row(20, 11, 110)):
            with self.assertRaises(outer.PerimeterRejected):
                drain.process_snapshot(runner, pins)

    def make(self, root):
        s = scope()
        return drain.WorkerDrain(s, grant(), object(), object(), root/"round",
                                 lambda: None, lambda: s.maintenance_effective_sha256)

    def test_durable_reload_and_drain_rechecks_live_generation(self):
        with tempfile.TemporaryDirectory() as temp:
            w = self.make(Path(temp))
            with patch.object(w, "_snapshot", return_value=snapshot()):
                w.prepare()
            with self.assertRaises(outer.PerimeterRejected):
                w.wait()
            w.reload_returned()
            with patch.object(w, "_snapshot", return_value=snapshot(21, 201)), patch.object(
                    drain, "_read_proc", side_effect=FileNotFoundError):
                self.assertTrue(w.wait())
                self.assertTrue(w.current())
            with outer.Journal(w.root) as journal:
                self.assertEqual(journal.names(),
                                 {"before.json", "reload-returned.json", "drained.json"})
            with patch.object(w, "_snapshot", return_value=snapshot(22, 202)):
                with self.assertRaisesRegex(outer.PerimeterRejected, "no longer current"):
                    w.current()

    def test_unknown_reload_cannot_be_prepared_or_replayed(self):
        with tempfile.TemporaryDirectory() as temp:
            w = self.make(Path(temp))
            with patch.object(w, "_snapshot", return_value=snapshot()):
                w.prepare()
                reopened = self.make(Path(temp))
                with patch.object(reopened, "_snapshot", return_value=snapshot()):
                    with self.assertRaises(FileExistsError):
                        reopened.prepare()
                with self.assertRaises(outer.PerimeterRejected):
                    reopened.reload_returned()
            with self.assertRaises(outer.PerimeterRejected):
                w.wait()

    def test_adapter_calls_worker_evidence_around_fixed_reload(self):
        with tempfile.TemporaryDirectory() as temp:
            w = self.make(Path(temp))
            ops = object.__new__(writer.BoundedLinuxMutations)
            ops._worker_drain = w
            steps = []
            with patch.object(ops, "_gate"), patch.object(ops, "_intent",
                    side_effect=lambda step: steps.append(("intent", step))), patch.object(
                    ops, "_ack", side_effect=lambda step: steps.append(("ack", step))), patch.object(
                    ops, "_run", side_effect=lambda argv, timeout: steps.append(("run", argv, timeout))), patch.object(
                    w, "prepare", side_effect=lambda: steps.append("prepare")), patch.object(
                    w, "reload_returned", side_effect=lambda: steps.append("returned")), patch.object(
                    w, "wait", side_effect=lambda: steps.append("drain") or True):
                ops.nginx_reload()
                self.assertTrue(ops.verify_worker_drain())
            self.assertEqual(steps, [("intent","nginx-reload"), "prepare",
                 ("run", ("/usr/bin/systemctl","reload","nginx.service"), 30),
                 "returned", ("intent","worker-drain"), ("ack","nginx-reload"), "drain"])
            self.assertFalse(writer.LIVE_MUTATION_ENABLED)

    def test_drain_deadline_never_writes_pass(self):
        with tempfile.TemporaryDirectory() as temp:
            w = self.make(Path(temp))
            with patch.object(w, "_snapshot", return_value=snapshot()):
                w.prepare()
            w.reload_returned()
            with patch.object(drain, "DRAIN_SECONDS", 0):
                with self.assertRaisesRegex(outer.PerimeterRejected, "did not drain"):
                    w.wait()
            self.assertFalse((w.root/"drained.json").exists())


def challenge(action="isolate"):
    return {"scopeSha256": "a"*64, "action": action, "grantNonce": "b"*24,
            "probeNonce": "c"*24, "originReceiptSha256": "d"*64}


def public_rows(ch):
    rows = []
    for group, i, tls, (method, host, path, status) in http._cases(ch["action"], False):
        rows.append({"tag": http._tag(ch["probeNonce"], group, i), "method": method,
                     "host": host, "path": path, "status": status,
                     "tlsVerified": tls, "cacheHit": False, "location": ""})
    return rows


def public_raw(ch, rows=None):
    return outer.canonical({"challenge": ch, "rows": public_rows(ch) if rows is None else rows})


def log_lines(expected):
    return b"".join(('127.0.0.1 - - [27/Dec/2026:01:00:00 +0000] "' +
        method + " " + path + ' HTTP/1.1" ' + str(status) + ' 0 "-" "' +
        tag + '"\n').encode() for tag, (method, path, status) in expected.items())


class TaggedEvidenceTests(unittest.TestCase):
    def test_fixed_matrix_preserves_r3_counts_and_exit_is_read_only(self):
        self.assertEqual(len(http.ISOLATION_HTTPS), 16)
        self.assertEqual(len(http.ISOLATION_HTTP), 3)
        self.assertEqual(sum(case[3] == 200 for case in http.ISOLATION_HTTPS), 3)
        self.assertEqual(len(http.BUSINESS_HTTPS), 3)
        self.assertTrue(all(c[0] == "GET" and c[3] == 200 for c in http.BUSINESS_HTTPS))
        self.assertEqual(len(list(http._cases("exit", False))), 3)

    def test_public_receipt_rejects_cache_tls_wrong_path_nonce_or_missing_rows(self):
        ch = challenge()
        for field, value in (("cacheHit", True), ("tlsVerified", False), ("path", "/other"),
                             ("status", 200), ("tag", "wrong")):
            rows = public_rows(ch)
            rows[3][field] = value
            with self.subTest(field=field), self.assertRaises(outer.PerimeterRejected):
                http.validate_public(public_raw(ch, rows), ch)
        with self.assertRaises(outer.PerimeterRejected):
            http.validate_public(public_raw(ch, public_rows(ch)[:-1]), ch)
        with self.assertRaises(outer.PerimeterRejected):
            http.validate_public(public_raw(ch), dict(ch, probeNonce="e"*24))
        expected, redirects = http.validate_public(public_raw(ch), ch)
        self.assertEqual((len(expected), redirects), (19, 0))

    def test_public_http_redirect_only_exact_upgrade_not_origin_proof(self):
        ch = challenge()
        rows = public_rows(ch)
        row = rows[-1]
        row.update(status=308, location="https://"+row["host"]+row["path"])
        expected, redirects = http.validate_public(public_raw(ch, rows), ch)
        self.assertEqual((len(expected), redirects), (18, 1))
        self.assertNotIn(row["tag"], expected)
        row["location"] = "https://example.com/"
        with self.assertRaises(outer.PerimeterRejected):
            http.validate_public(public_raw(ch, rows), ch)

    def test_public_header_parser_rejects_ambiguous_status_and_cache(self):
        case = http.ISOLATION_HTTPS[0]
        tag = "test"
        raw = b"HTTP/1.1 200 OK\r\nCF-Cache-Status: HIT\r\nAge: 1\r\n\r\n\nSANQ_STATUS=200\n"
        self.assertTrue(http._public_response(raw, case, True, tag)["cacheHit"])
        with self.assertRaises(outer.PerimeterRejected):
            http._public_response(raw.replace(b"SANQ_STATUS=200", b"SANQ_STATUS=503"),
                                  case, True, tag)
        with self.assertRaises(outer.PerimeterRejected):
            http._public_response(raw.replace(b"Age: 1", b"Age: 1\r\nAge: 0"),
                                  case, True, tag)

    def test_public_collector_uses_only_fixed_cases(self):
        ch = challenge("exit")
        rows = public_rows(ch)
        with patch.object(http, "_public_case", side_effect=rows) as call:
            raw = http.collect_public(ch, lambda: None)
        self.assertEqual(call.call_count, 3)
        for actual, (_, i, tls, case) in zip(call.call_args_list, http._cases("exit", False)):
            self.assertEqual(actual.args, (case, tls, http._tag(ch["probeNonce"], "P", i)))
        self.assertEqual(len(http.validate_public(raw, ch)[0]), 3)

    def test_origin_leaf_mismatch_prevents_any_http_bytes(self):
        sock, wrapped, ctx = Mock(), Mock(), Mock()
        ctx.wrap_socket.return_value = wrapped
        wrapped.getpeercert.return_value = b"untrusted"
        with patch.object(http.socket, "create_connection", return_value=sock), patch.object(
                http.ssl, "SSLContext", return_value=ctx):
            with self.assertRaisesRegex(outer.PerimeterRejected, "no HTTP sent"):
                http._origin_status(http.ISOLATION_HTTPS[0], True, "test", "a"*64)
        wrapped.sendall.assert_not_called()
        wrapped.close.assert_called_once()

    def test_log_matching_rejects_missing_duplicate_wrong_status_and_extra_tag(self):
        ch = challenge()
        expected, _ = http.validate_public(public_raw(ch), ch)
        raw = log_lines(expected)
        self.assertEqual(set(http.log_matches(raw, ch["probeNonce"], expected)), set(expected))
        for bad in (raw + raw, b"", raw.replace(b' 200 0 ', b' 201 0 ', 1),
                    raw + log_lines({http._tag(ch["probeNonce"], "P", 99): ("GET", "/", 200)})):
            with self.subTest(bad=outer.digest(bad)), self.assertRaises(outer.PerimeterRejected):
                http.log_matches(bad, ch["probeNonce"], expected)

    def test_log_anchor_rejects_rotation_and_tail_change(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)/"access.log"
            path.write_bytes(b"old complete line\n")
            ch = challenge("exit")
            expected, _ = http.validate_public(public_raw(ch), ch)
            with patch.object(http, "_log_fd", side_effect=lambda: os.open(path, os.O_RDONLY)), patch.object(
                    http, "_log_stat", side_effect=os.fstat):
                anchor = http.log_anchor()
                with path.open("ab") as f:
                    f.write(log_lines(expected))
                self.assertEqual(set(http.read_log_proof(anchor, ch["probeNonce"], expected)), set(expected))
                with path.open("r+b") as f:
                    f.write(b"bad")
                with self.assertRaises(outer.PerimeterRejected):
                    http.read_log_proof(anchor, ch["probeNonce"], expected)
                path.rename(path.with_suffix(".old"))
                path.write_bytes(b"old complete line\n" + log_lines(expected))
                with self.assertRaises(outer.PerimeterRejected):
                    http.read_log_proof(anchor, ch["probeNonce"], expected)

    def session(self, root, action="isolate", exchange=None, stage=None):
        s = scope()
        g = grant(action)
        round_root = root / "round"
        action_root = (round_root if action == "isolate" else
                       round_root / ("exit-" + g.nonce))
        # Match safe_exit's actual nesting; the companion journal belongs
        # under the private temporary root, not its shared parent.
        return http.TaggedProbes(s, g, action_root, "a"*64,
                   exchange or (lambda ch, **kwargs: public_raw(ch)),
                   lambda: None, stage or (lambda: "b"*64))

    def mocked_logs(self, anchor, nonce, expected):
        return http.log_matches(log_lines(expected), nonce, expected)

    def test_session_persists_and_rechecks_complete_origin_public_evidence(self):
        with tempfile.TemporaryDirectory() as temp:
            session = self.session(Path(temp))
            with patch.object(http, "log_anchor", return_value={"offset":0}), patch.object(
                    http, "_readiness", return_value={"4000":200,"4001":200,"3000":200}), patch.object(
                    http, "_origin_status", side_effect=lambda case,*args: case[3]), patch.object(
                    http, "read_log_proof", side_effect=self.mocked_logs):
                self.assertTrue(session.verify_origin())
                self.assertTrue(session.verify_public())
                self.assertTrue(session.current(public=True))
                self.assertEqual(len(session.public["matches"]), 38)
                with outer.Journal(session.root) as journal:
                    self.assertEqual(journal.names(), {"prepared.json", "origin.json",
                                     "public-intent.json", "public.json"})
                session.stage = lambda: "c"*64
                with self.assertRaisesRegex(outer.PerimeterRejected, "stage changed"):
                    session.current(public=True)

    def test_lost_mac_response_consumes_public_attempt(self):
        with tempfile.TemporaryDirectory() as temp:
            exchange = Mock(side_effect=RuntimeError("lost exchange"))
            session = self.session(Path(temp), action="exit", exchange=exchange)
            self.assertEqual(session.root.parent, Path(temp))
            with patch.object(http, "log_anchor", return_value={"offset":0}), patch.object(
                    http, "_readiness", return_value={"4000":200,"4001":200,"3000":200}), patch.object(
                    http, "_origin_status", side_effect=lambda case,*args: case[3]), patch.object(
                    http, "read_log_proof", side_effect=self.mocked_logs):
                session.verify_origin()
                with self.assertRaises(RuntimeError):
                    session.verify_public()
                with self.assertRaises(outer.PerimeterRejected):
                    session.verify_public()
                self.assertEqual(exchange.call_count, 1)
                self.assertFalse((session.root/"public.json").exists())

    def test_deadline_rejects_cached_evidence(self):
        with tempfile.TemporaryDirectory() as temp:
            session = self.session(Path(temp))
            session.deadline = -1
            with self.assertRaisesRegex(outer.PerimeterRejected, "expired"):
                session.current(public=True)


if __name__ == "__main__":
    unittest.main()
