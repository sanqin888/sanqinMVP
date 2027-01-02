#!/usr/bin/env python3
"""P7-C candidate field coordinator. Separately reviewed, never a Kit/launcher member.

No AWS, Protection, backup, Nginx, Docker, installer or Timer writer. Normal
Mac sessions use only the fixed launcher; incident observation is root read-only.
The operator independently reviews both helper hashes and the new Git manifest.
"""
import argparse
import contextlib
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import time
import types

ROUND = "17e2e1fd2060d52676695f94"
P6_HELPER_SHA = "2c2b40c9fbfc1f2c6cc2375eb67afbdea059c018fa593ea91df24c676c011fd8"
OLD_ROUND = "7cb5271deeb6c197cb699b9b"
OLD_CONFIG = "cd86bb3a9ee06d9b6adafbee5e0e4bbe6b8365d0780c8cfb11a6b46d9670afd8"
OLD_SCOPE = "5611b35eb55ecd4e57c5fcecb273b13e74f03b842511dc296cd408cbea46d3fd"
CHANGED = {"ops/release/" + n + ".py" for n in
           ("sanq_outer_live_mutations","sanq_outer_session_cli","sanq_outer_bound_entry")}
PHASES = ("preflight","witness","isolate","review","exit")
SESSION = 1800
HANDOFF = 60
PROTECTION = 2100
MATERIAL = 600
RECOVERY = 3600
EXTRA = 600
MARGIN = 120


class FieldRejected(RuntimeError):
    pass


def need(ok, reason):
    if not ok:
        raise FieldRejected(reason)


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",",":"), ensure_ascii=True,
                       allow_nan=False)+"\n").encode("ascii")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pin(value,n=64):
    need(type(value) is str and re.fullmatch("[0-9a-f]{"+str(n)+"}",value),
         "invalid independently reviewed identity")
    return value


def utc(value):
    need(type(value) is str and re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ",value),
         "whole-second UTC required")
    return dt.datetime.fromisoformat(value[:-1]+"+00:00")


def now():
    return dt.datetime.now(dt.timezone.utc)


def z(value):
    return value.isoformat(timespec="seconds").replace("+00:00","Z")


def plan_value(commit,manifest,start,end):
    pin(commit,40); pin(manifest)
    a,b = utc(start),utc(end)
    stop = b-dt.timedelta(seconds=RECOVERY)
    need(stop-a >= dt.timedelta(seconds=PROTECTION+MATERIAL+5*(SESSION+HANDOFF)+EXTRA)
         and stop-a <= dt.timedelta(hours=8), "insufficient complete field window")
    return {"kind":"sanq-r4-p7c-field-plan-v1","roundId":ROUND,"sourceCommit":commit,
            "sourceManifestSha256":manifest,"windowStartUtc":start,"windowEndUtc":end,
            "protectionStopUtc":z(stop),"dbRemoteReadbackPolicy":"deferred",
            "canExecute":False,"restoreProven":False}


def reserve(stage):
    phases = 5*(SESSION+HANDOFF)
    if stage in ("precheck","arm"):
        return PROTECTION+MATERIAL+phases
    if stage == "materialize":
        return MATERIAL+phases
    need(stage in PHASES,"unknown field stage")
    return (len(PHASES)-PHASES.index(stage))*(SESSION+HANDOFF)


def budget(plan,stage,at,trigger=None):
    start,stop,end = (utc(plan[k]) for k in
                      ("windowStartUtc","protectionStopUtc","windowEndUtc"))
    # precheck may be early; the exact start itself is eligible for a 270min plan.
    effective = max(start,at)
    need(stage=="precheck" or at>=start,"field window has not begun")
    need(effective+dt.timedelta(seconds=reserve(stage))<=stop if stage=="precheck"
         else effective+dt.timedelta(seconds=reserve(stage))<stop,
         "insufficient remaining complete stage budget")
    if trigger is not None:
        need(end+dt.timedelta(seconds=MARGIN)<trigger,"natural Timer conflicts with window")
    return int((stop-effective).total_seconds())


