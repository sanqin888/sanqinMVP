"""R4-P3-C: synthetic captures resembling real Nginx -T and Docker inspect.

Never executes Nginx, Docker, systemd, sudo or SSH; does not touch production.
"""
import dataclasses
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_outer_lab_verifier as lab
import sanq_outer_perimeter as outer
from sanq_outer_live_probe import ContainerPin, _docker as protected_docker_readback


class RealPrimitiveEvidenceContractTests(unittest.TestCase):
    def setUp(self):
        self.original = {
            "api": b"server { listen 127.0.0.1:4100; return 200; }\n",
            "web": b"server { listen 127.0.0.1:4200; return 200; }\n",
        }
        self.candidate = {
            "api": b"server { listen 127.0.0.1:4100; return 503; }\n",
            "web": b"server { listen 127.0.0.1:4200; return 503; }\n",
        }
        self.preamble = b"nginx synthetic configuration dump\n"
        self.main = (b"# configuration file /etc/nginx/nginx.conf:\n"
                     b"events {}\nhttp { include /etc/nginx/sites-enabled/*; }\n\n")
        self.footer = (b"\n# configuration file /etc/nginx/other.conf:\n"
                       b"client_max_body_size 25m;\n")
        self.headers = {
            role: ("# configuration file /etc/nginx/sites-enabled/sanq-" +
                   role + ".conf:\n").encode("ascii")
            for role in ("api", "web")
        }
        def dump(files):
            return (self.preamble + self.main +
                    self.headers["api"] + files["api"] + b"\n" +
                    self.headers["web"] + files["web"] + self.footer)
        self.before, self.after = dump(self.original), dump(self.candidate)
        self.scope = outer.Scope(
            source_sha="f8d971c54d2d68949d5a718adbd46fd0fc063688",
            retention_id="1" * 64,
            round_id="2" * 24, protection_sha256="3" * 64,
            original_effective_sha256=outer.digest(self.before),
            maintenance_effective_sha256=outer.digest(self.after),
            clover_container_id="4" * 64,
            window_start_utc="2026-12-27T03:00:00Z",
            window_end_utc="2026-12-27T07:00:00Z")
        self.pin = ContainerPin(
            container_id=self.scope.clover_container_id,
            image_id="sha256:" + "5" * 64,
            started_at="2026-12-21T11:12:13.123456789Z",
            restart_count=0)
        self.initial = self.encode(self.docker(
            running=True, started_at=self.pin.started_at,
            finished_at="0001-01-01T00:00:00Z"))

    def docker(self, *, running, started_at=None, finished_at=None):
        value = {
            "Id": self.pin.container_id, "Image": self.pin.image_id,
            "Created": "2026-12-20T11:00:00.000000001Z",
            "Name": "/sanq-clover-dev-cloudflared",
            "Config": {"Image": "cloudflared@sha256:synthetic"},
            "HostConfig": {"RestartPolicy": {"Name": "unless-stopped"}},
            "RestartCount": 0,
            "State": {
                "Running": running, "Status": "running" if running else "exited",
                "Dead": False, "Restarting": False, "Paused": False,
                "StartedAt": started_at or (
                    "2026-12-26T06:10:00.000000100Z" if running else
                    self.pin.started_at),
                "FinishedAt": finished_at or "2026-12-26T06:00:00.000000001Z"
            }
        }
        return value

    def sample_clover(self):
        return (self.docker(running=False),
                self.docker(running=True))

    def encode(self, value):
        return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()

    def test_nginx_two_site_transition_and_unchanged_include_order(self):
        observed = lab.verify_nginx_lab_transition(
            self.scope, self.before, self.after, self.original, self.candidate)
        self.assertEqual(observed["changedSites"], ["api", "web"])
        self.assertEqual(observed["afterSha256"], self.scope.maintenance_effective_sha256)
        self.assertFalse(observed["canExecute"])
        self.assertFalse(observed["readyToInstall"])

    def test_nginx_unrelated_config_change_rejects_even_with_matching_hash(self):
        changed = self.after.replace(b"25m;", b"26m;")
        scope = dataclasses.replace(
            self.scope, maintenance_effective_sha256=outer.digest(changed))
        with self.assertRaisesRegex(outer.PerimeterRejected, "unrelated"):
            lab.verify_nginx_lab_transition(
                scope, self.before, changed, self.original, self.candidate)

    def test_nginx_extra_enabled_site_rejected(self):
        inserted = self.after + (
            b"\n# configuration file /etc/nginx/sites-enabled/evil.conf:\n"
            b"server { listen 0.0.0.0:443; }\n")
        scope = dataclasses.replace(
            self.scope, maintenance_effective_sha256=outer.digest(inserted))
        with self.assertRaisesRegex(outer.PerimeterRejected, "include set"):
            lab.verify_nginx_lab_transition(
                scope, self.before, inserted, self.original, self.candidate)

    def test_nginx_preamble_change_is_not_hidden(self):
        changed = self.after.replace(
            b"nginx synthetic configuration dump",
            b"nginx altered configuration dump")
        scope = dataclasses.replace(
            self.scope, maintenance_effective_sha256=outer.digest(changed))
        with self.assertRaisesRegex(outer.PerimeterRejected, "unrelated"):
            lab.verify_nginx_lab_transition(
                scope, self.before, changed, self.original, self.candidate)

    def test_nginx_header_reorder_rejects(self):
        reordered = (self.preamble + self.main +
                     self.headers["web"] + self.candidate["web"] + b"\n" +
                     self.headers["api"] + self.candidate["api"] + self.footer)
        scope = dataclasses.replace(self.scope,
                                    maintenance_effective_sha256=outer.digest(reordered))
        with self.assertRaisesRegex(outer.PerimeterRejected, "traversal order"):
            lab.verify_nginx_lab_transition(
                scope, self.before, reordered, self.original, self.candidate)

    def test_nginx_live_candidate_bytes_mismatch_rejects(self):
        changed = self.after.replace(b"return 503;", b"return 502;", 1)
        scope = dataclasses.replace(self.scope,
                                    maintenance_effective_sha256=outer.digest(changed))
        with self.assertRaisesRegex(outer.PerimeterRejected, "site body"):
            lab.verify_nginx_lab_transition(
                scope, self.before, changed, self.original, self.candidate)

    def test_nginx_duplicate_file_headers_fail_closed(self):
        duplicated = self.after + (
            b"\n# configuration file /etc/nginx/sites-enabled/sanq-api.conf:\n"
            b"server { return 503; }\n")
        scope = dataclasses.replace(
            self.scope, maintenance_effective_sha256=outer.digest(duplicated))
        with self.assertRaisesRegex(outer.PerimeterRejected, "duplicate"):
            lab.verify_nginx_lab_transition(
                scope, self.before, duplicated, self.original, self.candidate)

    def test_nginx_untrusted_capture_origin_and_size_reject(self):
        with self.assertRaises(outer.PerimeterRejected):
            lab.verify_nginx_lab_transition(
                self.scope, b"not an nginx capture", self.after,
                self.original, self.candidate)
        with self.assertRaises(outer.PerimeterRejected):
            lab.verify_nginx_lab_transition(
                self.scope, self.before, b"x" * (2 * 1024 * 1024 + 1),
                self.original, self.candidate)

    def test_clover_stopped_to_new_started_generation_observed(self):
        stopped, restarted = self.sample_clover()
        obs = lab.verify_clover_lab_restart(
            self.pin, self.initial, self.encode(stopped), self.encode(restarted))
        self.assertEqual(obs["originalContainerId"], self.pin.container_id)
        self.assertNotEqual(obs["restartedStartedAt"], obs["originalStartedAt"])
        self.assertFalse(obs["canExecute"])
        self.assertFalse(obs["restoreProven"])

    def test_old_production_clover_pin_still_rejects_restarted_generation(self):
        stopped, restarted = self.sample_clover()
        lab.verify_clover_lab_restart(
            self.pin, self.initial, self.encode(stopped), self.encode(restarted))
        # A new generation must NOT silently loosen the currently active
        # protected probe. It needs a separate signed, durable rebind.
        with self.assertRaises(outer.PerimeterRejected):
            protected_docker_readback(self.encode(restarted), self.pin)

    def test_clover_untrusted_original_id_or_image_reject(self):
        stopped, restarted = self.sample_clover()
        for field, val in (("Id", "f" * 64), ("Image", "sha256:" + "a" * 64)):
            with self.subTest(field=field):
                bad = dict(restarted, **{field: val})
                with self.assertRaisesRegex(outer.PerimeterRejected, "identity"):
                    lab.verify_clover_lab_restart(
                        self.pin, self.initial, self.encode(stopped), self.encode(bad))

    def test_clover_stale_started_at_reject(self):
        stopped, restarted = self.sample_clover()
        restarted["State"]["StartedAt"] = self.pin.started_at
        with self.assertRaises(outer.PerimeterRejected):
            lab.verify_clover_lab_restart(
                self.pin, self.initial, self.encode(stopped), self.encode(restarted))

    def test_clover_changed_restart_count_reject(self):
        stopped, restarted = self.sample_clover()
        restarted["RestartCount"] = 1
        with self.assertRaises(outer.PerimeterRejected):
            lab.verify_clover_lab_restart(
                self.pin, self.initial, self.encode(stopped), self.encode(restarted))

    def test_clover_changed_launch_configuration_reject(self):
        stopped, restarted = self.sample_clover()
        restarted["HostConfig"]["RestartPolicy"]["Name"] = "always"
        with self.assertRaisesRegex(outer.PerimeterRejected, "launch"):
            lab.verify_clover_lab_restart(
                self.pin, self.initial, self.encode(stopped), self.encode(restarted))

    def test_clover_stop_or_start_unknown_reject(self):
        stopped, restarted = self.sample_clover()
        for state in ("running", "dead"):
            bad = json.loads(self.encode(stopped))
            bad["State"]["Status"] = state
            with self.subTest(state=state), self.assertRaises(outer.PerimeterRejected):
                lab.verify_clover_lab_restart(
                    self.pin, self.initial, self.encode(bad), self.encode(restarted))
        bad = json.loads(self.encode(restarted))
        bad["State"]["Restarting"] = True
        with self.assertRaises(outer.PerimeterRejected):
            lab.verify_clover_lab_restart(
                self.pin, self.initial, self.encode(stopped), self.encode(bad))

    def test_clover_both_later_captures_drift_from_initial_rejected(self):
        stopped, restarted = self.sample_clover()
        for value in (stopped, restarted):
            value["HostConfig"]["RestartPolicy"]["Name"] = "always"
        with self.assertRaisesRegex(outer.PerimeterRejected, "launch"):
            lab.verify_clover_lab_restart(
                self.pin, self.initial, self.encode(stopped), self.encode(restarted))

    def test_clover_initial_generation_and_required_config_rejected(self):
        stopped, restarted = self.sample_clover()
        for change in ("generation", "config", "paused"):
            initial = json.loads(self.initial)
            if change == "generation":
                initial["State"]["StartedAt"] = "2026-12-21T11:12:13.123456788Z"
            elif change == "config":
                del initial["Config"]
            else:
                initial["State"]["Paused"] = True
            with self.subTest(change=change), self.assertRaises(outer.PerimeterRejected):
                lab.verify_clover_lab_restart(
                    self.pin, self.encode(initial), self.encode(stopped), self.encode(restarted))

    def test_clover_restarted_finished_at_must_match_stop(self):
        stopped, restarted = self.sample_clover()
        restarted["State"]["FinishedAt"] = "2026-12-26T06:00:00.000000002Z"
        with self.assertRaises(outer.PerimeterRejected):
            lab.verify_clover_lab_restart(
                self.pin, self.initial, self.encode(stopped), self.encode(restarted))

    def test_clover_missing_state_fields_fail_closed(self):
        stopped, restarted = self.sample_clover()
        del restarted["State"]["Restarting"]
        with self.assertRaises(outer.PerimeterRejected):
            lab.verify_clover_lab_restart(
                self.pin, self.initial, self.encode(stopped), self.encode(restarted))

    def test_clover_new_generation_must_follow_actual_stop(self):
        stopped, restarted = self.sample_clover()
        stopped["State"]["FinishedAt"] = "2026-12-26T06:11:00.000000000Z"
        with self.assertRaises(outer.PerimeterRejected):
            lab.verify_clover_lab_restart(
                self.pin, self.initial, self.encode(stopped), self.encode(restarted))

    def test_clover_duplicate_key_and_bogus_calendar_reject(self):
        stopped, restarted = self.sample_clover()
        raw = self.encode(stopped).replace(
            b'"RestartCount":0', b'"RestartCount":0,"RestartCount":0')
        with self.assertRaisesRegex(outer.PerimeterRejected, "duplicate"):
            lab.verify_clover_lab_restart(
                self.pin, self.initial, raw, self.encode(restarted))
        restarted["State"]["StartedAt"] = "2026-02-30T06:10:00Z"
        with self.assertRaises(outer.PerimeterRejected):
            lab.verify_clover_lab_restart(
                self.pin, self.initial, self.encode(stopped), self.encode(restarted))


if __name__ == "__main__":
    unittest.main()
