#!/usr/bin/env python3
"""P6-D field preparation only (P6-A workflow, new reviewed source pins).
Separately reviewed, NOT a launcher/Kit member.

The operator must verify this file's exact SHA independently before execution.
No Protection, AWS, backup, isolation, install, service or Timer writer here.
The only forward session invoked is the unchanged, fixed Mac preflight launcher.
"""
import argparse
import contextlib
import dataclasses
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import pwd
import re
import stat
import sys
import time


SOURCE_COMMIT = "d79bab797d598cc092fe870a2f43fce316d1374e"
MANIFEST_SHA = "1f397d21b8c3199ad6b20caefdd24b0d47950704eda62b246365855ac57dca2e"
LAUNCH_SHA = "8faf27ad06477862f421c7b346ef7eab1a44bc18a191c428fa3aeccb11c163c1"
OP_TRUST = "aa764b09b5f47b4f100b199c84cefe7273cc9f8983e13c37b9f41d5c52419971"
VM_TRUST = "e075dd53175cb072dd1f0eb9db818398e49ff38a8219ea20d28bb2305e908d07"
HOST_KEY = "9c0e353a0419ab81c34f630e1e367d99a4daeca247a7baae81ee261f64dfb522"
TARGET_HOST = "52.60.180.44"
SOURCE = "f8d971c54d2d68949d5a718adbd46fd0fc063688"
RETAIN = "2e484d71d00dda823684984475e7df38dcd0877d73ed77b4236db0292adac12e"
KIT = "25fc89d6861691cb11e6e73d80b597e304e2ed81991ed5f6927223f02b8db8a1"
TARGET_INPUT = "0a45ff8a702f57f607fa38915ad6dcdb0f9f28404dd4b2f72049c3bbb12d4537"
ORIGINAL_EFFECTIVE = "2fbddabdd452e3eb4f902eeefa20fbe5f1db0ec659d869dffc05a11041157d6c"
MAINT_EFFECTIVE = "0fc18046536345d0a2258149b388712e9f1941a2382a817429bdea1d78e532e9"
CLOVER_ID = "b8bd09a139b21e5ae324640b17128918457610b0869ead227e2484d24e1c1d42"
OLD_ARCHIVE_SUFFIX = ".archive-3dd3d332-b3ed3797"
OLD_CONFIG = "bb5b7ae405ae098b06f9111f32717787337129bc4dad6e95fd610f59b0f20ec3"
OLD_SCOPE = "02f1ea94f45c667800b12098856ff09838aa96f6e4c5a8b0b4e2d730c5f87f4e"
CANDIDATE_SHA = {"api":"f6f9931cf1ffe47f18d337c6cfe61c4b2ca4d03593446fe2c13a8ed606f70805",
                 "web":"c307da4fd4edc987c94b3fa602e63425f8b78720ba78f78021e9499e11be765f"}
CLOSED_ROUNDS = {"b3ed3797f1e6c933aa3d0a67", "b2a0675277bfa9b7dfff7ac9",
                 "59c5a0f2bb6d27cba8b1adce", "1609c47875f90a284eefe447",
                 "7cb5271deeb6c197cb699b9b"}
MAC_PYTHON = Path("/Library/Frameworks/Python.framework/Versions/3.14/bin/python3.14")
VM_PYTHON = Path("/usr/bin/python3")
VM_ROOT = Path("/opt/sanq/perimeter-entry")
TIMERS = ("sanq-backup.timer", "apt-daily.timer", "apt-daily-upgrade.timer")
POLICY = {"LoadState":"loaded", "NeedDaemonReload":"no", "Persistent":"yes", "UnitFileState":"enabled"}
CHECKS = {"gates","docker","currentContainerGenerations","timerServiceBaseline",
          "backupServiceDefinition","rclone","originalIngress","sudoOriginalBaseline",
          "latestLocalBackup","allowlistedEffectiveSettings","loopbackReadiness"}