def inspect_base():
    # Fixed sibling, exact historic Git bytes. Never import from arbitrary cwd.
    path = Path(__file__).resolve().with_name("sanq_outer_field_prepare.py")
    uid = os.geteuid()
    if uid == 0:
        # A privileged field tool must be staged in a root-owned private directory.
        folder = path.parent.lstat()
        own_path = Path(__file__)
        own = own_path.lstat()
        root_info = Path("/root").lstat()
        need(own_path == own_path.resolve() and
             (path.parent == Path("/root") or path.parent.parent == Path("/root"))
             and stat.S_ISDIR(root_info.st_mode) and root_info.st_uid==root_info.st_gid==0
             and stat.S_IMODE(root_info.st_mode)==0o700
             and stat.S_ISDIR(folder.st_mode) and folder.st_uid==folder.st_gid==0
             and stat.S_IMODE(folder.st_mode)==0o700
             and stat.S_ISREG(own.st_mode) and own.st_uid==own.st_gid==0
             and own.st_nlink==1 and not own.st_mode&0o022,"untrusted root helper staging")
    fd = os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC)
    try:
        first = os.fstat(fd)
        need(stat.S_ISREG(first.st_mode) and first.st_uid==uid and first.st_nlink==1
             and not first.st_mode&0o022 and (uid!=0 or first.st_gid==0)
             and 0<first.st_size<=128*1024,"untrusted P6 helper original")
        with os.fdopen(os.dup(fd),"rb") as f:
            raw = f.read(128*1024+1)
        stamp=lambda s:(s.st_dev,s.st_ino,s.st_mode,s.st_uid,s.st_gid,s.st_nlink,
                        s.st_size,s.st_mtime_ns,s.st_ctime_ns)
        need(len(raw)==first.st_size and stamp(first)==stamp(os.fstat(fd))==stamp(path.lstat())
             and sha(raw)==P6_HELPER_SHA,"P6 helper digest or identity differs")
    finally:
        os.close(fd)
    base = types.ModuleType("_r4_p6_reviewed_field")
    exec(compile(raw,str(path),"exec"),base.__dict__)
    return base


