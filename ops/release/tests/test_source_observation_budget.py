"""R6-I content-addressed source reuse and existing deadline boundaries (offline)."""
import base64
import contextlib
import hashlib
import io
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import release_contract as release
import install_minimal_executor as installer

PREFIX = "/repos/" + release.REPOSITORY


def blob(raw):
    sha = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    return PREFIX + "/git/blobs/" + sha, {
        "sha": sha, "size": len(raw), "encoding": "base64",
        "content": base64.b64encode(raw).decode()}


class ImmutableSourceTests(unittest.TestCase):
    def test_exact_blob_reuse_keeps_encoding_and_isolates_consumer_mutations(self):
        path, original = blob(b"SELECT 1;\n")
        original["content"] += "\n"
        fetch = Mock(return_value=dict(original))
        cached = release.immutable_blob_fetch(fetch)
        first = cached(path)
        first["content"] = "private mutation"
        self.assertEqual(cached(path), original)
        fetch.assert_called_once_with(path)
        # Every independent invocation starts with no retained object.
        fresh = release.immutable_blob_fetch(fetch)
        fetch.return_value = {**original, "content": "AAAA"}
        self.assertEqual(fresh(path)["content"], "AAAA")
        self.assertEqual(fetch.call_count, 2)

    def test_only_exact_repository_blob_addresses_are_reused(self):
        path, original = blob(b"SELECT 1;")
        fetch = Mock(return_value=original)
        cached = release.immutable_blob_fetch(fetch)
        for dynamic in (PREFIX + "/commits/main", PREFIX + "/git/commits/" + "1"*40,
                        PREFIX + "/git/trees/" + "2"*40 + "?recursive=1",
                        PREFIX + "/actions/runs/1", PREFIX + "/compare/" + "1"*40 + "...main",
                        PREFIX + "/commits/" + "1"*40 + "/statuses",
                        path + "?ref=main", path.replace(release.REPOSITORY, "other/repo")):
            cached(dynamic)
            cached(dynamic)
            self.assertEqual(fetch.call_args_list[-2].args, (dynamic,))
            self.assertEqual(fetch.call_args_list[-1].args, (dynamic,))
        self.assertEqual(fetch.call_count, 16)

    def test_invalid_objects_and_errors_never_enter_cache(self):
        path, original = blob(b"SELECT 1;")
        cases = ({"sha": "a"*40}, {"size": True}, {"size": original["size"]+1},
                 {"encoding": "utf-8"}, {"content": "!!!!"},
                 {"content": base64.b64encode(b"SELECT 2;").decode()})
        for changes in cases:
            with self.subTest(changes=changes):
                fetch = Mock(side_effect=[{**original, **changes}, original])
                cached = release.immutable_blob_fetch(fetch)
                cached(path)  # The original consumer handles the invalid response.
                self.assertEqual(cached(path), original)
                self.assertEqual(cached(path), original)
                self.assertEqual(fetch.call_count, 2)
        fetch = Mock(side_effect=[release.ReleaseContractError("offline"), original])
        cached = release.immutable_blob_fetch(fetch)
        with self.assertRaises(release.ReleaseContractError):
            cached(path)
        self.assertEqual(cached(path), original)
        self.assertEqual(fetch.call_count, 2)

    def test_count_and_byte_limits_fall_back_to_fresh_reads(self):
        path1, first = blob(b"SELECT 1;")
        path2, second = blob(b"SELECT 2;")
        for limits in ({"_SOURCE_BLOB_LIMIT": 1}, {"_SOURCE_BLOB_BYTES": 0}):
            with self.subTest(limits=limits), patch.multiple(release, **limits):
                fetch = Mock(side_effect={path1: first, path2: second}.__getitem__)
                cached = release.immutable_blob_fetch(fetch)
                self.assertEqual(cached(path1), first)
                self.assertEqual(cached(path2), second)
                self.assertEqual(cached(path2), second)
                self.assertEqual(fetch.call_count, 3)

    def test_cache_hit_still_requires_current_consumer_sha256(self):
        path, value = blob(b"SELECT 1;")
        raw = b"SELECT 1;"
        name = "001_first"
        row = {"name": name, "bytes": len(raw), "gitBlobSha": value["sha"],
               "sha256": hashlib.sha256(raw).hexdigest()}
        history = [{"name": name, "sha256": row["sha256"], "state": "applied"}]
        source, tree = "1"*40, "2"*40
        routes = {path: value, PREFIX + "/git/commits/" + source: {"sha": source, "tree": {"sha": tree}},
                  PREFIX + "/git/trees/" + tree + "?recursive=1": {
                      "sha": tree, "truncated": False, "tree": [{
                          "path": "apps/api/prisma/migrations/" + name + "/migration.sql",
                          "type": "blob", "mode": "100644", "size": len(raw), "sha": value["sha"]}]}}
        fetch = Mock(side_effect=routes.__getitem__)
        cached = release.immutable_blob_fetch(fetch)
        installer._installation_migration_source(source, [row], history, fetch=cached)
        row["sha256"] = history[0]["sha256"] = "f"*64
        with self.assertRaisesRegex(release.ReleaseContractError, "blob bytes differ"):
            installer._installation_migration_source(source, [row], history, fetch=cached)
        self.assertEqual(sum(call.args == (path,) for call in fetch.call_args_list), 1)