PROTECTION_SECONDS = 2100  # existing R3 pre-change budget, not a measured duration
MATERIAL_SECONDS = 600     # conservative additional allowance incl. both terminals
SESSION_SECONDS = 1800     # original launcher hard cap
SESSION_MARGIN_SECONDS = 60  # handoff/exec allowance; not permission to extend cap
RECOVERY_SECONDS = 3600    # original Protection reserve, not an exit authorization
CATCH_UP_SECONDS = 300
TIMER_MARGIN_SECONDS = 120
PREWINDOW_MAX_AGE = 900
MAX_EVIDENCE = 2*1024*1024


class FieldRejected(RuntimeError):
    pass


def need(ok, reason):
    if not ok:
        raise FieldRejected(reason)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
                       allow_nan=False)+"\n").encode("ascii")


def digest_arg(value, size=64):
    need(type(value) is str and re.fullmatch(r"[0-9a-f]{"+str(size)+r"}", value),
         "invalid reviewed digest/identity")
    return value


def utc(value):
    need(type(value) is str and re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", value),
         "use whole-second UTC Z time")
    return dt.datetime.fromisoformat(value[:-1]+"+00:00")


def z(value):
    return value.isoformat(timespec="seconds").replace("+00:00","Z")


def now_utc():
    return dt.datetime.now(dt.timezone.utc)


def plan_value(round_id, start, end):
    digest_arg(round_id,24)
    need(round_id not in CLOSED_ROUNDS, "historical round closed")
    a,b = utc(start),utc(end)
    stop = b-dt.timedelta(seconds=RECOVERY_SECONDS)
    need(a+dt.timedelta(seconds=PROTECTION_SECONDS+MATERIAL_SECONDS+SESSION_SECONDS+SESSION_MARGIN_SECONDS) < stop
         and stop-a <= dt.timedelta(hours=8), "window cannot hold complete preparation/session/recovery budgets")
    return {"kind":"sanq-r4-p6a-field-plan-v1","roundId":round_id,"windowStartUtc":start,
            "windowEndUtc":end,"protectionStopUtc":z(stop),"sourceCommit":SOURCE_COMMIT,
            "sourceManifestSha256":MANIFEST_SHA,"dbRemoteReadbackPolicy":"deferred",
            "canExecute":False,"restoreProven":False}


def budget(plan, stage, *, now, trigger=None):
    start,stop,end = map(utc,(plan["windowStartUtc"],plan["protectionStopUtc"],plan["windowEndUtc"]))
    reserves = {"precheck":PROTECTION_SECONDS+MATERIAL_SECONDS+SESSION_SECONDS+SESSION_MARGIN_SECONDS,
                "arm":PROTECTION_SECONDS+MATERIAL_SECONDS+SESSION_SECONDS+SESSION_MARGIN_SECONDS,
                "materialize":MATERIAL_SECONDS+SESSION_SECONDS+SESSION_MARGIN_SECONDS,
                "preflight":SESSION_SECONDS+SESSION_MARGIN_SECONDS}
    need(stage in reserves and (stage=="precheck" or start<=now)
         and now+dt.timedelta(seconds=reserves[stage])<stop,
         "insufficient session budget; no Protection/material/preflight action")
    if trigger is not None:
        need(end+dt.timedelta(seconds=TIMER_MARGIN_SECONDS)<=trigger,
             "window conflicts with next natural Timer; no Protection action")
    return int((stop-now).total_seconds())


def _timer_time(value):
    m = re.fullmatch(r"(Mon|Tue|Wed|Thu|Fri|Sat|Sun) (\d{4}-\d\d-\d\d) (\d\d:\d\d:\d\d) UTC",value)
    need(m is not None,"unrecognized natural Timer clock")
    out = utc(m[2]+"T"+m[3]+"Z")
    need(m[1]==("Mon","Tue","Wed","Thu","Fri","Sat","Sun")[out.weekday()],
         "Timer weekday differs")
    return out


def active_clock(clock):
    units = set(TIMERS)
    services = {u.replace(".timer",".service") for u in units}
    need(set(clock["policies"])==set(clock["timers"])==units
         and set(clock["services"])==services and clock["queued"]==[],
         "Timer inventory/jobs differ")
    for u in units:
        t,s = clock["timers"][u],clock["services"][u.replace(".timer",".service")]
        need(clock["policies"][u]==POLICY and t["LoadState"]=="loaded"
             and (t["ActiveState"],t["SubState"])==("active","waiting"),
             "Timer policy or active state differs")
        need(all(s[k]==v for k,v in {"LoadState":"loaded","NeedDaemonReload":"no",
             "ActiveState":"inactive","SubState":"dead","MainPID":"0","ControlPID":"0",
             "Result":"success","ExecMainStatus":"0","ExecMainCode":"1"}.items()),
             "Timer service not idle/successful")
    return min(_timer_time(t["NextElapseUSecRealtime"]) for t in clock["timers"].values())