class CandidateTrust:
    def __init__(self,base,plan,root,uid,vm):
        self.base,self.plan,self.root,self.uid,self.vm = base,plan,root,uid,vm
        need(plan["sourceCommit"]!=base.SOURCE_COMMIT and
             plan["sourceManifestSha256"]!=base.MANIFEST_SHA,"old source is not a candidate")
        launch = root/"sanq_outer_launch.py"
        self.launch = base.input_bytes(launch,uid,128*1024,private=True)
        need(sha(self.launch)==base.LAUNCH_SHA,"fixed launcher digest differs")
        self.ns = {"__name__":"r4_p7_field_loader"}
        exec(compile(self.launch,str(launch),"exec"),self.ns)
        self.read,self.directory = self.ns["private_file"],self.ns["directory"]
        for parent in ((Path("/"),Path("/opt"),Path("/opt/sanq")) if vm else (root.parent,)):
            self.directory(parent,uid,private=False)
        self.directory(root,uid)
        need(self.ns["MAX_SESSION"]==SESSION,"launcher budget differs")
        self.manifest = self.read(root/"source-manifest.json",uid,65536)
        self.pins = base.reviewed_json(self.manifest,plan["sourceManifestSha256"])
        need(len(self.pins)==22,"candidate source inventory differs")
        self.archive = root.with_name(root.name+".archive-"+plan["sourceCommit"][:8]+"-p6d-"+OLD_ROUND[:8])
        self.directory(self.archive,uid)
        old_manifest = self.read(self.archive/"source-manifest.json",uid,65536)
        old = base.reviewed_json(old_manifest,base.MANIFEST_SHA)
        need(set(self.pins)==set(old)==set(self.ns["SOURCE_PATHS"])
             and {k for k in old if old[k]!=self.pins[k]}==CHANGED,
             "candidate is not exactly the three authorized source changes")
        self.old_loader = self.ns["SourceLoader"](self.archive/"source",uid,old)
        self.loader = self.ns["SourceLoader"](root/"source",uid,self.pins)
        need(not set(self.loader.sources).intersection(sys.modules),"source preloaded")
        sys.meta_path.insert(0,self.loader)
        self.check()
        self.reference()

    def check(self):
        import sanq_outer_live_mutations as writer
        need(writer.LIVE_MUTATION_ENABLED is True and writer.LIVE_MUTATION_ROUND_ID==ROUND
             and writer.live_mutation_enabled(None) is False,"candidate round gate differs")
        need(self.read(self.root/"sanq_outer_launch.py",self.uid,128*1024)==self.launch
             and self.read(self.root/"source-manifest.json",self.uid,65536)==self.manifest,
             "trusted candidate bytes changed")
        self.loader.check()
        self.old_loader.check()

    def blank(self):
        self.base.Trusted.blank(self)

    def receipts_empty(self):
        self.base.Trusted.receipts_empty(self)

    def downloads(self,name,digest):
        return self.base.Trusted.downloads(self,name,digest)

    def trust(self):
        self.base.Trusted.trust(self,self.plan)

    def reference(self):
        base = self.base
        a,u = self.archive,self.uid
        need(self.read(a/"sanq_outer_launch.py",u,128*1024)==self.launch,
             "archived fixed launcher differs")
        cfg = self.read(a/"config.json",u,65536)
        scope = self.read(a/"round/scope.json",u,8192)
        need(sha(cfg)==OLD_CONFIG and sha(scope)==OLD_SCOPE,"archived P6-D originals differ")
        value = self.ns["config_value"](cfg)
        need(value["sourceCommit"]==base.SOURCE_COMMIT and value["scopeSha256"]==OLD_SCOPE
             and all(value[k]==v for k,v in base.trust_fields().items())
             and value["candidateSha256"]==base.CANDIDATE_SHA
             and base.sha(canonical(value["sourceFiles"]))==base.MANIFEST_SHA,
             "archived P6-D bindings differ")
        self.directory(a/"receipts",u)
        names=set(os.listdir(a/"receipts"))
        if self.vm:
            need(not names,"archived VM P6-D receipts differ")
        else:
            leaf="preflight-attempt-"+OLD_ROUND+".json"
            need(names=={leaf},"archived Mac P6-D receipts differ")
            mark=self.read(a/"receipts"/leaf,u,8192)
            need(mark==canonical({"kind":"sanq-r4-field-preflight-attempt-v1",
                 "scopeSha256":OLD_SCOPE,"configSha256":OLD_CONFIG,"canExecute":False}),
                 "archived attempt marker differs")
        if not self.vm:
            need(sha(self.read(a/"round/protection.json",u,base.MAX_EVIDENCE))==
                 "09603acee2bda1229136cc679e80c460f66caffc288eac3ce0f63d882a7047dc",
                 "archived P6-D Protection differs")
        candidates = {r:self.read(a/"round"/("candidate-"+r+".conf"),u,128*1024)
                      for r in base.CANDIDATE_SHA}
        need({r:sha(v) for r,v in candidates.items()}==base.CANDIDATE_SHA,
             "candidate bytes not independently reviewed")
        need(candidates==base.Trusted.reference(self),"earlier candidate reference differs")
        return candidates


def scope_and_materials(t,args,*,staged):
    base = t.base
    scope = base.scope_for(t.plan,args.protection_sha256)
    from sanq_outer_live_mutations import live_mutation_enabled
    need(live_mutation_enabled(scope) is True,"round not admitted by candidate")
    if t.vm:
        from sanq_outer_protection_binding import read_protection
        need(args.protection_file is None,"VM fixed Protection only")
        raw = read_protection(scope)
    elif staged:
        need(args.protection_file is None,"read staged Mac Protection only")
        raw = t.read(t.root/"round/protection.json",t.uid,base.MAX_EVIDENCE)
    else:
        raw=t.downloads(args.protection_file,args.protection_sha256)
    protected,original = base.protection_value(t.plan,scope,raw,args.prewindow_sha256,args.snapshot_sha256)
    cfg=canonical(dict(base.config_value(t.pins,scope.sha256),sourceCommit=t.plan["sourceCommit"]))
    t.ns["config_value"](cfg)
    files=base.material_bytes(scope,t.reference(),raw,t.vm)
    if staged and args.command not in ("incident","recover-original"):
        base.verify_materials(t.root,t.uid,t.read,t.directory,files,cfg)
    return scope,raw,protected,original,cfg,files