class DeadlineTests(unittest.TestCase):
    def test_expired_budget_rejects_before_fetch_even_on_cache_hit(self):
        path, original = blob(b"SELECT 1;")
        remaining = [1]
        fetch = Mock(return_value=original)
        bounded = release.bounded_source_fetch(release.immutable_blob_fetch(fetch), lambda: remaining[0])
        self.assertEqual(bounded(path), original)
        remaining[0] = 0
        with self.assertRaisesRegex(release.ReleaseContractError, "deadline exhausted"):
            bounded(path)
        fetch.assert_called_once_with(path)
        # Stage reset is explicit; a fresh valid deadline may use same object.
        remaining[0] = 2
        self.assertEqual(bounded(path), original)
        fetch.assert_called_once_with(path)

    def test_late_response_blocks_and_does_not_leak_budget_to_next_role(self):
        left = [2]
        def late(path):
            left[0] = -1
            return {"sha": "1"*40}
        bounded = release.bounded_source_fetch(late, lambda: left[0])
        with self.assertRaisesRegex(release.ReleaseContractError, "deadline exhausted"):
            bounded(PREFIX + "/commits/main")
        self.assertEqual(release._SOURCE_BUDGET.get(), ())
        self.assertEqual(release._source_timeout(), 15)

    def test_actual_transport_timeout_is_capped_and_nested_budget_cannot_expand(self):
        path = PREFIX + "/commits/main"
        response = io.BytesIO(b"{}")
        response.headers = {}
        with patch.object(release, "_vm_api_context", return_value=False), \
             patch.object(release, "urlopen", return_value=response) as opened:
            with release.source_request_budget(lambda: 3):
                bounded = release.bounded_source_fetch(release.github_json, lambda: 8)
                self.assertEqual(bounded(path), {})
            self.assertEqual(opened.call_args.kwargs, {"timeout": 3})
        self.assertEqual(release._source_timeout(), 15)

    def test_actual_transport_rejects_late_read_without_returning_authority(self):
        path = PREFIX + "/commits/main"
        left = [2]
        response = io.BytesIO(b"{}")
        response.headers = {}
        def load(stream):
            left[0] = 0
            return {}
        with patch.object(release, "_vm_api_context", return_value=False), \
             patch.object(release, "urlopen", return_value=response), \
             patch.object(release.json, "load", side_effect=load):
            with self.assertRaisesRegex(release.ReleaseContractError, "deadline exhausted"):
                release.bounded_source_fetch(release.github_json, lambda: left[0])(path)
        self.assertEqual(release._source_timeout(), 15)


class PreflightProgressTests(unittest.TestCase):
    def test_only_interactive_preflight_fixed_messages_and_bounded_progress(self):
        source, retained = "a"*40, "b"*64
        stderr = io.StringIO()
        token = installer._installation_diagnostic_begin("preflight", source, retained, False)
        try:
            with patch.object(installer, "ROOT", Path("/opt/sanq/install-bootstrap") / source), \
                 patch.object(installer.os, "geteuid", return_value=0), \
                 patch.object(installer.sys, "platform", "linux"), \
                 contextlib.redirect_stderr(stderr), patch.object(stderr, "isatty", return_value=True), \
                 contextlib.redirect_stdout(io.StringIO()) as stdout:
                installer._installation_diagnostic_checkpoint("HOST_PREFLIGHT", "MIGRATIONS")
                state = installer._INSTALL_DIAGNOSTIC.get()
                installer._preflight_progress(state, "BLOBS", position=50, total=204)
                installer._preflight_progress(state, "private credential")
                installer._preflight_progress(state, "BLOBS", position=-1, total=204)
                for _ in range(200):
                    installer._preflight_progress(state, "BLOBS", position=50, total=204)
                installer._preflight_progress(state, "DEADLINE")
                self.assertEqual(stdout.getvalue(), "")
                self.assertEqual(len(stderr.getvalue().splitlines()), 161)
                self.assertIn("blobs verified=50/204", stderr.getvalue())
                self.assertTrue(stderr.getvalue().endswith("MIGRATIONS DEADLINE\n"))
                self.assertNotIn("private credential", stderr.getvalue())
                self.assertNotIn(source, stderr.getvalue())
        finally:
            installer._INSTALL_DIAGNOSTIC.reset(token)

    def test_noninteractive_and_other_roles_do_not_emit(self):
        stderr = io.StringIO()
        for role, tty in (("preflight", False), ("run", True), ("cleanup", True)):
            token = installer._installation_diagnostic_begin(role, "a"*40, "b"*64, False)
            try:
                with patch.object(installer, "ROOT", Path("/opt/sanq/install-bootstrap") / ("a"*40)), \
                     patch.object(installer.os, "geteuid", return_value=0), \
                     patch.object(installer.sys, "platform", "linux"), contextlib.redirect_stderr(stderr), \
                     patch.object(stderr, "isatty", return_value=tty):
                    installer._preflight_progress(installer._INSTALL_DIAGNOSTIC.get(), "BLOCKED")
            finally:
                installer._INSTALL_DIAGNOSTIC.reset(token)
        self.assertEqual(stderr.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