def prewindow_budget(plan, report, now):
    need(report["outcome"]=="ROUND2_PREWINDOW_READONLY_OBSERVED"
         and (report["sourceSha"],report["retentionId"],report["kitSha256"])==(SOURCE,RETAIN,KIT)
         and report["blockers"]==[] and set(report["checks"])==set(report["secondReadback"])==CHECKS,
         "wrong/incomplete prewindow")
    need(all(report["checks"][k]["pass"] is report["secondReadback"][k]["pass"] is True
             for k in CHECKS), "prewindow check blocked")
    need(all(report[k] is False for k in ("canExecute","startAuthorized","readyToInstall",
         "authorizedToMutateProduction","installationComplete","restoreProven",
         "outerIsolationPerformed","freshBackupExecutionPerformed")), "unexpected prewindow authority")
    obs = utc(report["observedUtc"])
    need(dt.timedelta(0)<=now-obs<=dt.timedelta(seconds=PREWINDOW_MAX_AGE),
         "prewindow stale or in future")
    t = report["checks"]["timerServiceBaseline"]["observation"]
    need(t["clock"]["allThreeServicesIdle"] is True and t["jobsClear"] is True,"Timer baseline not idle")
    trigger = active_clock(dict(policies=t["policies"],timers=t["clock"]["timers"],
                               services=t["clock"]["services"],queued=[]))
    return budget(plan,"arm",now=now,trigger=trigger)


def _stamp(s):
    return (s.st_dev,s.st_ino,s.st_mode,s.st_uid,s.st_gid,s.st_nlink,s.st_size,s.st_mtime_ns,s.st_ctime_ns)


def input_bytes(path, uid, maximum, *, private=False):
    fd = os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC)
    try:
        s = os.fstat(fd)
        need(stat.S_ISREG(s.st_mode) and s.st_uid==uid and (uid!=0 or s.st_gid==0)
             and s.st_nlink==1 and not s.st_mode&0o022 and 0<s.st_size<=maximum
             and (not private or stat.S_IMODE(s.st_mode) in (0o400,0o600)), "untrusted input metadata")
        with os.fdopen(os.dup(fd),"rb") as f:
            raw = f.read(maximum+1)
        need(len(raw)==s.st_size and _stamp(s)==_stamp(os.fstat(fd))==_stamp(path.lstat()),
             "input changed during read")
        return raw
    finally:
        os.close(fd)


def reviewed_json(raw, digest):
    need(sha(raw)==digest_arg(digest), "reviewed JSON digest differs")
    p = json.loads(raw)
    need(type(p) is dict and canonical(p)==raw,"reviewed JSON is not canonical")
    return p


def host():
    uid = os.geteuid()
    vm = sys.platform=="linux" and uid==os.getegid()==0
    mac = sys.platform=="darwin" and uid!=0
    need(vm or mac,"unsupported host")
    expected = VM_PYTHON if vm else MAC_PYTHON
    need(os.path.samefile(sys.executable,expected)
         and (sys.version_info[:2]==(3,10) if vm else sys.version_info[:3]==(3,14,10))
         and sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode,
         "use the fixed reviewed CPython -I -S -B")
    root = VM_ROOT if vm else Path(pwd.getpwuid(uid).pw_dir)/".sanq-perimeter-entry"
    return root,uid,vm