def root_round_inventory(t,scope):
    """Only the exact round's namespaces; bytes are digested, never returned."""
    need(t.vm,"root observation only")
    root=Path("/root")
    t.directory(root,0)
    exact={"sanq-r4-perimeter-"+scope.round_id,"preview-"+scope.round_id}
    prefix="sanq-r4-admission-"+scope.round_id+"-"
    names={n for n in os.listdir(root) if n in exact or n.startswith(prefix)}
    need(all(n in exact or re.fullmatch(re.escape(prefix)+r"[0-9a-f]{24}",n) for n in names),
         "unexpected round admission name")
    rows={}
    def tree(path,key,depth):
        need(depth<=5 and len(rows)<512,"round evidence inventory outside bound")
        st=t.directory(path,0)
        rows[key]={"stamp":list(t.base._stamp(st)),"kind":"dir"}
        members=set(os.listdir(path))
        need(len(members)<=128,"evidence directory outside bound")
        for name in sorted(members):
            need(re.fullmatch(r"[A-Za-z0-9_.-]{1,128}",name) and name not in (".",".."),
                 "untrusted evidence leaf")
            leaf=path/name; info=leaf.lstat()
            if stat.S_ISDIR(info.st_mode):
                tree(leaf,key+"/"+name,depth+1)
            else:
                need(len(rows)<512,"evidence inventory outside bound")
                raw=t.read(leaf,0,2*1024*1024)
                rows[key+"/"+name]={"sha256":sha(raw),"stamp":list(t.base._stamp(info))}
        need(members==set(os.listdir(path)) and t.base._stamp(st)==t.base._stamp(path.lstat()),
             "round evidence changed during observation")
    for name in sorted(names):
        tree(root/name,name,0)
    tree(t.root/"receipts","entry-receipts",0)
    need(names=={n for n in os.listdir(root) if n in exact or n.startswith(prefix)},
         "root admission inventory changed")
    return names,rows


def candidate_absent(scope):
    available=Path("/etc/nginx/sites-available")
    return all(not os.path.lexists(available/name) for name in
               (*scope.candidate_names.values(),
                *(".sanq-r4-"+scope.round_id+"-"+r+".link" for r in ("api","web"))))


def classify_incident(names,receipt_names,original,paused,candidates_absent):
    # No original-perimeter recovery if ANY attempted mutation/admission exists.
    if names:
        return "MUTATION_OR_ADMISSION_EVIDENCE_RETAINED"
    if not original or not candidates_absent or not paused:
        return "UNKNOWN"
    if not receipt_names:
        return "ORIGINAL_PAUSED_NO_SIGNED_BUNDLE_OBSERVED"
    if receipt_names=={"bundle-"+ROUND}:
        return "ORIGINAL_PAUSED_WITNESS_ONLY_OBSERVED"
    return "UNKNOWN"


def incident_materials(t,scope,raw,cfg):
    """Read partial or full create-only material; never fill in missing bytes."""
    stamps=t.base.material_stamps(t.root,t.uid)
    if stamps["config.json"] is not None:
        need(t.read(t.root/"config.json",t.uid,65536)==cfg,"incident config differs")
    files=t.base.material_bytes(scope,t.reference(),raw,True)
    for name,value in files.items():
        if name in stamps:
            need(t.read(t.root/"round"/name,t.uid,t.base.MAX_EVIDENCE)==value,
                 "incident material differs")
    return stamps


