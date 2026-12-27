"""R4-P3 read-only Linux host probe: mocked command/filesystem, no live operations."""
import dataclasses
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_outer_perimeter as outer
import sanq_outer_live_probe as live


def properties(keys, fields):
    return ("\n".join(k + "=" + str(fields[k]) for k in keys) + "\n").encode("ascii")


class FakeRunner:
    def __init__(self, scope, pins):
        self.scope, self.pins = scope, pins
        self.commands = []
        self.nginx_bytes = b"synthetic nginx -T output\n"
        self.timer_state = {k: ("active", "waiting") for k in live.TIMERS}
        self.fail_state = None
        self.unit_rows = "● sanq-runtime-install-" + ("a" * 64) + ".service loaded failed failed old task\n"
        self.extra_container = None
        self.clover_running = True
        self.clover_id_drift = False
        self.worker_healthy = True
        self.manager_drift = False

    def __call__(self, argv, *, maximum, timeout):
        self.commands.append(argv)
        if self.fail_state == argv[0]:
            raise outer.PerimeterRejected("modeled failure")
        if argv == live.NGINX:
            return self.nginx_bytes
        if argv[:3] == ("/usr/bin/systemctl", "show", "--no-pager"):
            keys = tuple(argv[3][len("--property="):].split(","))
            if argv[-1] == "nginx.service":
                return properties(keys, {"Id": "nginx.service", "LoadState": "loaded",
                  "ActiveState": "active", "SubState": "running",
                  "MainPID": str(self.pins.nginx_main_pid + int(self.manager_drift)),
                  "ControlPID": "0", "NeedDaemonReload": "no",
                  "InvocationID": self.pins.nginx_invocation_id})
            active, sub = self.timer_state[argv[-1]]
            return properties(keys, {"Id": argv[-1], "LoadState": "loaded",
                 "ActiveState": active, "SubState": sub, "UnitFileState": "enabled"})
        if argv[:len(live.DOCKER)] == live.DOCKER:
            if "ps" in argv:
                ids = [v.container_id for v in self.pins.containers.values()]
                return ("\n".join(ids + ([self.extra_container] if self.extra_container else []))
                        + "\n").encode("ascii")
            identity = argv[-1]
            allpins = {v.container_id: v for v in self.pins.containers.values()}
            allpins[self.pins.clover.container_id] = self.pins.clover
            pin = allpins[identity]
            running = self.clover_running if identity == self.pins.clover.container_id else True
            state = {"Running": running, "Status": "running" if running else "exited",
                     "Restarting": False, "Dead": False, "StartedAt": pin.started_at,
                     "Health": {"Status": "healthy" if self.worker_healthy else "unhealthy"}}
            value = {"Id": "0" * 64 if self.clover_id_drift and
                     identity == self.pins.clover.container_id else identity,
                     "Image": pin.image_id, "Created": "2026-12-21T00:00:00Z",
                     "RestartCount": pin.restart_count,
                     "State": state, "HostConfig": {"RestartPolicy": {"Name": "always"}}}
            return json.dumps(value, separators=(",", ":")).encode()
        if argv[:2] == ("/usr/bin/systemctl", "list-units"):
            return self.unit_rows.encode()
        raise AssertionError("unapproved read call " + str(argv))


