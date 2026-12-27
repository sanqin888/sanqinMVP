"""R4-P4-C synthetic Protection and pipe integration; no live hosts or keys."""
import dataclasses
import datetime as dt
import hashlib
import hmac
import json
import os
from pathlib import Path
import queue
import sys
import tempfile
import threading
import time
import unittest
from unittest.mock import patch, Mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanq_outer_perimeter as outer
import sanq_outer_live_authority as auth
import sanq_outer_live_signatures as signatures
import sanq_outer_protection_binding as protection
import sanq_outer_public_exchange as exchange
import sanq_outer_bound_entry as entry
from test_sanq_outer_live_admission import SyntheticVerifier, stamp
from test_sanq_outer_nginx_http_evidence import public_raw


class BoundEntryTests(unittest.TestCase):
    def setUp(self):
        self.now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
        self.start = stamp(self.now - dt.timedelta(minutes=5))
        self.stop = stamp(self.now + dt.timedelta(hours=1))
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.signer = SyntheticVerifier()
        self.cert = "e"*64
        self.ssh = "7"*64
        self.p = self.protection_value()
        self.raw = outer.canonical(self.p)
        self.scope = self.scope_for(self.raw)
        self.original = protection.derive_protection(self.scope, self.raw)
        self.clover = self.clover_capture()
        self.evidence = protection.evidence_original(self.scope, self.raw, self.clover)
        self.mac, self.vm, self.approval = self.originals()
        self.grant, _ = self.bind()

    def scope_for(self, raw):
        return outer.Scope("a"*40, "b"*64, "c"*24, outer.digest(raw), "d"*64,
                           "f"*64, "5"*64, self.start, self.stop)

    def pin(self, identity):
        return {"containerId": identity*64, "imageId": "sha256:"+"1"*64,
                "startedAt": stamp(self.now - dt.timedelta(hours=2)), "restartCount": 0}

    def protection_value(self):
        batch = "20261227_010000"
        names = {"db": "sanqin_db_"+batch+".sql.gz",
                 "config": "sanqin_config_"+batch+".tar.gz",
                 "nginx": "sanqin_nginx_"+batch+".tar.gz"}
        local = {n: {"bytes":100, "sha256":"9"*64, "gzipIntegrityObserved":True,
                    "within26Hours":True, "currentOriginalConfigurationParity":{"same":True}}
                 for n in names.values()}
        remote = {names[r]: {"readbackMatched":True, "fullReadbackExitCode":0,
                  "remoteObject":"gdrive_secure:"+r+"/"+names[r],
                  "expectedBytes":100, "bytesObserved":100,
                  "expectedSha256":"9"*64, "sha256OfHashedBytes":"9"*64}
                  for r in ("config","nginx")}
        p = {"outcome":"F10_ROUND_PROTECTION_COMPLETE", "sourceSha":"a"*40,
             "retentionId":"b"*64, "roundId":"c"*24, "windowStartUtc":self.start,
             "windowEndUtc":stamp(self.now+dt.timedelta(hours=2)),
             "protectionStopUtc":self.stop, "observedUtc":stamp(self.now-dt.timedelta(minutes=1)),
             "backupInvocationCount":1, "timerStopInvocationCount":1,
             "snapshotEvidenceSha256":"8"*64, "batch":batch, "localArchives":local,
             "dbRemoteReadbackPolicy":"deferred", "dbRemoteReadbackStatus":"DEFERRED_BY_OPERATOR",
             "fullRemoteReadback":remote, "remoteReadbackCount":2, "fullReadbackInvocationCount":2,
             "currentContainerGenerations":{r:dict(self.pin(str(i+1)), health="healthy")
                    for i,r in enumerate(("api","web","ubereats-worker","db"))},
             "originalIngress":{
                 "effectiveSha256":"d"*64,
                 "links":{f"sanq-{r}.conf":f"/etc/nginx/sites-available/sanq-{r}.conf"
                          for r in ("api","web")},
                 "nginx":{"originalVhosts":{f"sanq-{r}.conf":{"sha256":"2"*64}
                          for r in ("api","web")}},
                 "nginxProcess":{"manager":{"ActiveState":"active","SubState":"running",
                          "ControlPID":"0","NeedDaemonReload":"no","MainPID":"100",
                          "InvocationID":"1"*32}},
                 "clover":dict(self.pin("5"), pid=200, running=True, status="running",
                               finishedAt="0001-01-01T00:00:00Z"),
                 "originCertSha256":self.cert}}
        p.update({k:True for k in protection.TRUE_FIELDS})
        p.update({k:False for k in protection.FALSE_FIELDS})
        return p

    def clover_capture(self):
        c = self.p["originalIngress"]["clover"]
        return outer.canonical({"Id":c["containerId"],"Image":c["imageId"],
                   "Created":stamp(self.now-dt.timedelta(hours=3)), "Name":"/clover",
                   "Config":{"Env":["TEST_ONLY=never-persist"]}, "HostConfig":{"NetworkMode":"host"},
                   "RestartCount":0,"State":{"Running":True,"Status":"running","Restarting":False,
                   "Paused":False,"Dead":False,"StartedAt":c["startedAt"],
                   "FinishedAt":c["finishedAt"],"Pid":c["pid"]}})

    def originals(self):
        times = {"createdUtc":stamp(self.now-dt.timedelta(minutes=1)),
                 "expiresUtc":stamp(self.now+dt.timedelta(minutes=20)),
                 "startAuthorized":False,"canExecute":False}
        mac = self.signer.sign("mac", dict(times,kind=auth.KINDS["mac"],
            scopeSha256=self.scope.sha256, nonce="a"*24, sourceSha=self.scope.source_sha,
            retentionId=self.scope.retention_id, protectionSha256=self.scope.protection_sha256,
            sshHostKeySha256=self.ssh))
        candidates = {"api":"3"*64,"web":"4"*64}
        vm = self.signer.sign("vm", dict(times,kind=auth.KINDS["vm"],scopeSha256=self.scope.sha256,
            nonce="a"*24,macIntentSha256=outer.digest(mac.raw),protectionSha256=self.scope.protection_sha256,
            vmInstanceId="Sanq-AWS",vmEvidenceSha256=outer.digest(self.evidence),
            cloverBaselineSha256=json.loads(self.evidence)["cloverBaselineSha256"],
            candidateSha256=candidates))
        approval = self.signer.sign("approval",dict(times,kind=auth.KINDS["approval"],
            scopeSha256=self.scope.sha256,nonce="a"*24,macIntentSha256=outer.digest(mac.raw),
            vmWitnessSha256=outer.digest(vm.raw),candidateSha256=candidates,action="isolate",
            reviewSha256=None))
        return mac,vm,approval

    def bind(self, evidence=None, vm=None):
        return entry.bind_originals(self.scope,self.raw,self.evidence if evidence is None else evidence,
                    self.mac,self.vm if vm is None else vm,self.approval,self.signer,ssh_pin=self.ssh)

    def sign(self, role, raw):
        return hmac.new(self.signer.keys[role],raw,hashlib.sha256).digest()

    def challenge(self):
        return {"scopeSha256":self.scope.sha256,"action":self.grant.action,
                "grantNonce":self.grant.nonce,"probeNonce":"b"*24,"originReceiptSha256":"c"*64}

    def channels(self):
        mac_read, vm_write = os.pipe()
        vm_read, mac_write = os.pipe()
        for fd in (mac_read, vm_write, vm_read, mac_write):
            self.addCleanup(os.close, fd)
        return exchange.PipeFrames(vm_read,vm_write), exchange.PipeFrames(mac_read,mac_write)

    def test_original_projection_binds_existing_roles_cert_and_deferred_status(self):
        self.assertEqual(self.original.pins.containers["worker"].container_id,"3"*64)
        self.assertEqual(self.original.origin_certificate_sha256,self.cert)
        self.assertTrue(self.original.db_readback_deferred)
        self.assertEqual(self.grant.clover_baseline_sha256,json.loads(self.evidence)["cloverBaselineSha256"])
        self.assertFalse(json.loads(self.evidence)["restoreProven"])
        self.assertNotIn(b"never-persist",self.evidence)

    def test_protection_must_match_original_digest_even_if_otherwise_valid(self):
        changed = dict(self.p, originUnused="not-original")
        with self.assertRaisesRegex(outer.PerimeterRejected,"Protection digest"):
            protection.derive_protection(self.scope,outer.canonical(changed))

    def test_protection_rejects_overclaimed_restore_and_missing_remote_archive(self):
        for changed in (dict(self.p,restoreProven=True),
                        dict(self.p,fullRemoteReadback={})):
            raw = outer.canonical(changed)
            with self.assertRaises(outer.PerimeterRejected):
                protection.derive_protection(self.scope_for(raw),raw)

    def test_protection_rejects_remote_object_substitution(self):
        changed = json.loads(self.raw)
        row = next(iter(changed["fullRemoteReadback"].values()))
        row["remoteObject"] = "gdrive_secure:wrong/object"
        raw = outer.canonical(changed)
        with self.assertRaisesRegex(outer.PerimeterRejected,"remote archive readback"):
            protection.derive_protection(self.scope_for(raw),raw)

    def test_clover_baseline_requires_actual_protected_pid(self):
        raw = json.loads(self.clover)
        raw["State"]["Pid"] += 1
        with self.assertRaisesRegex(outer.PerimeterRejected,"fresh Clover"):
            protection.evidence_original(self.scope,self.raw,outer.canonical(raw))

    def test_signed_vm_evidence_cannot_replace_origin_cert(self):
        changed = json.loads(self.evidence)
        changed["originCertificateSha256"]="0"*64
        with self.assertRaisesRegex(outer.PerimeterRejected,"signed VM evidence"):
            self.bind(outer.canonical(changed))

    def test_bad_vm_signature_rejected_before_projection(self):
        bad=auth.SignedOriginal(self.vm.raw,b"bad")
        with patch.object(entry,"bind_evidence") as bind:
            with self.assertRaises(outer.PerimeterRejected):
                self.bind(vm=bad)
            bind.assert_not_called()

    def test_mac_consume_records_original_and_signature_once(self):
        sign=Mock(side_effect=lambda raw:self.sign("mac",raw))
        result=exchange.consume_mac_intent(self.scope,self.ssh,self.root,sign,self.signer,lambda:None)
        self.signer.verify("mac",result.raw,result.signature)
        root=self.root/("mac-intent-"+self.scope.round_id)
        with outer.Journal(root) as j:
            self.assertEqual(outer.canonical(j.read("intent.json")),result.raw)
            self.assertEqual(j.read("signature.json")["signatureSha256"],outer.digest(result.signature))
        with self.assertRaises(FileExistsError):
            exchange.consume_mac_intent(self.scope,self.ssh,self.root,sign,self.signer,lambda:None)
        self.assertEqual(sign.call_count,1)

    def test_two_peer_signed_exchange_and_private_mac_consumption(self):
        vm_channel,mac_channel=self.channels()
        vm=exchange.VMExchange(self.scope,self.grant,vm_channel,self.signer,
                                lambda raw:self.sign("vm",raw),lambda:None)
        mac=exchange.MacPeer(self.scope,self.grant,mac_channel,self.signer,
                           lambda raw:self.sign("mac",raw),lambda:None,self.root)
        outcomes=queue.Queue()
        def run():
            try:
                outcomes.put(mac.serve(timeout=15))
            except BaseException as exc:
                outcomes.put(exc)
        with patch.object(exchange,"collect_public",side_effect=lambda ch,guard:public_raw(ch)) as collect:
            thread=threading.Thread(target=run,daemon=True)
            thread.start()
            try:
                raw=vm(self.challenge(),timeout=15)
            finally:
                thread.join(17)
            self.assertFalse(thread.is_alive())
            result=outcomes.get_nowait()
            if isinstance(result,BaseException):
                raise result
            self.assertEqual(result,outer.digest(raw))
            self.assertEqual(raw,public_raw(self.challenge()))
            self.assertEqual(collect.call_count,1)
        with outer.Journal(mac.root) as j:
            self.assertEqual(j.names(),{"intent.json","response.json"})
            self.assertEqual(j.read("response.json")["publicReceiptSha256"],outer.digest(raw))
        with self.assertRaises(outer.PerimeterRejected):
            vm(self.challenge(),timeout=15)
        with self.assertRaises(outer.PerimeterRejected):
            mac.serve(timeout=15)

    def test_unsigned_vm_challenge_never_calls_public_collector(self):
        vm_channel,mac_channel=self.channels()
        mac=exchange.MacPeer(self.scope,self.grant,mac_channel,self.signer,
                            lambda raw:self.sign("mac",raw),lambda:None,self.root)
        bad=exchange._signed_frame({"kind":"wrong"},b"bad signature")
        vm_channel.write(bad,time.monotonic()+5)
        with patch.object(exchange,"collect_public") as collect:
            with self.assertRaises(outer.PerimeterRejected):
                mac.serve(timeout=5)
            collect.assert_not_called()
        self.assertFalse(mac.root.exists())

    def test_public_transport_deadline_consumes_and_refuses_retry(self):
        vm_channel,_=self.channels()
        original=os.get_blocking(vm_channel.read_fd)
        with self.assertRaisesRegex(outer.PerimeterRejected,"deadline"):
            vm_channel.read(time.monotonic()-1)
        self.assertTrue(vm_channel.failed)
        self.assertEqual(os.get_blocking(vm_channel.read_fd),original)
        with self.assertRaisesRegex(outer.PerimeterRejected,"already failed"):
            vm_channel.read(time.monotonic()+1)

    def test_mac_public_verifier_requires_independent_public_bytes(self):
        operator,vm=b"operator fixture",b"vm fixture"
        with self.assertRaises(outer.PerimeterRejected):
            signatures.PinnedMacOpenSSHVerifier(operator,vm,
                operator_allowed_signers_sha256="0"*64,vm_allowed_signers_sha256=outer.digest(vm))
        verifier=signatures.PinnedMacOpenSSHVerifier(operator,vm,
                operator_allowed_signers_sha256=outer.digest(operator),
                vm_allowed_signers_sha256=outer.digest(vm))
        signature=b"-----BEGIN SSH SIGNATURE-----\nfixture\n-----END SSH SIGNATURE-----\n"
        with patch.object(signatures,"_verify_signature") as check:
            verifier.verify("vm",b"original",signature)
            check.assert_called_once_with("vm",b"original",signature,vm,directory=None)

    def test_expired_isolation_authority_is_only_usable_for_historical_review(self):
        self.now -= dt.timedelta(hours=3)
        self.start = stamp(self.now-dt.timedelta(minutes=5))
        self.stop = stamp(self.now+dt.timedelta(hours=1))
        self.p = self.protection_value()
        self.raw = outer.canonical(self.p)
        self.scope = self.scope_for(self.raw)
        self.evidence = protection.evidence_original(self.scope,self.raw,self.clover_capture())
        self.mac,self.vm,self.approval = self.originals()
        with self.assertRaises(outer.PerimeterRejected):
            self.bind()
        original = auth.bind_signed_round(self.scope,self.mac,self.vm,self.approval,self.signer,
            expected_ssh_host_key_sha256=self.ssh,expected_vm_instance_id="Sanq-AWS",now=self.now)
        admission = self.root/"admission"
        round_root = self.root/"round"
        with outer.Journal(admission,create=True) as j:
            j.append("00-bound-admission.json",auth._admission_record(self.scope,original))
        verifier = signatures.PinnedOpenSSHVerifier(
            operator_allowed_signers_sha256="1"*64,vm_allowed_signers_sha256="2"*64)
        with patch.object(verifier,"verify",side_effect=self.signer.verify), patch.object(
                entry,"_paths",return_value=(round_root,admission)):
            self.assertEqual(entry._historical_grant(self.scope,self.mac,self.vm,self.approval,
                             verifier,self.ssh),round_root)
        with self.assertRaises(outer.PerimeterRejected):
            auth.recheck_grant(self.scope,original,"isolate")

    def test_candidate_entries_remain_closed_before_live_operations(self):
        with patch.object(entry,"read_protection") as read:
            with self.assertRaisesRegex(outer.PerimeterRejected,"LIVE_WRITE_NOT_AUTHORIZED"):
                with entry.open_bound_session(self.scope,self.evidence,self.mac,self.vm,
                        self.approval,None,None,None,ssh_pin=self.ssh):
                    self.fail("live gate opened")
            with self.assertRaisesRegex(outer.PerimeterRejected,"LIVE_WRITE_NOT_AUTHORIZED"):
                entry.prepare_mac_peer(self.scope,self.raw,self.evidence,self.mac,self.vm,
                       self.approval,None,None,None,None,self.root,ssh_pin=self.ssh)
            read.assert_not_called()


if __name__ == "__main__":
    unittest.main()