class Trusted:
    """Reuse captured exact source bytes; this file is not a new source member."""
    def __init__(self,root,uid,vm):
        self.root,self.uid,self.vm = root,uid,vm
        launch = root/"sanq_outer_launch.py"
        self.launch = input_bytes(launch,uid,128*1024,private=True)
        need(sha(self.launch)==LAUNCH_SHA,"reviewed launcher differs")
        ns = {"__name__":"r4_field_loader"}
        exec(compile(self.launch,str(launch),"exec"),ns)
        self.ns = ns
        self.read,self.directory = ns["private_file"],ns["directory"]
        for p in ((Path("/"),Path("/opt"),Path("/opt/sanq")) if vm else (root.parent,)):
            self.directory(p,uid,private=False)
        self.directory(root,uid)
        need(ns["MAX_SESSION"]==SESSION_SECONDS,"launcher session budget differs")
        self.manifest = self.read(root/"source-manifest.json",uid,65536)
        self.pins = reviewed_json(self.manifest,MANIFEST_SHA)
        need(len(self.pins)==22,"reviewed source inventory differs")
        self.loader = ns["SourceLoader"](root/"source",uid,self.pins)
        need(not set(self.loader.sources).intersection(sys.modules),"source module preloaded")
        sys.meta_path.insert(0,self.loader)
        self.check()

    def check(self):
        import sanq_outer_live_mutations as writer
        need(writer.LIVE_MUTATION_ENABLED is False,"live mutation gate differs")
        need(self.read(self.root/"sanq_outer_launch.py",self.uid,128*1024)==self.launch
             and self.read(self.root/"source-manifest.json",self.uid,65536)==self.manifest,
             "source launcher/manifest changed")
        self.loader.check()

    def downloads(self,name,digest):
        need(not self.vm and type(name) is str and
             re.fullmatch(r"[A-Za-z0-9_-]{1,100}\.json",name),"fixed Mac Downloads JSON basename required")
        folder = self.root.parent/"Downloads"
        self.directory(folder,self.uid,private=False)
        raw = input_bytes(folder/name,self.uid,MAX_EVIDENCE)
        reviewed_json(raw,digest)
        return raw

    def receipts_empty(self):
        self.directory(self.root/"receipts",self.uid)
        need(not list((self.root/"receipts").iterdir()),"entry receipts already exist; no retry")

    def blank(self):
        self.receipts_empty()
        need(not os.path.lexists(self.root/"round") and not os.path.lexists(self.root/"config.json"),
             "entry materials already exist; preserve")

    def reference(self):
        archive = self.root.with_name(self.root.name+OLD_ARCHIVE_SUFFIX)
        self.directory(archive,self.uid); self.directory(archive/"round",self.uid)
        old = self.read(archive/"config.json",self.uid,65536)
        need(sha(old)==OLD_CONFIG,"archived config digest differs")
        oldcfg = self.ns["config_value"](old)
        need(oldcfg["candidateSha256"]==CANDIDATE_SHA and oldcfg["scopeSha256"]==OLD_SCOPE
             and all(oldcfg[k]==v for k,v in trust_fields().items()),"archived config differs")
        oldscope = self.read(archive/"round/scope.json",self.uid,8192)
        need(sha(oldscope)==OLD_SCOPE,"archived scope differs")
        candidates = {r:self.read(archive/"round"/("candidate-"+r+".conf"),self.uid,128*1024)
                      for r in CANDIDATE_SHA}
        need({r:sha(v) for r,v in candidates.items()}==CANDIDATE_SHA,"archived candidate bytes differ")
        return candidates

    def trust(self,plan):
        import sanq_outer_session_cli as cli
        cfg = trust_fields()  # no scope/config is fabricated during prewindow
        _,signer = cli.trust(self.root,cfg,self.read,vm=self.vm)
        signer(canonical({"kind":"sanq-r4-p6a-local-signing-check-v1",
                          "planSha256":sha(canonical(plan)),"canExecute":False}))
        if not self.vm:
            import sanq_deploy as transport
            with transport._profile() as target:
                cli._same_host_key(target["fingerprint"],cfg)
                need(target["host"]==TARGET_HOST,"fixed SSH target differs")
                with transport._agent_identity(target,transport._environment(target["home"])) as identity:
                    need(identity is not None,"fixed encrypted SSH agent identity unavailable")
        self.check()


def trust_fields():
    return {"sshHostKeySha256":HOST_KEY,"targetHost":TARGET_HOST,
            "operatorAllowedSignersSha256":OP_TRUST,"vmAllowedSignersSha256":VM_TRUST}