def incident(t,scope,raw,protected,original,cfg,*,reviewed=None):
    from sanq_outer_live_mutations import OriginalLockLease
    from sanq_outer_live_probe import LiveReadOnlyProbe
    from sanq_outer_history import R3History
    from sanq_outer_live_foundation import R3Foundation
    from sanq_outer_protection_binding import read_protection
    from sanq_outer_bound_entry import _candidate_paths
    import sanq_outer_session_cli as cli
    import sanq_outer_timer_exit as timer
    base=t.base
    with OriginalLockLease() as locks:
        names,rows=root_round_inventory(t,scope)
        materials=incident_materials(t,scope,raw,cfg)
        receipt_names=set(os.listdir(t.root/"receipts"))
        if receipt_names or names:
            base.verify_materials(t.root,t.uid,t.read,t.directory,
                                  base.material_bytes(scope,t.reference(),raw,True),cfg)
        def guard():
            need(locks.check() is True and read_protection(scope)==raw
                 and root_round_inventory(t,scope)==(names,rows)
                 and incident_materials(t,scope,raw,cfg)==materials,
                 "incident original or evidence changed")
            t.check()
        guard()
        if receipt_names=={"bundle-"+ROUND}:
            verifier,_=cli.trust(t.root,t.ns["config_value"](cfg),t.read,vm=True)
            roots=cli._roots(t.root/"receipts",scope)
            mac,vm,evidence=cli._bundle(roots["bundle"],sha(cfg))
            cli._verify_bundle(scope,raw,mac,vm,evidence,verifier,t.ns["config_value"](cfg))
        probe=LiveReadOnlyProbe(scope,original.pins)
        observed=probe.inspect()
        foundation=R3Foundation(scope,raw,locks,probe,action="exit",history=R3History())
        foundation.check(observed,restored=observed.timers_active is True)
        clock=timer.snapshot()
        paused=observed.timers_paused is True
        if paused:
            timer.paused_original(protected,clock)
        perimeter_ok=(observed.links==_candidate_paths(scope)[0]
                      and observed.effective_sha256==scope.original_effective_sha256
                      and observed.clover_running is True and observed.original_writers_healthy is True
                      and observed.no_formal_installation is True and not observed.candidate_hashes)
        absent=candidate_absent(scope)
        classification=classify_incident(names,receipt_names,perimeter_ok,paused,absent)
        guard()
        need(probe.inspect()==observed and timer.snapshot()==clock
             and candidate_absent(scope)==absent,"incident observation changed")
        paired=None
        if observed.timers_active is True:
            before={"policies":protected["timerPolicies"],"timers":protected["finalTimerClock"]["timers"],
                    "services":protected["finalTimerClock"]["services"],"queued":[]}
            # Passive observation only; neither this comparison nor an active
            # Timer proves signed ACK or completed business verification.
            paired=timer.compare(before,clock)
        guard()
        report={"kind":"sanq-r4-p7c-incident-observation-v1","scopeSha256":scope.sha256,
                "configSha256":sha(cfg),"inventorySha256":sha(canonical(rows)),
                "materialStampsSha256":sha(canonical(materials)),
                "classification":classification,"observedSha256":observed.sha256,
                "clockSha256":sha(canonical(clock)),"originalPerimeterObserved":perimeter_ok,
                "timersPaused":paused,"timersActive":observed.timers_active is True,
                "pairedTimerObservation":paired,
                "rootEvidencePresent":bool(names),"canExecute":False,"restoreProven":False}
        print(canonical(report).decode("ascii"),end="",flush=True)
        print("INCIDENT_SHA256",sha(canonical(report)),flush=True)
        if reviewed is None:
            return
        need(sha(canonical(report))==pin(reviewed),"independently reviewed incident changed")
        need(classification in ("ORIGINAL_PAUSED_NO_SIGNED_BUNDLE_OBSERVED",
                                "ORIGINAL_PAUSED_WITNESS_ONLY_OBSERVED"),
             "incident requires separate manual investigation; no Timer prompt")
        need(sys.stdin.isatty() and sys.stderr.isatty(),"incident restoration requires operator terminal")
        phrase="OBSERVE ORIGINAL TIMER RESTORE "+ROUND
        print("Independent incident approval: type exactly "+phrase,file=sys.stderr,flush=True)
        need(sys.stdin.readline(160)==phrase+"\n","incident restoration declined")
        guard()
        need(probe.inspect()==observed and timer.snapshot()==clock and candidate_absent(scope),
             "incident changed during approval")
        # One create-only incident attempt before the manual prompt; no replay,
        # even if the observer stops before the operator starts the timers.
        leaf="p7-incident-restore-attempt-"+ROUND+".json"
        mark=canonical({"kind":"sanq-r4-p7c-incident-restore-attempt-v1",
                        "incidentSha256":reviewed,"scopeSha256":scope.sha256,"canExecute":False})
        base._write_new(t.root/"receipts"/leaf,mark,t.read,t.uid)
        next_names,next_rows=root_round_inventory(t,scope)
        key="entry-receipts/"+leaf
        need(next_names==names and set(next_rows)==set(rows)|{key}
             and next_rows[key]["sha256"]==sha(mark)
             and all(next_rows[k]==v for k,v in rows.items() if k!="entry-receipts"),
             "unexpected evidence change after incident attempt")
        rows=next_rows
        # Explicit separate operator-reviewed command; same locks, no automatic
        # start, and no mutation evidence can appear during the observation.
        def restore_guard():
            guard()
            need(candidate_absent(scope),"candidate appeared during recovery")
        result=base.recovery_observation(scope,protected,_candidate_paths(scope)[0],
                                          probe,foundation,timer,restore_guard)
        print(canonical(result).decode("ascii"),end="",flush=True)
        print("INCIDENT_ORIGINAL_TIMER_RECOVERY_OBSERVED; NO_SIGNED_EXIT_PASS",flush=True)


