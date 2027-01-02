"""P7-C offline candidate admission and field coordinator regression fixtures.

No real root, keys, SSH, writer, Timer, or production filesystem operations.
The candidate Scope is used only to evaluate the pure gate.
"""
import datetime as dt
from pathlib import Path
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import sanq_outer_perimeter as outer
import sanq_outer_live_mutations as writer
import sanq_outer_session_cli as cli
import sanq_outer_bound_entry as entry
import sanq_outer_p7_field_prepare as field


def scope(round_id=field.ROUND):
    return outer.Scope("1"*40,"2"*64,round_id,"3"*64,"4"*64,"5"*64,
                       "6"*64,"2027-01-02T00:00:00Z","2027-01-02T01:00:00Z")


class CandidateGateTests(unittest.TestCase):
    def test_exact_scope_and_master_gate(self):
        self.assertEqual(writer.LIVE_MUTATION_ROUND_ID,field.ROUND)
        self.assertIs(writer.LIVE_MUTATION_ENABLED,True)
        self.assertIs(writer.live_mutation_enabled(scope()),True)
        writer.require_live_round(scope())
        for rejected in (None,SimpleNamespace(round_id=field.ROUND),
                         scope("0"*24),scope(field.OLD_ROUND)):
            with self.subTest(rejected=rejected):
                self.assertIs(writer.live_mutation_enabled(rejected),False)
                with self.assertRaisesRegex(outer.PerimeterRejected,"LIVE_WRITE_NOT_AUTHORIZED"):
                    writer.require_live_round(rejected)
        for disabled in (False,1):
            with patch.object(writer,"LIVE_MUTATION_ENABLED",disabled):
                self.assertIs(writer.live_mutation_enabled(scope()),False)

    def test_phase_gates_reject_before_server_side_effects(self):
        other=scope("0"*24)
        for phase in ("preflight","review"):
            cli._require_phase(other,phase)
        for phase in ("witness","isolate","exit"):
            cli._require_phase(scope(),phase)
            with self.subTest(phase=phase), patch.object(cli,"R3History") as history:
                with self.assertRaisesRegex(outer.PerimeterRejected,"LIVE_WRITE_NOT_AUTHORIZED"):
                    cli._serve_vm(phase,other,None,None,None,None,None)
                with self.assertRaisesRegex(outer.PerimeterRejected,"LIVE_WRITE_NOT_AUTHORIZED"):
                    cli._serve_mac(phase,other,None,None,None,None,None)
                history.assert_not_called()

    def test_bound_entries_and_writer_reject_before_binding(self):
        other=scope("0"*24)
        with patch.object(entry.writer,"OriginalLockLease") as lease, patch.object(
                entry,"read_protection") as read:
            with self.assertRaisesRegex(outer.PerimeterRejected,"LIVE_WRITE_NOT_AUTHORIZED"):
                entry.vm_witness_original(other,None,None,None,None,None,ssh_pin=None)
            with self.assertRaisesRegex(outer.PerimeterRejected,"LIVE_WRITE_NOT_AUTHORIZED"):
                with entry.open_bound_session(other,None,None,None,None,None,None,None,ssh_pin=None):
                    self.fail("opened denied session")
            with self.assertRaisesRegex(outer.PerimeterRejected,"LIVE_WRITE_NOT_AUTHORIZED"):
                entry.prepare_mac_peer(other,None,None,None,None,None,None,None,None,None,None,
                                       ssh_pin=None)
            ops=object.__new__(writer.BoundedLinuxMutations)
            ops.scope=other
            with self.assertRaisesRegex(outer.PerimeterRejected,"LIVE_WRITE_NOT_AUTHORIZED"):
                ops._gate()
            lease.assert_not_called()
            read.assert_not_called()

    def test_wire_is_bound_to_actual_scope(self):
        configured=scope()
        wrong=scope("0"*24)
        def wire(s,common):
            return cli.Wire(None,None,None,common,None,None,"mac",scope=s)
        common={"scopeSha256":configured.sha256}
        w=wire(configured,common)
        self.assertIs(w.live_enabled(),True)
        self.assertIs(wire(None,common).live_enabled(),False)
        self.assertIs(wire(wrong,{"scopeSha256":wrong.sha256}).live_enabled(),False)
        with self.assertRaisesRegex(outer.PerimeterRejected,"wire scope binding differs"):
            wire(wrong,common)
        common["scopeSha256"]=wrong.sha256
        with self.assertRaisesRegex(outer.PerimeterRejected,"wire scope binding differs"):
            w.live_enabled()

    def test_hello_effective_gate_same_on_both_roles_and_strict_boolean(self):
        for s in (scope(),scope("0"*24),None):
            common={"phase":"witness","scopeSha256":None if s is None else s.sha256}
            vm=cli.Wire(None,None,None,common,None,None,"vm",scope=s)
            mac=cli.Wire(None,None,None,common,None,None,"mac",scope=s)
            enabled=writer.live_mutation_enabled(s)
            with patch.object(vm,"send") as send:
                cli._vm_hello(vm)
                send.assert_called_once_with("hello",{"liveMutationEnabled":enabled})
            with patch.object(mac,"receive",return_value={"liveMutationEnabled":enabled}):
                cli._mac_hello(mac)
            for bad in (not enabled,int(enabled)):
                with patch.object(mac,"receive",return_value={"liveMutationEnabled":bad}):
                    with self.assertRaisesRegex(outer.PerimeterRejected,"VM gate differs"):
                        cli._mac_hello(mac)

    def test_admission_before_action_directory_is_already_consumed(self):
        s=scope()
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)/("sanq-r4-perimeter-"+s.round_id)
            def paths(s,nonce):
                return root,root.parent/("sanq-r4-admission-"+s.round_id+"-"+nonce)
            with patch.object(entry,"_paths",side_effect=paths),patch.object(
                    entry,"_round_admissions",return_value=set()) as admissions:
                entry._unconsumed_round(s)
                admissions.return_value={paths(s,"1"*24)[1].name}
                with self.assertRaisesRegex(outer.PerimeterRejected,"round already consumed"):
                    entry._unconsumed_round(s)
                self.assertFalse(root.exists())
                admissions.return_value=set()
                root.symlink_to(root.parent/"missing")
                with self.assertRaisesRegex(outer.PerimeterRejected,"round already consumed"):
                    entry._unconsumed_round(s)
                root.unlink()
                (root.parent/("preview-"+s.round_id)).mkdir()
                with self.assertRaisesRegex(outer.PerimeterRejected,"round already consumed"):
                    entry._unconsumed_round(s)

    def test_exit_cannot_consume_second_admission_even_with_new_nonce(self):
        s=scope()
        original=entry._paths(s,"1"*24)[1].name
        second=entry._paths(s,"2"*24)[1].name
        with patch.object(entry,"_round_admissions",return_value={original}) as admissions:
            entry._require_exit_admission(s,"1"*24)
            for names in ({original,second},set(),{second}):
                admissions.return_value=names
                with self.assertRaisesRegex(outer.PerimeterRejected,"exit admission already consumed"):
                    entry._require_exit_admission(s,"1"*24)