def config_value(pins,scope_sha):
    return {"kind":"sanq-r4-perimeter-entry-v1","sourceCommit":SOURCE_COMMIT,"sourceFiles":pins,
            "scopeSha256":scope_sha,"candidateSha256":dict(CANDIDATE_SHA),**trust_fields()}


def scope_for(plan,protection_sha):
    from sanq_outer_perimeter import Scope
    return Scope(SOURCE,RETAIN,plan["roundId"],digest_arg(protection_sha),ORIGINAL_EFFECTIVE,
                 MAINT_EFFECTIVE,CLOVER_ID,plan["windowStartUtc"],plan["protectionStopUtc"])


def protection_value(plan,scope,raw,prewindow_sha,snapshot_sha):
    from sanq_outer_protection_binding import derive_protection
    p = reviewed_json(raw,scope.protection_sha256)
    need((p["kitSha256"],p["targetInputSha256"],p["windowStartUtc"],p["windowEndUtc"],
          p["protectionStopUtc"],p["baselineEvidenceSha256"],p["snapshotEvidenceSha256"],
          p["dbRemoteReadbackPolicy"],p["dbRemoteReadbackStatus"]) ==
         (KIT,TARGET_INPUT,plan["windowStartUtc"],plan["windowEndUtc"],plan["protectionStopUtc"],
          digest_arg(prewindow_sha),digest_arg(snapshot_sha),"deferred","DEFERRED_BY_OPERATOR"),
         "Protection plan/evidence identity differs")
    original = derive_protection(scope,raw)
    need(original.db_readback_deferred is True,"DB policy differs")
    return p,original


def _write_new(path,raw,read,uid):
    fd = os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_CLOEXEC,0o600)
    with os.fdopen(fd,"wb") as f:
        f.write(raw); f.flush(); os.fsync(f.fileno())
    need(read(path,uid,MAX_EVIDENCE)==raw,"private material readback differs")


def material_bytes(scope,candidates,protection,vm):
    result = {"scope.json":canonical(dataclasses.asdict(scope)),
              **{"candidate-"+r+".conf":v for r,v in candidates.items()}}
    if not vm:
        result["protection.json"] = protection
    return result


def verify_materials(root,uid,read,directory,files,cfg):
    rd = root/"round"
    directory(rd,uid)
    need(set(os.listdir(rd))==set(files),"round inventory differs")
    need(all(read(rd/name,uid,MAX_EVIDENCE)==raw for name,raw in files.items())
         and read(root/"config.json",uid,65536)==cfg,"round/config bytes differ")


def write_materials(root,uid,read,directory,files,cfg):
    # Create-only; config is published last. Never clean up a partial attempt.
    need(not os.path.lexists(root/"round") and not os.path.lexists(root/"config.json"),
         "round/config already exists")
    rd = root/"round"
    rd.mkdir(mode=0o700)
    directory(rd,uid)
    for name,raw in files.items():
        _write_new(rd/name,raw,read,uid)
    _write_new(root/"config.json",cfg,read,uid)
    verify_materials(root,uid,read,directory,files,cfg)


def marker(root,uid,read,scope,cfg_sha):
    return _write_new(root/"receipts"/("preflight-attempt-"+scope.round_id+".json"),
                      canonical({"kind":"sanq-r4-field-preflight-attempt-v1",
                      "scopeSha256":scope.sha256,"configSha256":cfg_sha,
                      "canExecute":False}),read,uid)


def check_perimeter(observed,scope,protected,expected):
    need(expected=={r:protected["originalIngress"]["links"]["sanq-"+r+".conf"] for r in ("api","web")},
         "Protection link binding differs")
    need(observed.links==expected,"original Nginx links differ")
    need(observed.effective_sha256==scope.original_effective_sha256,"original effective config differs")
    need(not observed.candidate_hashes,"unexpected live candidate")
    need(observed.clover_running is True,"original Clover not running")
    need(observed.original_writers_healthy is True,"original writer unhealthy")
    need(observed.no_formal_installation is True,"unexpected formal installation")


