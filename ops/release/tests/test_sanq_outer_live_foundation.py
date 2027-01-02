"""R4 Foundation offline fixtures; no real host commands or production writes."""
import contextlib
import gzip
import io
import json
import os
from pathlib import Path
import tempfile
import time
from types import SimpleNamespace
import unittest
from unittest.mock import patch, Mock
import tarfile
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_outer_perimeter as outer
import sanq_outer_live_foundation as foundation
import sanq_outer_live_mutations as writer
from test_sanq_outer_nginx_http_evidence import scope


def paused_protection():
    policy = {"LoadState":"loaded","NeedDaemonReload":"no",
              "Persistent":"yes","UnitFileState":"enabled"}
    timer = {"LoadState":"loaded","ActiveState":"inactive","SubState":"dead",
             "LastTriggerUSec":"prior", "NextElapseUSecRealtime":"",
             "NextElapseUSecMonotonic":"infinity"}
    service = {"LoadState":"loaded","ActiveState":"inactive","SubState":"dead",
               "Result":"success","MainPID":"0","ControlPID":"0","ExecMainCode":"1",
               "ExecMainStatus":"0","ExecMainStartTimestamp":"before",
               "ExecMainExitTimestamp":"after","NeedDaemonReload":"no"}
    return {"timerPolicies":{u:policy.copy() for u in foundation.TIMERS},
            "finalTimerClock":{"allThreeServicesIdle":True,
                "timers":{u:timer.copy() for u in foundation.TIMERS},
                "services":{u:service.copy() for u in foundation.SERVICES}}}


def timing_values(protected,resumed=False):
    def show(unit,keys):
        if keys == foundation.POLICY:
            return protected["timerPolicies"][unit].copy()
        if keys == foundation.TIMER_CLOCK:
            row = protected["finalTimerClock"]["timers"][unit].copy()
            if resumed:
                row.update(ActiveState="active",SubState="waiting")
            return row
        return protected["finalTimerClock"]["services"][unit].copy()
    return show


def listeners(*,clover=True,leak=False):
    endpoints = ["0.0.0.0:80","[::]:80","0.0.0.0:443","[::]:443",
                 "127.0.0.1:3000","127.0.0.1:4000","127.0.0.1:4001",
                 "127.0.0.1:5432","127.0.0.1:5555","0.0.0.0:22"]
    if clover:
        endpoints.append("0.0.0.0:20241")
    if leak:
        endpoints.append("0.0.0.0:5432")
    return "".join("LISTEN 0 128 "+endpoint+" 0.0.0.0:*\n" for endpoint in endpoints).encode()


