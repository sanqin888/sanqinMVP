"""P6-A/P6-D preparation regressions: offline fixtures, never live host operations."""
import contextlib
import copy
import datetime as dt
import io
import json
import os
from pathlib import Path
import stat
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, call, patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import sanq_outer_field_prepare as field
import sanq_outer_launch as launch
import sanq_outer_bound_entry as entry


START = "2027-02-01T00:00:00Z"
END = "2027-02-01T04:00:00Z"
ROUND = "a"*24
PROTECTION = "b"*64
PREWINDOW = "c"*64
SNAPSHOT = "d"*64
NOW = field.utc("2027-02-01T00:10:00Z")
NEXT = "Mon 2027-02-01 04:05:00 UTC"

# Independently reviewed Git blobs at the merged P6-C source commit. A
# historical fixture, not a pin generated from the currently checked-out tree.
P6D_PINS = {
    "ops/release/install_minimal_executor.py": "a49daf2ad09cf9a2413c6c0d313bf7dbb5b8e16973931be8d7887c58de4e36fc",
    "ops/release/release_contract.py": "a50fced9b19b17d8f2963735180737892dd5e785f518baf999c7721a7276b1cb",
    "ops/release/sanq_deploy.py": "3498fe684ac0a922fb82e410754a29deb7b3c65444cfdd32cd76836ad07535a7",
    "ops/release/sanq_outer_bound_entry.py": "3b4cf8126bdf4bd49dc16d5dd0e30cce9c8ea61d72fe9de8040c63c9b3bfdd13",
    "ops/release/sanq_outer_clover_generation.py": "7c5b03688b3e452c42f4d0bc41fb427eee3b6372392e0d116b68e09967f34ccf",
    "ops/release/sanq_outer_history.py": "3e2505e601f069b2ae084566452036a0e8809945258dd36d68b55f8ebd278cc8",
    "ops/release/sanq_outer_live_authority.py": "219a98fa81c8d451230dbd9791af6c68d3f0a2bbdbd86282e958a881663e3933",
    "ops/release/sanq_outer_live_foundation.py": "f6adeb84ecc7eae60ef0db8a48f8b75041b88d657da1686e13599f5f89797508",
    "ops/release/sanq_outer_live_identity.py": "07a234526e96f242cb09c2aca17f4f7e7b72acd5afe88f386199308ce95b1bc4",
    "ops/release/sanq_outer_live_mutations.py": "71327163085bc00493ba558b3908fefd5212fcbc50ebd4c08d62dae1c201e89c",
    "ops/release/sanq_outer_live_probe.py": "8703270b02113735b4f753c25218ee0659fff80fc7c701c5a2df49ff25466292",
    "ops/release/sanq_outer_live_signatures.py": "005c10aa79aa73eb5b831920d0b2138981c70ebfb17d7deb59058b448d8dd552",
    "ops/release/sanq_outer_nginx_drain.py": "a54c2b9dd937905d743177e4b8baba04a739ec98e22f5d6433a9427c2f2375df",
    "ops/release/sanq_outer_perimeter.py": "189b3d791c0c1451df1651f4d1fab5939ac18ea8e16b766fd4b237772b73ba2d",
    "ops/release/sanq_outer_protection_binding.py": "301a386fb594b30b7caa54b36b794f3b591b53ccb2170f27624f088590e851d1",
    "ops/release/sanq_outer_public_exchange.py": "f66bdd79611afd37be3d64aaf867819b300f692fbf6de185f8be2d3b539b566f",
    "ops/release/sanq_outer_session_cli.py": "539cef3cf70fb3a8fbffff7ce7749ff537884b4d972227c97cf3e8df09e5c7ed",
    "ops/release/sanq_outer_tagged_http.py": "cfbb3444a308a25c6c0f462b6aee2d4128169d8d16e7508d15164765b21823d3",
    "ops/release/sanq_outer_timer_exit.py": "559e0e9975a05e047f807b51c6aa7ae968c3b6a79d2bab128a42238161dad537",
    "ops/runtime/build_bundle.py": "5fc9a6dacc4ee86ca4a7d87c58df8dffb333427d90d5050e95dd4d7d65767223",
    "ops/runtime/runtime_trust.py": "1ce6c7a04dc16b2bf284601ca632359f4dc2fe9765f378fbf594c40400435c30",
    "ops/runtime/versioned_release_contract.py": "988f2c4c1c158a25dadc53db1a0936f04b0e85bcaf1781c06141b9a68fea3637",
}
P6A_COMMIT = "6144cfc952039df6ee7bf33bb396645359a1c37c"
P6A_MANIFEST_SHA = "d70e003fcec1b1b93cb77b2dfc450cdf5cfd69147af52c2588819da53d7fc783"
P6A_SESSION_SHA = "cde5f29b5cbc078db158d4b909be5e2d0cf879434ee2995dbc4a758e0b2075e9"