def recovery_observation(scope,protected,expected,probe,foundation,timer,guard):
    before_obs = probe.inspect()
    check_perimeter(before_obs,scope,protected,expected)
    need(before_obs.timers_paused is True,"expected paused Timers; do not start")
    foundation.check(before_obs)
    before = timer.snapshot()
    before_sha = timer.paused_original(protected,before)
    guard()
    print("ORIGINAL_PERIMETER_BEFORE_PASS",flush=True)
    print("PAUSED_CLOCK_SHA256",before_sha,flush=True)
    print("TIMER_RESTORE_READY",flush=True)
    print("Start the three timers ONCE in the second VM terminal.",flush=True)
    result = timer.wait_catch_up(before,time.monotonic()+CATCH_UP_SECONDS,guard)
    after_obs = probe.inspect()
    check_perimeter(after_obs,scope,protected,expected)
    need(after_obs.timers_active is True,"Timers not active/waiting")
    foundation.check(after_obs,restored=True)
    guard()
    need(result["canExecute"] is result["restoreProven"] is False and result["stableIdle"] is True
         and result["beforeSha256"]==before_sha and set(result["observations"])==set(TIMERS)
         and all(v in ("NO_NEW_TRIGGER_OBSERVED","CATCH_UP_EXECUTION_OBSERVED")
                 for v in result["observations"].values()),"unexpected recovery result")
    return result


def material_stamps(root,uid):
    # A failed material publication must not make independent Timer recovery
    # depend on config.json. Preserve (do not load or repair) any partial files.
    result = {}
    for leaf in ("config.json","round"):
        path = root/leaf
        try:
            info = path.lstat()
        except FileNotFoundError:
            result[leaf] = None
            continue
        need(info.st_uid==uid and info.st_gid==0,"untrusted entry material owner")
        result[leaf] = _stamp(info)
        if leaf=="round":
            need(stat.S_ISDIR(info.st_mode) and stat.S_IMODE(info.st_mode)==0o700,"untrusted round directory")
            names = set(os.listdir(path))
            need(names<={"scope.json","candidate-api.conf","candidate-web.conf"},"unknown VM round member")
            for name in names:
                s = (path/name).lstat()
                need(stat.S_ISREG(s.st_mode) and s.st_uid==uid and s.st_gid==0
                     and s.st_nlink==1 and stat.S_IMODE(s.st_mode) in (0o400,0o600),
                     "untrusted VM round original")
                result[name] = _stamp(s)
        else:
            need(stat.S_ISREG(info.st_mode) and info.st_nlink==1
                 and stat.S_IMODE(info.st_mode) in (0o400,0o600),"untrusted config original")
    return result


def recover(t,scope,p,original,raw):
    from sanq_outer_live_probe import LiveReadOnlyProbe
    from sanq_outer_live_foundation import R3Foundation
    from sanq_outer_history import R3History
    from sanq_outer_bound_entry import _candidate_paths
    from sanq_outer_protection_binding import read_protection
    import sanq_outer_live_mutations as writer
    import sanq_outer_timer_exit as timer
    t.receipts_empty()
    saved = material_stamps(t.root,t.uid)
    probe = LiveReadOnlyProbe(scope,original.pins)
    with writer.OriginalLockLease() as locks:
        def guard():
            need(locks.check() is True and read_protection(scope)==raw,"original locks/Protection changed")
            t.receipts_empty()
            need(material_stamps(t.root,t.uid)==saved,"entry materials changed during recovery")
            t.check()
        guard()
        print("ORIGINAL_LOCKS_PASS",flush=True)
        # 'exit' is the read-only foundation's resumed-state observation mode.
        # No signed exit, grant, write adapter or formal install is invoked.
        foundation = R3Foundation(scope,raw,locks,probe,action="exit",history=R3History())
        print("FOUNDATION_INIT_PASS",flush=True)
        result = recovery_observation(scope,p,_candidate_paths(scope)[0],probe,foundation,timer,guard)
        print(canonical(result).decode("ascii"),end="",flush=True)
        print("ORIGINAL_PERIMETER_UNCHANGED_PASS",flush=True)
        print("INDEPENDENT_TIMER_RECOVERY_PASS",flush=True)


def protection_input(t,args,scope):
    from sanq_outer_protection_binding import read_protection
    if t.vm:
        need(args.protection_file is None,"VM must use fixed root Protection original")
        return read_protection(scope)
    if args.command=="preflight":
        need(args.protection_file is None,"preflight must read staged original")
        return t.read(t.root/"round/protection.json",t.uid,MAX_EVIDENCE)
    return t.downloads(args.protection_file,args.protection_sha256)