class FieldCoordinatorTests(unittest.TestCase):
    def setUp(self):
        self.start="2027-01-02T00:00:00Z"
        self.end="2027-01-02T04:30:00Z"
        self.plan=field.plan_value("1"*40,"2"*64,self.start,self.end)

    def test_fixed_round_full_window_and_cutoffs(self):
        self.assertEqual(self.plan["roundId"],field.ROUND)
        self.assertIs(self.plan["canExecute"],False)
        self.assertEqual(self.plan["protectionStopUtc"],"2027-01-02T03:30:00Z")
        at=field.utc(self.start)
        self.assertEqual(field.budget(self.plan,"arm",at),210*60)
        stop=field.utc(self.plan["protectionStopUtc"])
        cutoff=stop-dt.timedelta(seconds=field.reserve("arm"))
        with self.assertRaises(field.FieldRejected):
            field.budget(self.plan,"arm",cutoff)
        with self.assertRaises(field.FieldRejected):
            field.budget(self.plan,"arm",at-dt.timedelta(seconds=1))
        with self.assertRaises(field.FieldRejected):
            field.plan_value("1"*40,"2"*64,self.start,"2027-01-02T04:29:59Z")
        with self.assertRaises(field.FieldRejected):
            field.budget(self.plan,"arm",at,field.utc(self.end)+dt.timedelta(seconds=field.MARGIN))

    def test_attempt_without_result_is_never_replayed_or_advanced(self):
        s=scope()
        cfg="a"*64
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            receipts=root/"receipts"
            receipts.mkdir()
            t=SimpleNamespace(root=root,uid=0,directory=lambda *a:None,
                              read=lambda p,*a:p.read_bytes())
            field.phase_progress(t,"preflight",s,cfg)
            a=receipts/field.marker_name("preflight","attempt")
            a.write_bytes(field.canonical({"phase":"preflight","scopeSha256":s.sha256,
                                           "configSha256":cfg,"canExecute":False}))
            for phase in ("preflight","witness"):
                with self.assertRaises(field.FieldRejected):
                    field.phase_progress(t,phase,s,cfg)
            b=receipts/field.marker_name("preflight","result")
            row={"phase":"preflight","scopeSha256":s.sha256,"configSha256":cfg,
                 "result":{"outcome":"READ_ONLY_PREFLIGHT_OBSERVED",
                           "liveMutationEnabled":True,"canExecute":False}}
            b.write_bytes(field.canonical(row))
            field.phase_progress(t,"witness",s,cfg)
            row["result"]["liveMutationEnabled"]=False
            b.write_bytes(field.canonical(row))
            with self.assertRaises(field.FieldRejected):
                field.phase_progress(t,"witness",s,cfg)
            row["result"]["liveMutationEnabled"]=True
            b.write_bytes(field.canonical(row))
            (receipts/("isolate-approval-"+s.round_id)).mkdir()
            with self.assertRaises(field.FieldRejected):
                field.phase_progress(t,"witness",s,cfg)

    def test_incident_partial_materials_are_checked_not_recreated(self):
        s=scope()
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/"round").mkdir()
            leaf=root/"round/scope.json"
            cfg=b"expected config"
            raw=b"original protection"
            original=b"expected scope"
            stamps={"config.json":None,"round":("private",),"scope.json":("existing",)}
            base=SimpleNamespace(material_stamps=lambda *a:stamps,
                                 material_bytes=lambda *a:{"scope.json":original},
                                 MAX_EVIDENCE=65536)
            t=SimpleNamespace(base=base,root=root,uid=0,reference=lambda:{},
                              read=lambda p,*a:p.read_bytes())
            leaf.write_bytes(original)
            self.assertEqual(field.incident_materials(t,s,raw,cfg),stamps)
            self.assertFalse((root/"config.json").exists())
            leaf.write_bytes(b"changed scope")
            with self.assertRaisesRegex(field.FieldRejected,"incident material differs"):
                field.incident_materials(t,s,raw,cfg)
            self.assertEqual(leaf.read_bytes(),b"changed scope")
            self.assertFalse((root/"config.json").exists())

    def test_incident_requires_exact_original_observation_and_no_admission(self):
        f=field.classify_incident
        self.assertEqual(f(set(),set(),True,True,True),
                         "ORIGINAL_PAUSED_NO_SIGNED_BUNDLE_OBSERVED")
        self.assertEqual(f(set(),{"bundle-"+field.ROUND},True,True,True),
                         "ORIGINAL_PAUSED_WITNESS_ONLY_OBSERVED")
        for original,paused,absent in ((False,True,True),(True,False,True),(True,True,False)):
            self.assertEqual(f(set(),set(),original,paused,absent),"UNKNOWN")
        self.assertEqual(f(set(),{"isolate-approval-"+field.ROUND},True,True,True),"UNKNOWN")
        for evidence in ("admission","perimeter","preview","unknown"):
            self.assertEqual(f({evidence},set(),True,True,True),
                             "MUTATION_OR_ADMISSION_EVIDENCE_RETAINED")

    def test_phase_result_cannot_grant_install(self):
        with self.assertRaises(field.FieldRejected):
            field.expected_result("preflight",{"outcome":"READ_ONLY_PREFLIGHT_OBSERVED",
                                               "liveMutationEnabled":True,"canExecute":True})
        with self.assertRaises(field.FieldRejected):
            field.expected_result("review",{"classification":"ISOLATED",
                                            "readyToInstall":True,"canExecute":False})
        with self.assertRaises(field.FieldRejected):
            field.expected_result("review",{"classification":"UNKNOWN",
                                            "readyToInstall":False,"canExecute":False})


if __name__=="__main__":
    unittest.main()