def clock():
    return {"policies":{u:dict(field.POLICY) for u in field.TIMERS},
            "timers":{u:{"LoadState":"loaded","ActiveState":"active","SubState":"waiting",
                          "NextElapseUSecRealtime":NEXT} for u in field.TIMERS},
            "services":{u.replace(".timer",".service"):{"LoadState":"loaded","NeedDaemonReload":"no",
                         "ActiveState":"inactive","SubState":"dead","MainPID":"0","ControlPID":"0",
                         "Result":"success","ExecMainStatus":"0","ExecMainCode":"1"} for u in field.TIMERS},
            "queued":[]}


def prewindow():
    c = clock()
    checks = {k:{"pass":True} for k in field.CHECKS}
    checks["timerServiceBaseline"]["observation"] = {
        "clock":{"allThreeServicesIdle":True,"timers":c["timers"],"services":c["services"]},
        "jobsClear":True,"policies":c["policies"]}
    return {"outcome":"ROUND2_PREWINDOW_READONLY_OBSERVED","sourceSha":field.SOURCE,
            "retentionId":field.RETAIN,"kitSha256":field.KIT,"blockers":[],"checks":checks,
            "secondReadback":{k:{"pass":True} for k in field.CHECKS},
            "observedUtc":"2027-02-01T00:09:00Z",
            **{k:False for k in ("canExecute","startAuthorized","readyToInstall",
                "authorizedToMutateProduction","installationComplete","restoreProven",
                "outerIsolationPerformed","freshBackupExecutionPerformed")}}


class FieldPreparationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.uid = os.geteuid()
        self.plan = field.plan_value(ROUND,START,END)
        self.scope = field.scope_for(self.plan,PROTECTION)
        self.expected = entry._candidate_paths(self.scope)[0]
        self.protected = {"originalIngress":{"links":{"sanq-"+r+".conf":v
                                                     for r,v in self.expected.items()}}}

    def test_plan_and_budget_share_exact_exclusive_deadlines(self):
        self.assertEqual(self.plan["protectionStopUtc"],"2027-02-01T03:00:00Z")
        self.assertEqual(self.scope.window_end_utc,self.plan["protectionStopUtc"])
        self.assertEqual(self.scope.round_id,ROUND)
        self.assertFalse(self.plan["canExecute"])
        for stage,reserve in (("precheck",4560),("arm",4560),
                              ("materialize",2460),("preflight",1860)):
            cutoff = field.utc(self.plan["protectionStopUtc"])-dt.timedelta(seconds=reserve)
            with self.subTest(stage=stage):
                self.assertGreater(field.budget(self.plan,stage,now=cutoff-dt.timedelta(seconds=1)),0)
                with self.assertRaisesRegex(field.FieldRejected,"insufficient session budget"):
                    field.budget(self.plan,stage,now=cutoff)

    def test_no_replay_or_too_short_or_overlong_windows(self):
        for bad in field.CLOSED_ROUNDS:
            with self.assertRaisesRegex(field.FieldRejected,"closed"):
                field.plan_value(bad,START,END)
        for end in ("2027-02-01T02:00:00Z","2027-02-02T00:00:00Z"):
            with self.assertRaisesRegex(field.FieldRejected,"window"):
                field.plan_value(ROUND,START,end)
        with self.assertRaises(field.FieldRejected):
            field.plan_value(ROUND,START.replace("Z","+00:00"),END)
        with self.assertRaises(field.FieldRejected):
            field.budget(self.plan,"arm",now=field.utc(START)-dt.timedelta(seconds=1))

    def test_merged_source_pins_and_manifest_reject_historical_bytes(self):
        self.assertEqual(field.SOURCE_COMMIT,"d79bab797d598cc092fe870a2f43fce316d1374e")
        self.assertEqual(field.MANIFEST_SHA,"1f397d21b8c3199ad6b20caefdd24b0d47950704eda62b246365855ac57dca2e")
        self.assertEqual(set(P6D_PINS),set(launch.SOURCE_PATHS))
        current = field.canonical(P6D_PINS)
        self.assertEqual(field.reviewed_json(current,field.MANIFEST_SHA),P6D_PINS)
        old = dict(P6D_PINS)
        old["ops/release/sanq_outer_session_cli.py"] = P6A_SESSION_SHA
        historical = field.canonical(old)
        self.assertEqual(field.sha(historical),P6A_MANIFEST_SHA)
        with self.assertRaisesRegex(field.FieldRejected,"reviewed JSON digest differs"):
            field.reviewed_json(historical,field.MANIFEST_SHA)
        cfg = field.config_value(P6D_PINS,self.scope.sha256)
        self.assertEqual(cfg["sourceCommit"],field.SOURCE_COMMIT)
        self.assertEqual(cfg["sourceFiles"],P6D_PINS)
        self.assertEqual(launch.config_value(field.canonical(cfg)),cfg)
        # The R3 installation/Protection identity is NOT the entry-source commit.
        self.assertEqual(self.scope.source_sha,"f8d971c54d2d68949d5a718adbd46fd0fc063688")
        self.assertEqual(field.LAUNCH_SHA,"8faf27ad06477862f421c7b346ef7eab1a44bc18a191c428fa3aeccb11c163c1")

    def test_historical_plan_digest_refused_before_host_access(self):
        old = dict(self.plan,sourceCommit=P6A_COMMIT,sourceManifestSha256=P6A_MANIFEST_SHA)
        old_sha = field.sha(field.canonical(old))
        self.assertNotEqual(old_sha,field.sha(field.canonical(self.plan)))
        self.assertEqual(self.plan["sourceCommit"],field.SOURCE_COMMIT)
        self.assertEqual(self.plan["sourceManifestSha256"],field.MANIFEST_SHA)
        args = ["field","precheck","--round-id",ROUND,"--start-utc",START,"--end-utc",END,
                "--plan-sha256",old_sha]
        with patch.object(sys,"argv",args),patch.object(field,"run") as run, \
             contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()) as err, \
             self.assertRaises(SystemExit) as stopped:
            field.main()
        self.assertEqual(stopped.exception.code,1)
        self.assertIn("reviewed plan digest differs",err.getvalue())
        run.assert_not_called()

    def test_completed_p6a_round_is_explicitly_closed_before_host_access(self):
        closed = "1609c47875f90a284eefe447"
        self.assertIn(closed,field.CLOSED_ROUNDS)
        with self.assertRaisesRegex(field.FieldRejected,"historical round closed"):
            field.plan_value(closed,START,END)

    def test_completed_p6d_round_rejected_before_host_access(self):
        closed = "7cb5271deeb6c197cb699b9b"
        self.assertIn(closed,field.CLOSED_ROUNDS)
        with self.assertRaisesRegex(field.FieldRejected,"historical round closed"):
            field.plan_value(closed,START,END)
        # Even the exact previously approved plan must not enter host actions.
        args = ["field","precheck","--round-id",closed,
                "--start-utc","2027-01-02T03:26:26Z",
                "--end-utc","2027-01-02T07:20:00Z","--plan-sha256",
                "f6161f0ad3bec6e2b1ce502ae7fa98acfd4ed39c7c90fa37ec2887c72c9ed2a5"]
        with patch.object(sys,"argv",args),patch.object(field,"run") as run, \
             contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()) as err, \
             self.assertRaises(SystemExit) as stopped:
            field.main()
        self.assertEqual(stopped.exception.code,1)
        self.assertIn("historical round closed",err.getvalue())
        run.assert_not_called()

    def test_timer_natural_trigger_window_margin_and_idle(self):
        c = clock()
        self.assertEqual(field.active_clock(c),field.utc("2027-02-01T04:05:00Z"))
        with self.assertRaisesRegex(field.FieldRejected,"next natural Timer"):
            field.budget(self.plan,"precheck",now=NOW,trigger=field.utc("2027-02-01T04:01:59Z"))
        self.assertGreater(field.budget(self.plan,"arm",now=NOW,
                                       trigger=field.utc("2027-02-01T04:02:00Z")),0)
        for key in ("queued","policy","service","state"):
            c = clock()
            if key=="queued":
                c["queued"] = [field.TIMERS[0]]
            elif key=="policy":
                c["policies"][field.TIMERS[0]]["Persistent"] = "no"
            elif key=="service":
                c["services"][field.TIMERS[0].replace(".timer",".service")]["MainPID"] = "9"
            else:
                c["timers"][field.TIMERS[0]]["SubState"] = "running"
            with self.subTest(key=key),self.assertRaises(field.FieldRejected):
                field.active_clock(c)

    def test_arm_preserves_rclone_strict_prewindow_gate_and_freshness(self):
        p = prewindow()
        self.assertGreater(field.prewindow_budget(self.plan,p,NOW),0)
        for key in ("checks","secondReadback"):
            bad = copy.deepcopy(p); bad[key]["rclone"]["pass"] = False
            with self.assertRaisesRegex(field.FieldRejected,"prewindow check blocked"):
                field.prewindow_budget(self.plan,bad,NOW)
        with self.assertRaisesRegex(field.FieldRejected,"stale"):
            field.prewindow_budget(self.plan,p,NOW+dt.timedelta(minutes=15))
        with self.assertRaisesRegex(field.FieldRejected,"future"):
            field.prewindow_budget(self.plan,p,NOW-dt.timedelta(minutes=2))
        bad = dict(p,canExecute=True)
        with self.assertRaisesRegex(field.FieldRejected,"authority"):
            field.prewindow_budget(self.plan,bad,NOW)

    def test_canonical_original_no_normalization_or_duplicate_keys(self):
        raw = b'{"a":1}\n'
        self.assertEqual(field.reviewed_json(raw,field.sha(raw)),{"a":1})
        with self.assertRaisesRegex(field.FieldRejected,"digest differs"):
            field.reviewed_json(raw,"0"*64)
        for bad in (b'{"a": 1}\n',b'{"a":2,"a":1}\n'):
            with self.assertRaisesRegex(field.FieldRejected,"canonical"):
                field.reviewed_json(bad,field.sha(bad))

    def test_original_input_rejects_symlink_and_writable_file(self):
        f = self.root/"original"
        f.write_bytes(b"abc");f.chmod(0o600)
        self.assertEqual(field.input_bytes(f,self.uid,8,private=True),b"abc")
        link = self.root/"link";link.symlink_to(f)
        with self.assertRaises(OSError):
            field.input_bytes(link,self.uid,8)
        f.chmod(0o622)
        with self.assertRaisesRegex(field.FieldRejected,"metadata"):
            field.input_bytes(f,self.uid,8)

    def test_protection_binds_plan_and_both_independent_input_digests(self):
        p = {"kitSha256":field.KIT,"targetInputSha256":field.TARGET_INPUT,
             "windowStartUtc":START,"windowEndUtc":END,
             "protectionStopUtc":self.plan["protectionStopUtc"],"baselineEvidenceSha256":PREWINDOW,
             "snapshotEvidenceSha256":SNAPSHOT,"dbRemoteReadbackPolicy":"deferred",
             "dbRemoteReadbackStatus":"DEFERRED_BY_OPERATOR"}
        raw = field.canonical(p)
        s = field.scope_for(self.plan,field.sha(raw))
        with patch("sanq_outer_protection_binding.derive_protection",
                   return_value=SimpleNamespace(db_readback_deferred=True)) as derive:
            field.protection_value(self.plan,s,raw,PREWINDOW,SNAPSHOT)
            derive.assert_called_once_with(s,raw)
            for key,val in (("windowEndUtc",START),("baselineEvidenceSha256","0"*64),
                            ("snapshotEvidenceSha256","0"*64),("dbRemoteReadbackPolicy","required")):
                bad = field.canonical(dict(p,**{key:val}))
                with self.subTest(key=key),self.assertRaisesRegex(field.FieldRejected,"identity differs"):
                    field.protection_value(self.plan,field.scope_for(self.plan,field.sha(bad)),
                                           bad,PREWINDOW,SNAPSHOT)
            self.assertEqual(derive.call_count,1)

    def test_archive_is_reference_only_and_exact_candidate_digests(self):
        t = field.Trusted.__new__(field.Trusted)
        t.root,t.uid,t.read,t.directory = self.root/"entry",self.uid,launch.private_file,launch.directory
        t.ns = {"config_value":launch.config_value}
        archive = t.root.with_name(t.root.name+field.OLD_ARCHIVE_SUFFIX)
        archive.mkdir(mode=0o700);(archive/"round").mkdir(mode=0o700)
        candidates = {"api":b"api","web":b"web"}
        pins = {k:field.sha(v) for k,v in candidates.items()}
        oldscope = b"historic scope"
        cfg = field.config_value({p:"1"*64 for p in launch.SOURCE_PATHS},field.sha(oldscope))
        cfg["candidateSha256"] = pins
        oldcfg = field.canonical(cfg)
        for path,raw in ((archive/"config.json",oldcfg),(archive/"round/scope.json",oldscope),
                         *((archive/"round"/("candidate-"+r+".conf"),v) for r,v in candidates.items())):
            path.write_bytes(raw);path.chmod(0o600)
        with patch.multiple(field,OLD_CONFIG=field.sha(oldcfg),OLD_SCOPE=field.sha(oldscope),
                            CANDIDATE_SHA=pins):
            self.assertEqual(t.reference(),candidates)
            (archive/"round/candidate-web.conf").write_bytes(b"changed")
            with self.assertRaisesRegex(field.FieldRejected,"candidate bytes differ"):
                t.reference()

    def test_scope_and_config_exact_same_on_both_hosts(self):
        raw = b"evidence"
        candidates = {"api":b"api","web":b"web"}
        mac = field.material_bytes(self.scope,candidates,raw,False)
        vm = field.material_bytes(self.scope,candidates,raw,True)
        self.assertEqual(set(mac)-set(vm),{"protection.json"})
        self.assertEqual({k:mac[k] for k in vm},vm)
        self.assertEqual(field.sha(vm["scope.json"]),self.scope.sha256)
        pins = {p:"1"*64 for p in launch.SOURCE_PATHS}
        cfg = field.config_value(pins,self.scope.sha256)
        self.assertEqual(launch.config_value(field.canonical(cfg)),cfg)

    def test_create_only_config_published_last_and_no_overwrite(self):
        files = field.material_bytes(self.scope,{"api":b"api","web":b"web"},b"proof",True)
        cfg = b"config"
        published = []
        original = field._write_new
        def tracked(path,raw,read,uid):
            published.append(path.name)
            if path.name!="config.json":
                self.assertFalse((self.root/"config.json").exists())
            original(path,raw,read,uid)
        with patch.object(field,"_write_new",side_effect=tracked):
            field.write_materials(self.root,self.uid,launch.private_file,launch.directory,files,cfg)
        self.assertEqual(published[-1],"config.json")
        with self.assertRaisesRegex(field.FieldRejected,"already exists"):
            field.write_materials(self.root,self.uid,launch.private_file,launch.directory,files,b"new")
        self.assertEqual((self.root/"config.json").read_bytes(),cfg)

    def test_partial_material_is_preserved_without_publishing_config(self):
        files = field.material_bytes(self.scope,{"api":b"a","web":b"w"},b"proof",True)
        original = field._write_new
        def fail(path,raw,read,uid):
            if path.name=="candidate-web.conf":
                raise OSError("synthetic short write")
            original(path,raw,read,uid)
        with patch.object(field,"_write_new",side_effect=fail),self.assertRaises(OSError):
            field.write_materials(self.root,self.uid,launch.private_file,launch.directory,files,b"cfg")
        self.assertFalse((self.root/"config.json").exists())
        self.assertTrue((self.root/"round/scope.json").exists())

    def observation(self,**kw):
        value = dict(links=self.expected,effective_sha256=self.scope.original_effective_sha256,
                     candidate_hashes={},clover_running=True,original_writers_healthy=True,
                     no_formal_installation=True,timers_paused=True,timers_active=False)
        value.update(kw)
        return SimpleNamespace(**value)

    def test_historical_vhost_names_are_mapped_to_actual_live_roles(self):
        field.check_perimeter(self.observation(),self.scope,self.protected,self.expected)
        wrong = self.observation(links=self.protected["originalIngress"]["links"])
        with self.assertRaisesRegex(field.FieldRejected,"original Nginx links"):
            field.check_perimeter(wrong,self.scope,self.protected,self.expected)
        for key,val in (("candidate_hashes",{"unexpected":"x"}),("clover_running",False),
                        ("original_writers_healthy",False),("effective_sha256","wrong"),
                        ("no_formal_installation",False)):
            with self.subTest(key=key),self.assertRaises(field.FieldRejected):
                field.check_perimeter(self.observation(**{key:val}),self.scope,
                                      self.protected,self.expected)

    def test_recovery_only_announces_ready_after_paused_perimeter_and_clock(self):
        before = self.observation()
        after = self.observation(timers_active=True,timers_paused=False)
        probe,foundation,timer,guard = Mock(),Mock(),Mock(),Mock()
        probe.inspect.side_effect = [before,after]
        timer.paused_original.return_value = "paused"
        timer.wait_catch_up.return_value = {"beforeSha256":"paused","afterSha256":"after",
             "canExecute":False,"restoreProven":False,"stableIdle":True,
             "observations":{u:"NO_NEW_TRIGGER_OBSERVED" for u in field.TIMERS}}
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            result = field.recovery_observation(self.scope,self.protected,self.expected,
                                                probe,foundation,timer,guard)
        self.assertIn("TIMER_RESTORE_READY",stdout.getvalue())
        self.assertEqual(foundation.check.call_args_list,[call(before),call(after,restored=True)])
        self.assertFalse(result["restoreProven"])
        self.assertFalse(result["canExecute"])
        self.assertEqual(timer.wait_catch_up.call_count,1)
        # No prompt when original probe already sees active Timers.
        probe.inspect.side_effect = None;probe.inspect.return_value = after
        timer.reset_mock()
        with contextlib.redirect_stdout(io.StringIO()) as out,self.assertRaisesRegex(field.FieldRejected,"paused"):
            field.recovery_observation(self.scope,self.protected,self.expected,
                                       probe,foundation,timer,guard)
        self.assertNotIn("TIMER_RESTORE_READY",out.getvalue())
        timer.wait_catch_up.assert_not_called()
        probe.inspect.return_value = before
        timer.paused_original.side_effect = field.FieldRejected("clock drift")
        with contextlib.redirect_stdout(io.StringIO()) as out,self.assertRaisesRegex(field.FieldRejected,"clock drift"):
            field.recovery_observation(self.scope,self.protected,self.expected,
                                       probe,foundation,timer,guard)
        self.assertNotIn("TIMER_RESTORE_READY",out.getvalue())
        timer.wait_catch_up.assert_not_called()

    def test_independent_recover_uses_original_even_after_window_expires(self):
        t = Mock()
        args = SimpleNamespace(command="recover",protection_sha256=PROTECTION,
                               prewindow_sha256=PREWINDOW,snapshot_sha256=SNAPSHOT,
                               protection_file=None)
        with patch.object(field,"host",return_value=(self.root,0,True)), \
             patch.object(field,"Trusted",return_value=t), \
             patch.object(field,"protection_input",return_value=b"proof"), \
             patch.object(field,"protection_value",return_value=(self.protected,"pins")), \
             patch.object(field,"now_utc",return_value=field.utc(END)+dt.timedelta(hours=1)), \
             patch.object(field,"recover") as recovery, \
             patch.object(field,"budget") as budget,contextlib.redirect_stdout(io.StringIO()):
            field.run(args,self.plan)
            budget.assert_not_called()
            recovery.assert_called_once_with(t,self.scope,self.protected,"pins",b"proof")
            t.reference.assert_not_called()
            t.trust.assert_not_called()

    def test_partial_vm_entry_metadata_can_be_observed_never_loaded(self):
        def info(mode):
            return SimpleNamespace(st_dev=1,st_ino=2,st_mode=mode,st_uid=0,st_gid=0,
                                   st_nlink=1,st_size=0,st_mtime_ns=1,st_ctime_ns=1)
        root = Path("/synthetic-entry")
        def read_stat(path):
            if path==root/"round":
                return info(stat.S_IFDIR|0o700)
            if path==root/"round/scope.json":
                return info(stat.S_IFREG|0o600)
            raise FileNotFoundError
        with patch.object(Path,"lstat",read_stat),patch.object(field.os,"listdir",return_value=["scope.json"]):
            result = field.material_stamps(root,0)
            self.assertIsNone(result["config.json"])
            self.assertIn("scope.json",result)
        with patch.object(Path,"lstat",read_stat),patch.object(field.os,"listdir",return_value=["unknown"]):
            with self.assertRaisesRegex(field.FieldRejected,"unknown VM round member"):
                field.material_stamps(root,0)

    def test_mac_attempt_marker_create_only(self):
        (self.root/"receipts").mkdir(mode=0o700)
        field.marker(self.root,self.uid,launch.private_file,self.scope,"a"*64)
        leaf = next((self.root/"receipts").iterdir())
        self.assertFalse(json.loads(leaf.read_bytes())["canExecute"])
        with self.assertRaises(FileExistsError):
            field.marker(self.root,self.uid,launch.private_file,self.scope,"b"*64)

    def test_only_fixed_preflight_exec_after_peer_binding_and_budget(self):
        t = Mock()
        t.pins = {p:"1"*64 for p in launch.SOURCE_PATHS}
        t.reference.return_value = {"api":b"a","web":b"w"}
        t.ns = {"config_value":launch.config_value}
        cfg_sha = field.sha(field.canonical(field.config_value(t.pins,self.scope.sha256)))
        args = SimpleNamespace(command="preflight",protection_sha256=PROTECTION,
                               prewindow_sha256=PREWINDOW,snapshot_sha256=SNAPSHOT,
                               protection_file=None,peer_config_sha256=cfg_sha)
        with patch.object(field,"host",return_value=(self.root,self.uid,False)), \
             patch.object(field,"Trusted",return_value=t), \
             patch.object(field,"protection_input",return_value=b"proof"), \
             patch.object(field,"protection_value",return_value=({"observedUtc":START},None)), \
             patch.object(field,"verify_materials"),patch.object(field,"marker") as mark, \
             patch.object(field,"now_utc",return_value=NOW),patch.object(field.os,"execv") as execute, \
             patch.object(field.sys,"stdin",Mock(isatty=Mock(return_value=True))), \
             patch.object(field.sys,"stderr",Mock(isatty=Mock(return_value=True))), \
             contextlib.redirect_stdout(io.StringIO()):
            field.run(args,self.plan)
            mark.assert_called_once()
            execute.assert_called_once_with(str(field.MAC_PYTHON),[str(field.MAC_PYTHON),
                  "-I","-S","-B",str(self.root/"sanq_outer_launch.py"),"mac","preflight"])
            mark.reset_mock();execute.reset_mock()
            args.peer_config_sha256 = "0"*64
            with self.assertRaisesRegex(field.FieldRejected,"VM readback"):
                field.run(args,self.plan)
            mark.assert_not_called();execute.assert_not_called()
            args.peer_config_sha256 = cfg_sha
            with patch.object(field.sys.stdin,"isatty",return_value=False):
                with self.assertRaisesRegex(field.FieldRejected,"operator terminal"):
                    field.run(args,self.plan)
            mark.assert_not_called();execute.assert_not_called()


if __name__=="__main__":
    unittest.main()