def marker_name(phase,kind):
    need(phase in PHASES and kind in ("attempt","result"),"invalid phase marker")
    return "p7-"+phase+"-"+kind+"-"+ROUND+".json"


def expected_result(phase,value):
    need(type(value) is dict and value.get("canExecute") is False,"unexpected session authority")
    if phase=="preflight":
        need(value=={"outcome":"READ_ONLY_PREFLIGHT_OBSERVED","liveMutationEnabled":True,
                     "canExecute":False},"preflight gate/result differs")
    elif phase=="witness":
        need(set(value)=={"outcome","macSha256","vmSha256","canExecute"}
             and value["outcome"]=="WITNESS_RETAINED","witness result differs")
        pin(value["macSha256"]); pin(value["vmSha256"])
    elif phase=="review":
        need(value.get("classification")=="ISOLATED" and value.get("readyToInstall") is False,
             "normal review is not isolated; incident observation only")
    else:
        need(set(value)=={"nonce","observationSha256","outcome","canExecute","restoreProven"}
             and value["outcome"]==("PERIMETER_ISOLATED" if phase=="isolate"
                                     else "PERIMETER_BUSINESS_CHECKS_PASSED")
             and value["restoreProven"] is False,"action result differs")
        pin(value["nonce"],24); pin(value["observationSha256"])
    return value


def phase_progress(t,phase,scope,cfg_sha):
    """Validate exact preceding wrapper markers; a failed attempt never replays."""
    root=t.root/"receipts"
    t.directory(root,t.uid)
    preceding=PHASES[:PHASES.index(phase)]
    expected={marker_name(p,k) for p in preceding for k in ("attempt","result")}
    all_names=set(os.listdir(root))
    actual={n for n in all_names if n.startswith("p7-")}
    need(actual==expected,"phase attempts/results differ; preserve originals")
    signed=set()
    if "witness" in preceding:
        signed.update(("mac-intent-"+ROUND,"bundle-"+ROUND))
    if "isolate" in preceding:
        signed.add("isolate-approval-"+ROUND)
    if "review" in preceding:
        signed.add("review-"+ROUND)
    for p in preceding:
        a=canonical({"phase":p,"scopeSha256":scope.sha256,"configSha256":cfg_sha,
                     "canExecute":False})
        need(t.read(root/marker_name(p,"attempt"),t.uid,8192)==a,"attempt binding differs")
        result=t.read(root/marker_name(p,"result"),t.uid,64*1024)
        row=json.loads(result)
        need(canonical(row)==result and set(row)=={"phase","scopeSha256","configSha256","result"}
             and (row["phase"],row["scopeSha256"],row["configSha256"])==(p,scope.sha256,cfg_sha),
             "completed phase marker differs")
        expected_result(p,row["result"])
        if p=="isolate":
            signed.add("public-"+ROUND+"-"+row["result"]["nonce"])
    need(all_names==expected|signed,"unexpected signed receipts; no normal phase replay")