class FoundationTests(unittest.TestCase):
    def test_commands_are_fixed_read_only(self):
        for argv in (foundation.LISTENERS, foundation.JOBS, foundation.ALL_CONTAINERS,
                     foundation._show(foundation.MCP,foundation.MCP_PROPERTIES)):
            self.assertTrue(foundation._allowed(argv))
        for argv in (("/usr/bin/systemctl","start","sanq-backup.timer"),
                     ("/usr/bin/systemctl","show","unrelated.service"),
                     (*foundation.DOCKER,"stop","a"*64)):
            self.assertFalse(foundation._allowed(argv))

    def test_paused_timing_uses_original_full_clock(self):
        p = paused_protection()
        show = timing_values(p)
        with patch.object(foundation,"_show_values",side_effect=show), patch.object(
                foundation,"_run",return_value=b""):
            foundation._timing(p,False)
        def changed(unit,keys):
            row = show(unit,keys)
            if unit == foundation.TIMERS[0] and keys == foundation.TIMER_CLOCK:
                row["LastTriggerUSec"]="changed"
            return row
        with patch.object(foundation,"_show_values",side_effect=changed), patch.object(
                foundation,"_run",return_value=b""):
            with self.assertRaisesRegex(outer.PerimeterRejected,"paused timer clock"):
                foundation._timing(p,False)

    def test_resumed_timing_requires_successful_idle_services_and_no_jobs(self):
        p = paused_protection()
        show = timing_values(p,True)
        with patch.object(foundation,"_show_values",side_effect=show), patch.object(
                foundation,"_run",return_value=b""):
            foundation._timing(p,True)
        with patch.object(foundation,"_show_values",side_effect=show), patch.object(
                foundation,"_run",return_value=b"14 sanq-backup.service start running\n"):
            with self.assertRaisesRegex(outer.PerimeterRejected,"queued"):
                foundation._timing(p,True)
        def failed(unit,keys):
            row = show(unit,keys)
            if unit == foundation.SERVICES[0]:
                row["ExecMainStatus"]="1"
            return row
        with patch.object(foundation,"_show_values",side_effect=failed), patch.object(
                foundation,"_run",return_value=b""):
            with self.assertRaisesRegex(outer.PerimeterRejected,"idle/successful"):
                foundation._timing(p,True)

    def test_timer_policy_drift_rejected_even_after_restore(self):
        p = paused_protection()
        show = timing_values(p,True)
        def changed(unit,keys):
            row = show(unit,keys)
            if keys == foundation.POLICY:
                row["Persistent"]="no"
            return row
        with patch.object(foundation,"_show_values",side_effect=changed):
            with self.assertRaisesRegex(outer.PerimeterRejected,"timer policy"):
                foundation._timing(p,True)

    def test_listener_projection_tracks_clover_and_rejects_public_database(self):
        before = foundation._listener_projection(listeners())
        after = foundation._listener_projection(listeners(clover=False))
        self.assertEqual(before["otherNonLoopbackTcpPorts"],[22,20241])
        self.assertEqual(after["otherNonLoopbackTcpPorts"],[22])
        self.assertEqual(before["expectedPorts"],after["expectedPorts"])
        with self.assertRaisesRegex(outer.PerimeterRejected,"non-loopback"):
            foundation._listener_projection(listeners(leak=True))
        with self.assertRaises(outer.PerimeterRejected):
            foundation._listener_projection(b"")

    def test_clover_listener_requires_exact_pid_cgroup_and_absence_after_stop(self):
        identity = "a"*64
        line = b'LISTEN 0 128 *:20241 *:* users:(("cloudflared",pid=200,fd=9))\n'
        with patch.object(foundation,"_run",return_value=line), patch(
                "builtins.open",return_value=io.BytesIO(
                    ("0::/system.slice/docker-"+identity+".scope\n").encode())):
            self.assertTrue(foundation._clover_listener(identity,200,True))
            with self.assertRaisesRegex(outer.PerimeterRejected,"process differs"):
                foundation._clover_listener(identity,201,True)
            with self.assertRaisesRegex(outer.PerimeterRejected,"remains"):
                foundation._clover_listener(identity,0,False)
        with patch.object(foundation,"_run",return_value=b""):
            self.assertTrue(foundation._clover_listener(identity,0,False))
            self.assertFalse(foundation._clover_listener(identity,200,True))

    def test_listener_wait_only_observes_until_ready(self):
        identity = "a"*64
        probe = SimpleNamespace(runner=Mock(return_value=outer.canonical(
            {"Id":identity,"State":{"Running":True,"Pid":201}})))
        guard = Mock()
        with patch.object(foundation,"_clover_listener",side_effect=[False,True]) as listener, patch.object(
                foundation.time,"sleep"):
            foundation.wait_clover_listener(probe,identity,guard)
            self.assertEqual(listener.call_count,2)
            self.assertEqual(probe.runner.call_count,2)
            self.assertGreaterEqual(guard.call_count,3)
        with patch.object(foundation,"_clover_listener",side_effect=outer.PerimeterRejected("wrong")):
            with self.assertRaisesRegex(outer.PerimeterRejected,"wrong"):
                foundation.wait_clover_listener(probe,identity,guard)

    def archive(self,path,entries):
        with tarfile.open(path,"w:gz") as tar:
            for name,raw in entries:
                info = tarfile.TarInfo(name)
                info.size = len(raw)
                tar.addfile(info,io.BytesIO(raw))
        path.chmod(0o600)
        raw = path.read_bytes()
        return {"bytes":len(raw),"sha256":outer.digest(raw)}

    def test_real_backup_readback_and_parity_never_extracts_files(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            path = root/"fixture.tar.gz"
            entries = [(".env",b"TEST=not-a-secret"),("docker-compose.yml",b"fixture")]
            row = self.archive(path,entries)
            hashes = {name:outer.digest(raw) for name,raw in entries}
            fd = os.open(root,os.O_RDONLY | os.O_DIRECTORY)
            try:
                got = foundation._backup_file(fd,path.name,os.getuid(),os.getgid(),row,
                     set(hashes),hashes,time.monotonic()+10,fresh=True)
                self.assertEqual(got,foundation._identity(path.lstat()))
                self.assertEqual(set(root.iterdir()),{path})
                with self.assertRaisesRegex(outer.PerimeterRejected,"configuration differs"):
                    foundation._backup_file(fd,path.name,os.getuid(),os.getgid(),row,
                         set(hashes),dict(hashes,**{".env":"0"*64}),time.monotonic()+10,fresh=True)
                with self.assertRaisesRegex(outer.PerimeterRejected,"backup bytes"):
                    foundation._backup_file(fd,path.name,os.getuid(),os.getgid(),
                         dict(row,sha256="0"*64),set(hashes),hashes,time.monotonic()+10,fresh=True)
            finally:
                os.close(fd)

    def test_duplicate_archive_member_and_stale_backup_are_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            path = root/"fixture.tar.gz"
            row = self.archive(path,[(".env",b"a"),(".env",b"a")])
            fd = os.open(root,os.O_RDONLY | os.O_DIRECTORY)
            try:
                with self.assertRaisesRegex(outer.PerimeterRejected,"duplicate"):
                    foundation._backup_file(fd,path.name,os.getuid(),os.getgid(),row,
                         {".env"},{".env":outer.digest(b"a")},time.monotonic()+10,fresh=True)
                row = self.archive(path,[(".env",b"a")])
                old = time.time()-27*3600
                os.utime(path,(old,old))
                with self.assertRaisesRegex(outer.PerimeterRejected,"backup age"):
                    foundation._backup_file(fd,path.name,os.getuid(),os.getgid(),row,
                         {".env"},{".env":outer.digest(b"a")},time.monotonic()+10,fresh=True)
                # Exit is restorative: an aged but exact original is not an
                # authorization for a new isolation, nor does it block solely on age.
                foundation._backup_file(fd,path.name,os.getuid(),os.getgid(),row,
                     {".env"},{".env":outer.digest(b"a")},time.monotonic()+10,fresh=False)
            finally:
                os.close(fd)

    def test_symlink_backup_refused(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            path = root/"fixture.gz"
            path.write_bytes(gzip.compress(b"fixture"))
            path.chmod(0o600)
            alias = root/"alias.gz"
            alias.symlink_to(path)
            fd = os.open(root,os.O_RDONLY | os.O_DIRECTORY)
            try:
                with self.assertRaises(OSError):
                    foundation._backup_file(fd,alias.name,os.getuid(),os.getgid(),
                         {"bytes":path.stat().st_size,"sha256":outer.digest(path.read_bytes())},
                         set(),{},time.monotonic()+10,fresh=True)
            finally:
                os.close(fd)

    def test_foundation_requires_restore_record_before_accepting_resumed_timers(self):
        s = scope()
        raw = outer.canonical(paused_protection())
        pins = object()
        probe = SimpleNamespace(pins=pins)
        locks = SimpleNamespace(check=lambda:True)
        stable = {"retention":"fixture"}
        active = SimpleNamespace(timers_active=True,timers_paused=False,clover_running=True)
        with patch.object(foundation,"derive_protection",return_value=SimpleNamespace(pins=pins)), patch.object(
                foundation,"read_protection",return_value=raw), patch.object(
                foundation,"_retained_runtime",return_value=(stable,{},{})), patch.object(
                foundation,"_backups",return_value={}), patch.object(
                foundation,"_timing") as timing, patch.object(foundation,"_ingress"):
            f = foundation.R3Foundation(s,raw,locks,probe,action="exit")
            with self.assertRaisesRegex(outer.PerimeterRejected,"outside exit phase"):
                f.check(active)
            timing.assert_not_called()
            self.assertTrue(f.check(active,restored=True))
            timing.assert_called_once()
            with patch.object(foundation,"_retained_runtime",return_value=({"retention":"changed"},{},{})):
                with self.assertRaisesRegex(outer.PerimeterRejected,"drift"):
                    f.check(active,restored=True)

    def test_retained_runtime_reuses_existing_read_only_installer_helpers(self):
        import install_minimal_executor as installer
        s = scope()
        kit, old = b"synthetic kit", b"synthetic old archive"
        record = {"sourceSha":s.source_sha,"currentArchiveSourceSha":"1"*40}
        runtime = {str(i):(b"synthetic",()) for i in range(16)}
        runtime.update({"docker-compose.yml":(b"compose",()),
                        "ops/backup/sanq-backup.service":(b"service",())})
        configuration = {".env":(b"TEST=value",())}
        with tempfile.TemporaryDirectory() as temp:
            fd = os.open(temp,os.O_RDONLY | os.O_DIRECTORY)
            with contextlib.ExitStack() as stack:
                def mock(name,**kwargs):
                    return stack.enter_context(patch.object(installer,name,**kwargs))
                stack.enter_context(patch.object(foundation.os,"geteuid",return_value=0))
                stack.enter_context(patch.object(foundation,"_old_grants_absent"))
                mock("_state_parent",return_value=fd)
                mock("_private_directory",side_effect=lambda parent,name:contextlib.nullcontext(parent))
                idle = mock("_idle_for_materials")
                retained = mock("_retained_contents",return_value=(kit,old,record))
                installed = mock("_installed_runtime_snapshot",return_value=(runtime,{}))
                mock("_configuration_snapshot",return_value=(configuration,{"applicationSha":"2"*40}))
                external = mock("_external_backup_snapshot",return_value={"files":{"a":1,"b":2,"c":3}})
                systemd = mock("_systemd_snapshot",return_value={"installedBackupUnits":{},"overrideDirectories":{}})
                private_session = mock("_private_session",side_effect=AssertionError("must not reacquire locks"))
                stable, actual, conf = foundation._retained_runtime(s,{"kitSha256":outer.digest(kit)})
                self.assertEqual(actual,runtime)
                self.assertEqual(conf,configuration)
                self.assertEqual(stable["runtimeHashes"]["docker-compose.yml"],outer.digest(b"compose"))
                retained.assert_called_once_with(fd,s.retention_id)
                installed.assert_called_once_with(old,record["currentArchiveSourceSha"])
                external.assert_called_once_with(runtime)
                self.assertEqual(systemd.call_args.args[0],b"service")
                self.assertEqual(idle.call_count,2)
                private_session.assert_not_called()

    def test_hard_gate_still_closes_before_any_host_check(self):
        ops = object.__new__(writer.BoundedLinuxMutations)
        with patch.object(writer,"read_protection") as read:
            with self.assertRaisesRegex(outer.PerimeterRejected,"LIVE_WRITE_NOT_AUTHORIZED"):
                ops._gate()
            read.assert_not_called()
        self.assertFalse(writer.live_mutation_enabled(None))


if __name__ == "__main__":
    unittest.main()