def run(args,plan):
    root,uid,vm = host()
    need(not (args.command in ("arm","preflight") and vm) and
         not (args.command=="recover" and not vm),"wrong host for field action")
    t = Trusted(root,uid,vm)
    print("TRUSTED_SOURCE_22_PASS; LIVE_MUTATION_ENABLED False",flush=True)
    print("SOURCE_COMMIT",SOURCE_COMMIT,flush=True)
    print("SOURCE_MANIFEST_SHA256",MANIFEST_SHA,flush=True)
    if args.command in ("precheck","arm"):
        t.blank()
        t.reference()
        t.trust(plan)
        trigger = None
        if args.command=="precheck" and vm:
            import sanq_outer_timer_exit as timer
            from sanq_outer_history import R3History
            from sanq_outer_live_mutations import OriginalLockLease
            with OriginalLockLease() as locks:
                need(locks.check() is True and R3History().check() is True,"R3 history/locks differ")
                for kind in ("protection","outer-isolation"):
                    folder = Path("/root")/("sanq-f10-"+kind+"-"+SOURCE[:8]+"-"+RETAIN[:8]+"-"+plan["roundId"])
                    need(not os.path.lexists(folder),"round already has a root original; no retry")
                for r in CANDIDATE_SHA:
                    name = "sanq-fi-"+SOURCE[:8]+"-"+plan["roundId"]+"-"+r+".conf"
                    need(not os.path.lexists(Path("/etc/nginx/sites-available")/name),
                         "new round candidate already exists")
                trigger = active_clock(timer.snapshot())
        if args.command=="arm":
            raw = t.downloads(args.prewindow_file,args.prewindow_sha256)
            remain = prewindow_budget(plan,reviewed_json(raw,args.prewindow_sha256),now_utc())
        else:
            remain = budget(plan,"precheck",now=now_utc(),trigger=trigger)
        t.blank(); t.check()
        print("HOST","VM" if vm else "MAC",flush=True)
        print("REMAINING_TO_PROTECTION_STOP_SECONDS",remain,flush=True)
        print("R4_FIELD_"+args.command.upper()+"_PASS; CAN_EXECUTE_FALSE",flush=True)
        return

    if args.command!="recover":
        if args.command=="materialize":
            t.blank()
        else:
            need(sys.stdin.isatty() and sys.stderr.isatty(),
                 "fixed Mac preflight requires operator terminal; do not redirect stdin")
            t.receipts_empty()
        budget(plan,args.command,now=now_utc())
    scope = scope_for(plan,args.protection_sha256)
    raw = protection_input(t,args,scope)
    p,original = protection_value(plan,scope,raw,args.prewindow_sha256,args.snapshot_sha256)
    print("PROTECTION_BINDING_PASS",flush=True)
    if args.command=="recover":
        # No expired-session budget restriction on independent Timer recovery.
        recover(t,scope,p,original,raw)
        return

    candidates = t.reference()
    t.trust(plan)
    cfg = canonical(config_value(t.pins,scope.sha256))
    t.ns["config_value"](cfg)
    files = material_bytes(scope,candidates,raw,vm)
    need(utc(p["observedUtc"])<=now_utc(),"Protection observation in future")
    if args.command=="materialize":
        t.blank()
        from sanq_outer_live_mutations import OriginalLockLease
        with (OriginalLockLease() if vm else contextlib.nullcontext()) as locks:
            if vm:
                from sanq_outer_live_probe import LiveReadOnlyProbe
                from sanq_outer_bound_entry import _candidate_paths
                from sanq_outer_timer_exit import snapshot,paused_original
                from sanq_outer_protection_binding import read_protection
                obs = LiveReadOnlyProbe(scope,original.pins).inspect()
                check_perimeter(obs,scope,p,_candidate_paths(scope)[0])
                need(obs.timers_paused is True,"Protection Timers not paused")
                paused_original(p,snapshot())
                need(locks.check() is True and read_protection(scope)==raw,
                     "original lock/Protection changed")
                print("PROTECTED_PAUSED_CLOCK_PASS",flush=True)
            t.check()
            t.blank()
            budget(plan,"materialize",now=now_utc())
            write_materials(root,uid,t.read,t.directory,files,cfg)
            t.check()
            if vm:
                need(locks.check() is True and read_protection(scope)==raw,
                     "original lock/Protection changed during materialization")
                paused_original(p,snapshot())
        print("HOST","VM" if vm else "MAC",flush=True)
        print("SCOPE_SHA256",scope.sha256,flush=True)
        print("CONFIG_SHA256",sha(cfg),flush=True)
        print("R4_FIELD_MATERIAL_PASS",flush=True)
        return

    t.receipts_empty()
    verify_materials(root,uid,t.read,t.directory,files,cfg)
    need(sha(cfg)==digest_arg(args.peer_config_sha256),"VM readback config digest differs")
    t.check()
    budget(plan,"preflight",now=now_utc())
    marker(root,uid,t.read,scope,sha(cfg))
    # Mark one attempt before exec. Even a failed/unknown exec is not replayed.
    budget(plan,"preflight",now=now_utc())
    print("ONE_MAC_PREFLIGHT_ATTEMPT; FIXED_LAUNCHER",flush=True)
    os.execv(str(MAC_PYTHON),[str(MAC_PYTHON),"-I","-S","-B",
                             str(root/"sanq_outer_launch.py"),"mac","preflight"])