def execute_phase(t,args,scope,raw,cfg):
    phase=args.command
    need(not t.vm and sys.stdin.isatty() and sys.stderr.isatty(),"Mac interactive terminal required")
    cfg_sha=sha(cfg)
    need(cfg_sha==pin(args.peer_config_sha256),"VM Config digest differs")
    phase_progress(t,phase,scope,cfg_sha)
    if phase=="isolate":
        import sanq_outer_session_cli as cli
        m,v,e=cli._bundle(cli._roots(t.root/"receipts",scope)["bundle"],cfg_sha)
        verifier,_=cli.trust(t.root,t.ns["config_value"](cfg),t.read,vm=False)
        cli._verify_bundle(scope,raw,m,v,e,verifier,t.ns["config_value"](cfg))
        ends=[cli._utc(cli._original(o.raw,r)["expiresUtc"]) for o,r in ((m,"mac"),(v,"vm"))]
        need(now()+dt.timedelta(seconds=1440+HANDOFF)<min(ends),
             "witness lifetime insufficient for isolate; no retry")
    budget(t.plan,phase,now())
    t.check()
    mark=canonical({"phase":phase,"scopeSha256":scope.sha256,"configSha256":cfg_sha,
                    "canExecute":False})
    root=t.root/"receipts"
    t.base._write_new(root/marker_name(phase,"attempt"),mark,t.read,t.uid)
    # No retry, arbitrary command, automatic signer confirmation or Timer writer.
    p=subprocess.run([str(t.base.MAC_PYTHON),"-I","-S","-B",str(t.root/"sanq_outer_launch.py"),
                      "mac",phase],stdout=subprocess.PIPE,timeout=1835,check=False)
    need(p.returncode==0 and 0<len(p.stdout)<=64*1024,"fixed launcher failed or result differs")
    value=json.loads(p.stdout)
    need(canonical(value)==p.stdout,"noncanonical launcher outcome")
    expected_result(phase,value)
    if phase=="review":
        need(value.get("scopeSha256")==scope.sha256,"review Scope differs")
    t.check()
    t.base._write_new(root/marker_name(phase,"result"),canonical({"phase":phase,
           "scopeSha256":scope.sha256,"configSha256":cfg_sha,"result":value}),t.read,t.uid)
    print(p.stdout.decode("ascii"),end="",flush=True)


