"""Synthetic, no network/root/Docker: R4 independent perimeter transitions."""
import dataclasses
import datetime as dt
import os
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_outer_perimeter as outer


class Host:
    def __init__(self, scope):
        self.scope = scope
        self.originals = {role: "/etc/nginx/sites-available/sanq-" + role + ".conf"
                          for role in outer.ROLES}
        self.candidates = {role: "/etc/nginx/sites-available/" + scope.candidate_names[role]
                           for role in outer.ROLES}
        self.links = self.originals.copy()
        # Historical candidates for the same source already exist and must remain.
        self.files = {"sanq-fi-" + scope.source_sha[:8] + "-api.conf": "a" * 64,
                      "sanq-fi-" + scope.source_sha[:8] + "-web.conf": "b" * 64}
        self.historical = self.files.copy()
        self.clover_id = scope.clover_container_id
        self.running = True
        self.locked = True
        self.no_install = True
        self.healthy = True
        self.paused = True
        self.timers = False
        self.origin = False
        self.public = False
        self.drained = False
        self.operations = []
        self.fail = None
        self.preview_digest = None
        self.effective_override = None

    def _effect(self, name):
        self.operations.append(name)
        if name == self.fail:
            raise RuntimeError("injected unknown " + name)

    def guard(self, scope):
        if scope != self.scope:
            raise outer.PerimeterRejected("wrong operator round")
        self._effect("guard")

    def observe(self):
        if self.links == self.originals:
            effective = self.scope.original_effective_sha256
        elif self.links == self.candidates:
            effective = self.scope.maintenance_effective_sha256
        else:
            effective = "f" * 64
        return outer.Observation(
            links=self.links.copy(), candidate_hashes=self.files.copy(),
            effective_sha256=self.effective_override or effective,
            clover_container_id=self.clover_id,
            clover_running=self.running, locks_held=self.locked,
            no_formal_installation=self.no_install,
            original_writers_healthy=self.healthy,
            timers_paused=self.paused, timers_active=self.timers,
            origin_ok=self.origin, public_ok=self.public,
            old_workers_drained=self.drained)

    def create_candidate(self, name, raw):
        if name in self.files:
            raise outer.PerimeterRejected("no overwrite")
        self._effect("candidate-" + name.rsplit("-", 1)[-1][:-5])
        self.files[name] = outer.digest(raw)

    def replace_link(self, role, target):
        self._effect("link-" + role + "-" + target.rsplit("/", 1)[-1])
        self.links[role] = target

    def private_preview(self, scope, candidate_raw):
        self._effect("preview")
        if scope != self.scope or set(candidate_raw) != set(outer.ROLES):
            raise outer.PerimeterRejected("unreviewed preview")
        return self.preview_digest or scope.maintenance_effective_sha256

    def nginx_syntax(self):
        self._effect("syntax")

    def nginx_reload(self):
        self._effect("reload")

    def verify_worker_drain(self):
        self._effect("drain")
        self.drained = True

    def stop_clover(self, identity):
        if identity != self.clover_id:
            raise outer.PerimeterRejected("Clover drift")
        self._effect("stop")
        self.running = False

    def start_clover(self, identity):
        if identity != self.clover_id:
            raise outer.PerimeterRejected("Clover drift")
        self._effect("start")
        self.running = True

    def verify_origin(self):
        self._effect("origin")
        self.origin = True

    def verify_public(self):
        self._effect("public")
        self.public = True


class OuterPerimeterTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        now = dt.datetime.now(dt.timezone.utc)
        self.scope = outer.Scope(
            source_sha="f8d971c54d2d68949d5a718adbd46fd0fc063688",
            retention_id="2" * 64, round_id="0" * 23 + "1",
            protection_sha256="3" * 64,
            original_effective_sha256="4" * 64,
            maintenance_effective_sha256="5" * 64,
            clover_container_id="6" * 64,
            window_start_utc=(now - dt.timedelta(minutes=2)).isoformat().replace("+00:00", "Z"),
            window_end_utc=(now + dt.timedelta(minutes=20)).isoformat().replace("+00:00", "Z"))
        self.host = Host(self.scope)
        self.root = Path(self.tmp.name) / "one-round"
        self.raw = {"api": b"server { return 503; }\n", "web": b"server { return 503; }\n"}

    def isolate(self):
        return outer.isolate(self.scope, self.root, self.host.originals,
                             self.host.candidates, self.raw, self.host)

    def review(self):
        with outer.Journal(self.root) as journal:
            return outer.review_exit(self.scope, journal, self.host)

    def approval(self, review, *, nonce="c" * 24, approved=True):
        return {"scopeSha256": self.scope.sha256,
                "reviewSha256": outer.digest(outer.canonical(review)),
                "exitNonce": nonce, "macIntentSha256": "a" * 64,
                "approvedForSafeExit": approved}

    def exit(self, review, approval=None):
        with outer.Journal(self.root) as journal:
            return outer.safe_exit(self.scope, journal, review,
                                   approval or self.approval(review), self.host)

    def test_same_source_different_round_has_no_historical_name_collision(self):
        later = dataclasses.replace(self.scope, round_id="0" * 23 + "2")
        self.assertNotEqual(self.scope.candidate_names, later.candidate_names)
        self.assertTrue(all(self.scope.round_id in name for name in self.scope.candidate_names.values()))
        self.isolate()
        self.assertEqual(self.host.historical, {k: self.host.files[k] for k in self.host.historical})

    def test_complete_isolation_exit_and_independent_business_review(self):
        self.isolate()
        self.assertEqual(self.review()["classification"], "ISOLATED")
        with outer.Journal(self.root) as journal:
            complete = journal.read("isolation-complete.json")
            self.assertFalse(complete["canExecute"])
            self.assertFalse(complete["readyToInstall"])
        exit_path = self.exit(self.review())
        self.assertEqual(self.host.links, self.host.originals)
        self.assertTrue(self.host.running)
        with outer.Journal(exit_path) as receipt:
            self.assertFalse(receipt.read("perimeter-restored.json")["readyForBusiness"])
        with self.assertRaises(outer.PerimeterRejected):
            outer.verify_business(self.scope, exit_path, self.host)
        self.host.timers, self.host.paused = True, False
        outer.verify_business(self.scope, exit_path, self.host)
        with outer.Journal(exit_path) as receipt:
            business = receipt.read("business-verified.json")
            self.assertEqual(business["outcome"], "PERIMETER_BUSINESS_CHECKS_PASSED")
            self.assertFalse(business["restoreProven"])
        with self.assertRaises(outer.PerimeterRejected):
            outer.verify_business(self.scope, exit_path, self.host)

    def test_same_round_is_never_replayed_even_after_success(self):
        self.isolate()
        before = list(self.host.operations)
        with self.assertRaises((FileExistsError, outer.PerimeterRejected)):
            self.isolate()
        self.assertEqual(before, self.host.operations[0:len(before)])
        self.assertEqual(self.host.links, self.host.candidates)

    def test_pre_link_unknown_candidate_fails_closed_without_live_changes(self):
        self.host.fail = "candidate-web"
        with self.assertRaises(RuntimeError):
            self.isolate()
        self.assertEqual(self.review()["classification"], "UNKNOWN")
        with self.assertRaises(outer.PerimeterRejected):
            self.exit(self.review())
        self.assertEqual(self.host.links, self.host.originals)

    def test_private_preview_failure_is_intent_only_then_separate_exit(self):
        self.host.fail = "preview"
        with self.assertRaises(RuntimeError):
            self.isolate()
        self.assertEqual(self.review()["classification"], "INTENT_ONLY")
        self.host.fail = None
        path = self.exit(self.review())
        with outer.Journal(path) as receipt:
            self.assertEqual(receipt.read("perimeter-restored.json")["outcome"],
                             "PERIMETER_RESTORED_PENDING_BUSINESS")
        self.assertEqual(self.host.links, self.host.originals)

    def test_first_link_failure_does_not_replay_and_requires_new_exit(self):
        self.host.fail = "link-web-" + self.host.candidates["web"].rsplit("/", 1)[-1]
        with self.assertRaises(RuntimeError):
            self.isolate()
        self.assertEqual(self.review()["classification"], "LINK_PARTIAL")
        self.host.fail = None
        approval = self.approval(self.review(), approved=False)
        with self.assertRaises(outer.PerimeterRejected):
            self.exit(self.review(), approval)
        self.exit(self.review())
        self.assertEqual(self.host.links, self.host.originals)
        self.assertEqual(self.host.historical, {k: self.host.files[k] for k in self.host.historical})

    def test_reload_unknown_never_automatically_recovers(self):
        self.host.fail = "reload"
        with self.assertRaises(RuntimeError):
            self.isolate()
        review = self.review()
        self.assertEqual(review["classification"], "UNKNOWN")
        with self.assertRaises(outer.PerimeterRejected):
            self.exit(review)
        self.assertEqual(self.host.links, self.host.candidates)

    def test_clover_unknown_never_automatically_recovers(self):
        self.host.fail = "stop"
        with self.assertRaises(RuntimeError):
            self.isolate()
        self.assertEqual(self.review()["classification"], "UNKNOWN")
        with self.assertRaises(outer.PerimeterRejected):
            self.exit(self.review())
        self.assertTrue(self.host.running)

    def test_public_probe_failure_after_confirmed_clover_stop_can_exit(self):
        self.host.fail = "public"
        with self.assertRaises(RuntimeError):
            self.isolate()
        self.assertEqual(self.review()["classification"], "ISOLATED_UNVERIFIED")
        self.host.fail = None
        self.exit(self.review())
        self.assertEqual(self.host.links, self.host.originals)
        self.assertTrue(self.host.running)

    def test_business_requires_new_origin_and_public_probes(self):
        self.isolate()
        self.exit(self.review())
        self.host.timers, self.host.paused = True, False
        self.host.origin, self.host.public = False, False
        before = len(self.host.operations)
        outer.verify_business(self.scope, self.root / ("exit-" + "c" * 24), self.host)
        self.assertIn("origin", self.host.operations[before:])
        self.assertIn("public", self.host.operations[before:])

    def test_authority_must_bind_exact_review_and_mac_consumption(self):
        self.isolate()
        review = self.review()
        bad = self.approval(review)
        bad["reviewSha256"] = "f" * 64
        with self.assertRaises(outer.PerimeterRejected):
            self.exit(review, bad)
        bad = self.approval(review)
        bad["macIntentSha256"] = "short"
        with self.assertRaises(outer.PerimeterRejected):
            self.exit(review, bad)
        self.assertEqual(self.host.links, self.host.candidates)

    def test_root_receipt_cannot_be_modified_or_appended_twice(self):
        self.isolate()
        with outer.Journal(self.root) as journal:
            original = journal.read("00-round.json")
            with self.assertRaises(FileExistsError):
                journal.append("00-round.json", original)
            self.assertEqual(journal.read("00-round.json"), original)

    def test_tampered_original_round_and_unexpected_events_fail_closed(self):
        self.isolate()
        with outer.Journal(self.root) as journal:
            journal.append("unexpected.json", {"v": 1})
            with self.assertRaises(outer.PerimeterRejected):
                outer.review_exit(self.scope, journal, self.host)

    def test_ineligible_host_blocks_before_creating_journal(self):
        self.host.no_install = False
        with self.assertRaises(outer.PerimeterRejected):
            self.isolate()
        self.assertFalse(self.root.exists())
        self.host.no_install = True
        self.host.paused = False
        with self.assertRaises(outer.PerimeterRejected):
            self.isolate()
        self.assertFalse(self.root.exists())
        self.host.paused = True
        self.host.locked = False
        with self.assertRaises(outer.PerimeterRejected):
            self.isolate()
        self.assertFalse(self.root.exists())

    def test_prior_round_candidate_artifacts_do_not_block_next_round(self):
        self.isolate()
        old_created = {name: self.host.files[name] for name in self.scope.candidate_names.values()}
        later_scope = dataclasses.replace(self.scope, round_id="0" * 23 + "2")
        later_host = Host(later_scope)
        later_host.files.update(self.host.files)
        later_root = Path(self.tmp.name) / "later-round"
        outer.isolate(later_scope, later_root, later_host.originals,
                      later_host.candidates, self.raw, later_host)
        self.assertEqual(old_created, {name: later_host.files[name] for name in old_created})
        self.assertEqual(later_host.links, later_host.candidates)

    def test_effective_original_drift_never_classifies_as_no_mutation(self):
        self.host.fail = "preview"
        with self.assertRaises(RuntimeError):
            self.isolate()
        self.host.effective_override = "e" * 64
        self.assertEqual(self.review()["classification"], "UNKNOWN")

    def test_receipt_symlink_and_noncanonical_bytes_are_refused(self):
        self.isolate()
        with outer.Journal(self.root) as journal:
            os.symlink("00-round.json", self.root / "shadow.json")
            with self.assertRaises(OSError):
                journal.read("shadow.json")
            (self.root / "raw.json").write_text('{ "a": 1 }')
            (self.root / "raw.json").chmod(0o600)
            with self.assertRaises(outer.PerimeterRejected):
                journal.read("raw.json")

    def test_wrong_effective_config_refuses_before_writes(self):
        self.host.effective_override = "8" * 64
        with self.assertRaises(outer.PerimeterRejected):
            self.isolate()
        self.assertFalse(self.root.exists())

    def test_private_preview_wrong_digest_rejects_before_link_switch(self):
        self.host.preview_digest = "e" * 64
        with self.assertRaises(outer.PerimeterRejected):
            self.isolate()
        self.assertEqual(self.host.links, self.host.originals)
        self.assertEqual(self.review()["classification"], "INTENT_ONLY")

    def test_staged_candidate_tamper_blocks_independent_exit(self):
        self.host.fail = "preview"
        with self.assertRaises(RuntimeError):
            self.isolate()
        self.host.files[self.scope.candidate_names["api"]] = "0" * 64
        with self.assertRaises(outer.PerimeterRejected):
            self.review()

    def test_stale_review_is_not_exit_permission(self):
        self.isolate()
        review = self.review()
        self.host.origin = False
        with self.assertRaises(outer.PerimeterRejected):
            self.exit(review)
        self.assertEqual(self.host.links, self.host.candidates)

    def test_unjournaled_live_link_is_unknown(self):
        self.host.fail = "preview"
        with self.assertRaises(RuntimeError):
            self.isolate()
        self.host.links["api"] = self.host.candidates["api"]
        review = self.review()
        self.assertEqual(review["classification"], "UNKNOWN")
        with self.assertRaises(outer.PerimeterRejected):
            self.exit(review)

    def test_out_of_order_intent_is_rejected(self):
        self.host.fail = "candidate-api"
        with self.assertRaises(RuntimeError):
            self.isolate()
        with outer.Journal(self.root) as journal:
            journal.append("link-web-intent.json", {
                "kind": "sanq-perimeter-intent",
                "scopeSha256": self.scope.sha256, "step": "link-web"})
        with self.assertRaisesRegex(outer.PerimeterRejected, "out-of-order"):
            self.review()

    def test_new_nonce_cannot_repeat_consumed_exit(self):
        self.host.fail = "preview"
        with self.assertRaises(RuntimeError):
            self.isolate()
        self.host.fail = None
        self.exit(self.review())
        review = self.review()
        self.assertEqual(review["classification"], "UNKNOWN")
        with self.assertRaises(outer.PerimeterRejected):
            self.exit(review, self.approval(review, nonce="d" * 24))
        self.assertFalse((self.root / ("exit-" + "d" * 24)).exists())

    def test_drain_drift_blocks_isolation_completion(self):
        original_public = self.host.verify_public
        def lose_drain():
            original_public()
            self.host.drained = False
        self.host.verify_public = lose_drain
        with self.assertRaisesRegex(outer.PerimeterRejected, "final state drift"):
            self.isolate()
        self.assertFalse((self.root / "isolation-complete.json").exists())

    def test_drain_drift_blocks_restore_completion(self):
        self.isolate()
        original_start = self.host.start_clover
        def lose_drain(identity):
            original_start(identity)
            self.host.drained = False
        self.host.start_clover = lose_drain
        with self.assertRaisesRegex(outer.PerimeterRejected, "not restored"):
            self.exit(self.review())
        self.assertFalse((self.root / ("exit-" + "c" * 24) /
                          "perimeter-restored.json").exists())

    def test_expired_window_blocks_before_journal_creation(self):
        old = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=2)
        expired = dataclasses.replace(
            self.scope,
            window_start_utc=old.isoformat().replace("+00:00", "Z"),
            window_end_utc=(old + dt.timedelta(minutes=30)).isoformat().replace("+00:00", "Z"))
        self.host.scope = expired
        with self.assertRaises(outer.PerimeterRejected):
            outer.isolate(expired, self.root, self.host.originals,
                          {role: "/etc/nginx/sites-available/" + expired.candidate_names[role]
                           for role in outer.ROLES}, self.raw, self.host)
        self.assertFalse(self.root.exists())

    def test_invalid_round_and_nonce_rejected(self):
        with self.assertRaises(outer.PerimeterRejected):
            dataclasses.replace(self.scope, round_id="0" * 23 + "/")
        self.isolate()
        review = self.review()
        with self.assertRaises(outer.PerimeterRejected):
            self.exit(review, self.approval(review, nonce="bad"))

    def test_no_external_side_effects_are_needed_for_readonly_review(self):
        self.isolate()
        before = list(self.host.operations)
        review = self.review()
        self.assertEqual(review["classification"], "ISOLATED")
        self.assertFalse(any(a in self.host.operations[len(before):] for a in
                             ("reload", "stop", "start")))


if __name__ == "__main__":
    unittest.main()