def parser():
    p = argparse.ArgumentParser(description=__doc__,allow_abbrev=False)
    sub = p.add_subparsers(dest="command",required=True)
    for command in ("plan","precheck","arm","materialize","preflight","recover"):
        s = sub.add_parser(command,allow_abbrev=False)
        s.add_argument("--round-id",required=True)
        s.add_argument("--start-utc",required=True)
        s.add_argument("--end-utc",required=True)
        if command!="plan":
            s.add_argument("--plan-sha256",required=True)
        if command=="arm":
            s.add_argument("--prewindow-file",required=True)
            s.add_argument("--prewindow-sha256",required=True)
        if command in ("materialize","preflight","recover"):
            for name in ("prewindow-sha256","snapshot-sha256","protection-sha256"):
                s.add_argument("--"+name,required=True)
            s.add_argument("--protection-file")
        if command=="preflight":
            s.add_argument("--peer-config-sha256",required=True)
    return p


def main():
    args = parser().parse_args()
    try:
        plan = plan_value(args.round_id,args.start_utc,args.end_utc)
        plan_sha = sha(canonical(plan))
        print("PLAN_SHA256",plan_sha,flush=True)
        if args.command=="plan":
            print(canonical(plan).decode("ascii"),end="",flush=True)
            stop = utc(plan["protectionStopUtc"])
            print("PROTECTION_LATEST_START_EXCLUSIVE_UTC",z(stop-dt.timedelta(
                seconds=PROTECTION_SECONDS+MATERIAL_SECONDS+SESSION_SECONDS+SESSION_MARGIN_SECONDS)),flush=True)
            print("MATERIAL_LATEST_START_EXCLUSIVE_UTC",z(stop-dt.timedelta(
                seconds=MATERIAL_SECONDS+SESSION_SECONDS+SESSION_MARGIN_SECONDS)),flush=True)
            print("PREFLIGHT_LATEST_START_EXCLUSIVE_UTC",z(stop-dt.timedelta(
                seconds=SESSION_SECONDS+SESSION_MARGIN_SECONDS)),flush=True)
            return
        need(plan_sha==digest_arg(args.plan_sha256),"reviewed plan digest differs")
        os.umask(0o077)
        run(args,plan)
    except FieldRejected as exc:
        print("FIELD STOP:",str(exc),file=sys.stderr,flush=True)
        print("PRESERVE ORIGINALS; NO PROTECTION/PREFLIGHT/TIMER RETRY",file=sys.stderr,flush=True)
        sys.exit(1)
    except BaseException as exc:
        print("FIELD STOP:",type(exc).__name__,file=sys.stderr,flush=True)
        print("PRESERVE ORIGINALS; NO PROTECTION/PREFLIGHT/TIMER RETRY",file=sys.stderr,flush=True)
        sys.exit(1)


if __name__=="__main__":
    main()