def run(args,plan,base):
    root,uid,vm=base.host()
    need(args.command not in (*PHASES,"arm") or not vm,"Mac-only phase")
    need(args.command not in ("incident","recover-original") or vm,"VM-only incident observer")
    t=CandidateTrust(base,plan,root,uid,vm)
    from sanq_outer_live_mutations import OriginalLockLease
    from sanq_outer_live_probe import LiveReadOnlyProbe
    from sanq_outer_history import R3History
    import sanq_outer_timer_exit as timer
    if args.command in ("precheck","arm"):
        t.blank(); t.trust()
        trigger=None
        if vm:
            with OriginalLockLease() as locks:
                need(locks.check() is True and R3History().check() is True,"original locks/history differ")
                for kind in ("protection","outer-isolation"):
                    path=Path("/root")/("sanq-f10-"+kind+"-"+base.SOURCE[:8]+"-"+base.RETAIN[:8]+"-"+ROUND)
                    need(not os.path.lexists(path),"round already has old evidence")
                from sanq_outer_perimeter import Scope
                scope=Scope(base.SOURCE,base.RETAIN,ROUND,"0"*64,base.ORIGINAL_EFFECTIVE,
                    base.MAINT_EFFECTIVE,base.CLOVER_ID,plan["windowStartUtc"],plan["protectionStopUtc"])
                need(not root_round_inventory(t,scope)[0] and candidate_absent(scope),"round already used")
                trigger=base.active_clock(timer.snapshot())
        if args.command=="arm":
            raw=t.downloads(args.prewindow_file,args.prewindow_sha256)
            report=base.reviewed_json(raw,args.prewindow_sha256)
            base.prewindow_budget(plan,report,now())
            obs=report["checks"]["timerServiceBaseline"]["observation"]
            trigger=base.active_clock(dict(policies=obs["policies"],timers=obs["clock"]["timers"],
                                          services=obs["clock"]["services"],queued=[]))
        remain=budget(plan,args.command,now(),trigger)
        t.blank(); t.check()
        print("P7_FIELD_"+args.command.upper()+"_PASS",remain,flush=True)
        return
    scope,raw,protected,original,cfg,files=scope_and_materials(
        t,args,staged=args.command!="materialize")
    if args.command in ("incident","recover-original"):
        incident(t,scope,raw,protected,original,cfg,reviewed=getattr(args,"incident_sha256",None))
        return
    budget(plan,args.command,now())
    if args.command=="materialize":
        t.blank(); t.trust()
        from sanq_outer_bound_entry import _candidate_paths
        from sanq_outer_protection_binding import read_protection
        with (OriginalLockLease() if vm else contextlib.nullcontext()) as locks:
            if vm:
                obs=LiveReadOnlyProbe(scope,original.pins).inspect()
                base.check_perimeter(obs,scope,protected,_candidate_paths(scope)[0])
                need(obs.timers_paused is True and not root_round_inventory(t,scope)[0]
                     and candidate_absent(scope),"protected perimeter differs")
                timer.paused_original(protected,timer.snapshot())
                need(locks.check() is True and read_protection(scope)==raw,"Protection changed")
            t.check(); t.blank(); budget(plan,"materialize",now())
            base.write_materials(root,uid,t.read,t.directory,files,cfg)
            t.check()
            if vm:
                need(locks.check() is True and read_protection(scope)==raw,"Protection changed")
                timer.paused_original(protected,timer.snapshot())
        print("SCOPE_SHA256",scope.sha256,flush=True)
        print("CONFIG_SHA256",sha(cfg),flush=True)
        print("P7_FIELD_MATERIAL_PASS",flush=True)
        return
    execute_phase(t,args,scope,raw,cfg)


def parser():
    p=argparse.ArgumentParser(description=__doc__,allow_abbrev=False)
    sub=p.add_subparsers(dest="command",required=True)
    for stage in ("plan","precheck","arm","materialize",*PHASES,"incident","recover-original"):
        s=sub.add_parser(stage,allow_abbrev=False)
        for n in ("source-commit","source-manifest-sha256","start-utc","end-utc"):
            s.add_argument("--"+n,required=True)
        if stage!="plan":
            s.add_argument("--plan-sha256",required=True)
        if stage=="arm":
            s.add_argument("--prewindow-file",required=True)
            s.add_argument("--prewindow-sha256",required=True)
        if stage not in ("plan","precheck","arm"):
            for n in ("prewindow-sha256","snapshot-sha256","protection-sha256"):
                s.add_argument("--"+n,required=True)
            s.add_argument("--protection-file")
        if stage in PHASES:
            s.add_argument("--peer-config-sha256",required=True)
        if stage=="recover-original":
            s.add_argument("--incident-sha256",required=True)
    return p


def main():
    args=parser().parse_args()
    try:
        plan=plan_value(args.source_commit,args.source_manifest_sha256,args.start_utc,args.end_utc)
        digest=sha(canonical(plan))
        print("PLAN_SHA256",digest,flush=True)
        if args.command=="plan":
            print(canonical(plan).decode("ascii"),end="",flush=True)
            for stage in ("arm","materialize",*PHASES):
                print(stage.upper()+"_LATEST_START_EXCLUSIVE_UTC",
                      z(utc(plan["protectionStopUtc"])-dt.timedelta(seconds=reserve(stage))),flush=True)
            return
        need(pin(args.plan_sha256)==digest,"reviewed plan differs")
        os.umask(0o077)
        run(args,plan,inspect_base())
    except BaseException as exc:
        print("P7 FIELD STOP:",str(exc) if isinstance(exc,FieldRejected) else type(exc).__name__,
              file=sys.stderr,flush=True)
        print("PRESERVE ORIGINALS; NO ACTION RETRY OR AUTOMATIC RECOVERY",file=sys.stderr,flush=True)
        sys.exit(1)


if __name__=="__main__":
    main()