class ReadOnlyHostTests(unittest.TestCase):
    def setUp(self):
        self.scope = outer.Scope(
            source_sha="f8d971c54d2d68949d5a718adbd46fd0fc063688",
            retention_id="1"*64, round_id="a"*24, protection_sha256="2"*64,
            original_effective_sha256="3"*64, maintenance_effective_sha256="4"*64,
            clover_container_id="5"*64,
            window_start_utc="2026-12-27T03:00:00Z",
            window_end_utc="2026-12-27T07:00:00Z")
        self.pins = live.LivePins(
            scope_sha256=self.scope.sha256,
            originals_sha256={"api": "7"*64, "web": "8"*64},
            containers={k: live.ContainerPin(
                container_id=str(i+1)*64, image_id="sha256:"+"9"*64,
                started_at="2026-12-20T07:11:31.692545565Z",
                restart_count=0) for i,k in enumerate(live.ROLES)},
            clover=live.ContainerPin(container_id="5"*64,
                image_id="sha256:"+"a"*64,
                started_at="2026-12-23T04:01:00Z", restart_count=0),
            nginx_main_pid=3005254, nginx_invocation_id="b"*32)
        self.runner = FakeRunner(self.scope, self.pins)
        self.probe = live.LiveReadOnlyProbe(self.scope, self.pins, runner=self.runner)
        self.read = patch.object(live, "_read", side_effect=lambda path, leaf:
                  self.pins.originals_sha256["api" if leaf == "sanq-api.conf" else "web"])
        self.links = patch.object(live, "_links", return_value={
            "api": "/etc/nginx/sites-available/sanq-api.conf",
            "web": "/etc/nginx/sites-available/sanq-web.conf"})
        self.namespace = patch.object(live, "_empty_private_namespace", return_value=None)
        self.no_candidates = patch.object(live.os, "lstat", side_effect=FileNotFoundError)
        self.no_candidates.start(); self.addCleanup(self.no_candidates.stop)
        self.nginx_dirs = patch.object(live, "_checked_nginx_dirs", return_value=None)
        self.nginx_dirs.start(); self.addCleanup(self.nginx_dirs.stop)
        self.read.start(); self.addCleanup(self.read.stop)
        self.links.start(); self.addCleanup(self.links.stop)
        self.namespace.start(); self.addCleanup(self.namespace.stop)

    def test_full_read_only_scan_is_observation_not_write_permission(self):
        actual = self.probe.inspect()
        self.assertEqual(actual.effective_sha256, outer.digest(self.runner.nginx_bytes))
        self.assertTrue(actual.original_writers_healthy)
        self.assertTrue(actual.no_formal_installation)
        self.assertTrue(actual.clover_running)
        self.assertTrue(actual.timers_active)
        self.assertFalse(actual.timers_paused)
        for field in ("locks_held", "origin_ok", "public_ok", "old_workers_drained"):
            self.assertFalse(getattr(actual, field))
        ids = {self.pins.clover.container_id}
        ids.update(p.container_id for p in self.pins.containers.values())
        self.assertTrue(all(live._allowed_argv(v, ids) for v in self.runner.commands))
        self.assertEqual(len(self.runner.commands), 12)

    def test_readonly_probe_rejects_caller_supplied_clover_pin_override(self):
        changed = dataclasses.replace(self.pins.clover, started_at="2026-12-27T05:00:00Z")
        with self.assertRaisesRegex(outer.PerimeterRejected, "unbound Clover"):
            self.probe._inspect(changed)
        self.assertEqual(self.runner.commands, [])

    def test_real_probe_cannot_be_passed_as_live_mutator(self):
        with self.assertRaisesRegex(outer.PerimeterRejected, "NOT_ADMITTED"):
            self.probe.guard(self.scope)
        for name in ("create_candidate", "replace_link", "nginx_reload",
                     "stop_clover", "start_clover", "verify_origin",
                     "private_preview", "verify_public"):
            with self.subTest(name=name), self.assertRaisesRegex(
                    outer.PerimeterRejected, "NOT_ADMITTED"):
                getattr(self.probe, name)

    def test_core_state_machine_refuses_readonly_probe_as_install_guard(self):
        with self.assertRaisesRegex(outer.PerimeterRejected, "NOT_ADMITTED"):
            outer._bound(self.scope, self.probe, require_window=False)
        self.assertEqual(self.runner.commands, [])

    def test_paused_timers_observed_but_never_started(self):
        self.runner.timer_state = {t: ("inactive", "dead") for t in live.TIMERS}
        obs = self.probe.inspect()
        self.assertTrue(obs.timers_paused)
        self.assertFalse(obs.timers_active)

    def test_mixed_timers_fail_closed(self):
        self.runner.timer_state[live.TIMERS[1]] = ("inactive", "dead")
        with self.assertRaisesRegex(outer.PerimeterRejected, "timers"):
            self.probe.inspect()

    def test_nginx_manager_generation_drift_blocks(self):
        self.runner.manager_drift = True
        with self.assertRaisesRegex(outer.PerimeterRejected, "Nginx manager"):
            self.probe.inspect()

    def test_new_compose_container_blocks(self):
        self.runner.extra_container = "f" * 64
        with self.assertRaisesRegex(outer.PerimeterRejected, "project inventory"):
            self.probe.inspect()

    def test_clover_identity_drift_blocks(self):
        self.runner.clover_id_drift = True
        with self.assertRaisesRegex(outer.PerimeterRejected, "Docker generation"):
            self.probe.inspect()

    def test_historical_failed_install_units_are_not_running(self):
        self.probe.inspect()
        self.assertTrue(live._is_idle(self.runner.unit_rows.encode()))
        self.assertTrue(live._is_idle(b""))

    def test_active_install_task_blocks(self):
        self.runner.unit_rows = "sanq-runtime-install-" + ("a" * 64) + \
            ".service loaded active running installer\n"
        with self.assertRaisesRegex(outer.PerimeterRejected, "installation unit"):
            self.probe.inspect()

    def test_unexpected_unit_or_partial_record_blocks(self):
        for raw in (b"other.service loaded failed failed invalid\n",
                    b"sanq-runtime-install-" + b"a"*64 + b".service\n",
                    b"sanq-runtime-install-" + b"a"*64 + b".service loaded activating start\n"):
            with self.subTest(raw=raw), self.assertRaises(outer.PerimeterRejected):
                live._is_idle(raw)

    def test_incompatible_round_or_incomplete_pins_block_before_io(self):
        other = dataclasses.replace(self.scope, round_id="c"*24)
        with self.assertRaisesRegex(outer.PerimeterRejected, "Protection"):
            live.LiveReadOnlyProbe(other, self.pins, runner=self.runner)
        with self.assertRaises(outer.PerimeterRejected):
            dataclasses.replace(self.pins, nginx_main_pid=0)
        with self.assertRaises(outer.PerimeterRejected):
            dataclasses.replace(self.pins, containers={"api": self.pins.containers["api"]})

    def test_raw_docker_state_invalid_or_ambiguous_blocks(self):
        pin = self.pins.containers["api"]
        raw = {"Id": pin.container_id, "Image": pin.image_id,
               "Created": "2026-12-20T00:00:00Z", "RestartCount": 0,
               "HostConfig": {},
               "State": {"Running": True, "Status": "running",
                         "Restarting": False, "Dead": False,
                         "StartedAt": pin.started_at}}
        self.assertTrue(live._docker(json.dumps(raw).encode(), pin))
        for field, value in (("Id", "f"*64), ("RestartCount", 2), ("Image", "sha256:"+"0"*64)):
            mutated = dict(raw, **{field: value})
            with self.subTest(field=field), self.assertRaises(outer.PerimeterRejected):
                live._docker(json.dumps(mutated).encode(), pin)
        with self.assertRaises(outer.PerimeterRejected):
            live._docker(b'{"State":{}}', pin)

    def test_systemctl_properties_missing_duplicate_or_unexpected_block(self):
        keys = ("Id", "LoadState")
        self.assertEqual(live._properties(b"Id=nginx.service\nLoadState=loaded\n", keys),
                         {"Id": "nginx.service", "LoadState": "loaded"})
        for raw in (b"Id=nginx.service\n", b"Id=x\nId=y\n",
                    b"Id=x\nUnknown=y\n", b"Id=x\nLoadState=loaded\nLoadState=loaded\n"):
            with self.subTest(raw=raw), self.assertRaises(outer.PerimeterRejected):
                live._properties(raw, keys)

    def test_runner_allowlist_has_no_mutating_command(self):
        good = (live.NGINX, ("/usr/bin/systemctl", "show", "--no-pager",
            "--property=" + ",".join(live.TIMER_PROPERTIES), "sanq-backup.timer"))
        for argv in good:
            self.assertTrue(live._allowed_argv(argv))
        bad = (("/usr/bin/systemctl", "start", "sanq-backup.timer"),
               ("/usr/sbin/nginx", "-s", "reload"),
               (*live.DOCKER, "stop", "a"*64),
               (*live.DOCKER, "inspect", "--type", "container", "--format",
                 "{{json .}}", "not-an-id"),
               ("/usr/bin/bash", "-c", "echo test"))
        for argv in bad:
            with self.subTest(argv=argv):
                self.assertFalse(live._allowed_argv(argv))
        permitted = {self.pins.clover.container_id}
        permitted.update(p.container_id for p in self.pins.containers.values())
        with self.assertRaisesRegex(outer.PerimeterRejected, "allowlist"):
            live.BoundedReadOnlyCommands(permitted)(bad[0], maximum=100, timeout=1)
        allowed_inspect = (*live.DOCKER, "inspect", "--type", "container",
                           "--format", "{{json .}}", self.pins.clover.container_id)
        unknown_inspect = (*live.DOCKER, "inspect", "--type", "container",
                           "--format", "{{json .}}", "f"*64)
        self.assertTrue(live._allowed_argv(allowed_inspect, permitted))
        self.assertFalse(live._allowed_argv(unknown_inspect, permitted))

    def test_original_hash_drift_blocks(self):
        with patch.object(live, "_read", return_value="f"*64):
            with self.assertRaisesRegex(outer.PerimeterRejected, "original Nginx"):
                self.probe.inspect()

    def test_empty_nginx_dump_fails_closed(self):
        self.runner.nginx_bytes = b""
        with self.assertRaisesRegex(outer.PerimeterRejected, "Nginx configuration"):
            self.probe.inspect()

    def test_read_only_command_failure_never_fabricates_success(self):
        self.runner.fail_state = "/usr/sbin/nginx"
        with self.assertRaisesRegex(outer.PerimeterRejected, "modeled failure"):
            self.probe.inspect()


if __name__ == "__main__":
    unittest.main()
