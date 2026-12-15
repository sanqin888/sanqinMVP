"""R6-H exact historical SQL bytes; offline models, never execute these SQL files."""
import base64
import copy
import hashlib
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import release_contract as release
import install_minimal_executor as installer
import deployment_plan as plan
import migration_container as migration
import test_deployment_plan as fixtures
import test_deployment_plan_collector as forward_fixtures
import test_rollback_collector as rollback_fixtures

# Originals come from historical commits, not from the contract's own pins.
# Keep the exact bytes (including the final newline) in offline fixtures.
SQL_OBJECTS = {
    "original_loyalty": (
        "20260220230352_add_loyalty_account_update_at",
        "fdce723a203c8569aa06d64210cb0b3196adfc46",
        "7c26172a4ce38470f8495ac48609a71e76affebdc672998258c95ae4d4baa553", 1311,
        # Exact Git source: 39ed7048e04b0129df17679c76e5dd66df2058ec
        (
            "LyoKICBXYXJuaW5nczoKCiAgLSBBZGRlZCB0aGUgcmVxdWlyZWQgY29sdW1uIGB1cGRhdGVkQXRgIHRvIHRoZSBg"
            "TG95YWx0eUFjY291bnRgIHRhYmxlIHdpdGhvdXQgYSBkZWZhdWx0IHZhbHVlLiBUaGlzIGlzIG5vdCBwb3NzaWJs"
            "ZSBpZiB0aGUgdGFibGUgaXMgbm90IGVtcHR5LgoKKi8KLS0gQWx0ZXJUYWJsZQpBTFRFUiBUQUJMRSAiQWNjb3Vu"
            "dGluZ1RyYW5zYWN0aW9uIiBBREQgQ09MVU1OICAgICAidmVyc2lvbiIgSU5URUdFUiBOT1QgTlVMTCBERUZBVUxU"
            "IDE7CgotLSBBbHRlclRhYmxlIChMb3lhbHR5QWNjb3VudCkgLSBzYWZlIGZvciBub24tZW1wdHkgdGFibGUKQUxU"
            "RVIgVEFCTEUgIkxveWFsdHlBY2NvdW50IgogIEFERCBDT0xVTU4gInVwZGF0ZWRBdCIgVElNRVNUQU1QKDMpIERF"
            "RkFVTFQgQ1VSUkVOVF9USU1FU1RBTVA7CgotLSBiYWNrZmlsbCBleGlzdGluZyByb3dzIChpbiBjYXNlIERCIHN0"
            "b3JlcyBOVUxMIHNvbWVob3cpClVQREFURSAiTG95YWx0eUFjY291bnQiClNFVCAidXBkYXRlZEF0IiA9IENVUlJF"
            "TlRfVElNRVNUQU1QCldIRVJFICJ1cGRhdGVkQXQiIElTIE5VTEw7CgotLSBtYWtlIGl0IHJlcXVpcmVkCkFMVEVS"
            "IFRBQkxFICJMb3lhbHR5QWNjb3VudCIKICBBTFRFUiBDT0xVTU4gInVwZGF0ZWRBdCIgU0VUIE5PVCBOVUxMOwoK"
            "LS0gQ3JlYXRlVGFibGUKQ1JFQVRFIFRBQkxFICJBbmFseXRpY3NFdmVudCIgKAogICAgImlkIiBVVUlEIE5PVCBO"
            "VUxMLAogICAgImV2ZW50TmFtZSIgVEVYVCBOT1QgTlVMTCwKICAgICJzb3VyY2UiIFRFWFQgTk9UIE5VTEwgREVG"
            "QVVMVCAnd2ViJywKICAgICJsb2NhbGUiIFRFWFQsCiAgICAicGF0aCIgVEVYVCwKICAgICJ1c2VyQWdlbnQiIFRF"
            "WFQsCiAgICAiaXBBZGRyZXNzIiBURVhULAogICAgInBheWxvYWQiIEpTT05CLAogICAgIm9jY3VycmVkQXQiIFRJ"
            "TUVTVEFNUCgzKSBOT1QgTlVMTCBERUZBVUxUIENVUlJFTlRfVElNRVNUQU1QLAogICAgImNyZWF0ZWRBdCIgVElN"
            "RVNUQU1QKDMpIE5PVCBOVUxMIERFRkFVTFQgQ1VSUkVOVF9USU1FU1RBTVAsCgogICAgQ09OU1RSQUlOVCAiQW5h"
            "bHl0aWNzRXZlbnRfcGtleSIgUFJJTUFSWSBLRVkgKCJpZCIpCik7CgotLSBDcmVhdGVJbmRleApDUkVBVEUgSU5E"
            "RVggIkFuYWx5dGljc0V2ZW50X2V2ZW50TmFtZV9vY2N1cnJlZEF0X2lkeCIgT04gIkFuYWx5dGljc0V2ZW50Iigi"
            "ZXZlbnROYW1lIiwgIm9jY3VycmVkQXQiKTsKCi0tIENyZWF0ZUluZGV4CkNSRUFURSBJTkRFWCAiQW5hbHl0aWNz"
            "RXZlbnRfb2NjdXJyZWRBdF9pZHgiIE9OICJBbmFseXRpY3NFdmVudCIoIm9jY3VycmVkQXQiKTsK"
        )),
    "current_loyalty": (
        "20260220230352_add_loyalty_account_update_at",
        "b15fdc6ca6ba2f831554c9038f4127d9816ab6e3",
        "2be4cd11b8833ac023f949b3b2ea262cdc8498182ca51668df7c2c5af6922acd", 1314,
        # Exact Git source: ff5be8d5f3fefe2b30861fe59c1b859e110ce3b8
        (
            "LyoKICBXYXJuaW5nczoKCiAgLSBBZGRlZCB0aGUgcmVxdWlyZWQgY29sdW1uIGB1cGRhdGVkQXRgIHRvIHRoZSBg"
            "TG95YWx0eUFjY291bnRgIHRhYmxlIHdpdGhvdXQgYSBkZWZhdWx0IHZhbHVlLiBUaGlzIGlzIG5vdCBwb3NzaWJs"
            "ZSBpZiB0aGUgdGFibGUgaXMgbm90IGVtcHR5LgoKKi8KLS0gQWx0ZXJUYWJsZQpBTFRFUiBUQUJMRSAiQWNjb3Vu"
            "dGluZ1RyYW5zYWN0aW9uIiBBREQgQ09MVU1OICAgICAidmVyc2lvbiIgSU5URUdFUiBOT1QgTlVMTCBERUZBVUxU"
            "IDE7CgotLSBBbHRlclRhYmxlIChMb3lhbHR5QWNjb3VudCkgLSBzYWZlIGZvciBub24tZW1wdHkgdGFibGUKQUxU"
            "RVIgVEFCTEUgIkxveWFsdHlBY2NvdW50IgogIEFERCBDT0xVTU4gInVwZGF0ZWRBdCIgVElNRVNUQU1QKDMpIERF"
            "RkFVTFQgQ1VSUkVOVF9USU1FU1RBTVA7CgotLSBiYWNrZmlsbCBleGlzdGluZyByb3dzIChpbiBjYXNlIERCIHN0"
            "b3JlcyBOVUxMIHNvbWVob3cpClVQREFURSAiTG95YWx0eUFjY291bnQiClNFVCAidXBkYXRlZEF0IiA9IENVUlJF"
            "TlRfVElNRVNUQU1QCldIRVJFICJ1cGRhdGVkQXQiIElTIE5VTEw7CgotLSBtYWtlIGl0IHJlcXVpcmVkCkFMVEVS"
            "IFRBQkxFICJMb3lhbHR5QWNjb3VudCIKICBBTFRFUiBDT0xVTU4gInVwZGF0ZWRBdCIgU0VUIE5PVCBOVUxMOwoK"
            "LS0gQ3JlYXRlVGFibGUKQ1JFQVRFIFRBQkxFICJBbmFseXRpY3NFdmVudCIgKAogICJpZCIgVVVJRCBOT1QgTlVM"
            "TCBERUZBVUxUIGdlbl9yYW5kb21fdXVpZCgpLAogICJldmVudE5hbWUiIFRFWFQgTk9UIE5VTEwsCiAgInNvdXJj"
            "ZSIgVEVYVCBOT1QgTlVMTCBERUZBVUxUICd3ZWInLAogICJsb2NhbGUiIFRFWFQsCiAgInBhdGgiIFRFWFQsCiAg"
            "InVzZXJBZ2VudCIgVEVYVCwKICAiaXBBZGRyZXNzIiBURVhULAogICJwYXlsb2FkIiBKU09OQiwKICAib2NjdXJy"
            "ZWRBdCIgVElNRVNUQU1QKDMpIE5PVCBOVUxMIERFRkFVTFQgQ1VSUkVOVF9USU1FU1RBTVAsCiAgImNyZWF0ZWRB"
            "dCIgVElNRVNUQU1QKDMpIE5PVCBOVUxMIERFRkFVTFQgQ1VSUkVOVF9USU1FU1RBTVAsCiAgQ09OU1RSQUlOVCAi"
            "QW5hbHl0aWNzRXZlbnRfcGtleSIgUFJJTUFSWSBLRVkgKCJpZCIpCik7CgotLSBDcmVhdGVJbmRleApDUkVBVEUg"
            "SU5ERVggIkFuYWx5dGljc0V2ZW50X2V2ZW50TmFtZV9vY2N1cnJlZEF0X2lkeCIgT04gIkFuYWx5dGljc0V2ZW50"
            "IigiZXZlbnROYW1lIiwgIm9jY3VycmVkQXQiKTsKCi0tIENyZWF0ZUluZGV4CkNSRUFURSBJTkRFWCAiQW5hbHl0"
            "aWNzRXZlbnRfb2NjdXJyZWRBdF9pZHgiIE9OICJBbmFseXRpY3NFdmVudCIoIm9jY3VycmVkQXQiKTsK"
        )),
    "correction_loyalty": (
        "20260303200631_add_payment_total_cents",
        "977fe5635a370a0aee5794b9dfe0fecd309e3479",
        "ecd3b316d096458832e9d91f0335d251030b2cb57dd0bc2ed9a7c35447098ce5", 243,
        # Exact Git source: ff5be8d5f3fefe2b30861fe59c1b859e110ce3b8
        (
            "LS0gQWx0ZXJUYWJsZQpBTFRFUiBUQUJMRSAiQW5hbHl0aWNzRXZlbnQiIEFMVEVSIENPTFVNTiAiaWQiIERST1Ag"
            "REVGQVVMVDsKCi0tIEFsdGVyVGFibGUKQUxURVIgVEFCTEUgIk9yZGVyIiBBREQgQ09MVU1OICAgICAiY3JlZGl0"
            "Q2FyZFN1cmNoYXJnZUNlbnRzIiBJTlRFR0VSIE5PVCBOVUxMIERFRkFVTFQgMCwKQUREIENPTFVNTiAgICAgInBh"
            "eW1lbnRUb3RhbENlbnRzIiBJTlRFR0VSIE5PVCBOVUxMIERFRkFVTFQgMDsK"
        )),
    "original_uber": (
        "20260403220018_add_uber_item_price_adjustment_percent",
        "183d432fe57e23fb810ce9b8171e95538ae7b0dd",
        "1c2c6fed81c684cad4a6fd5b226d062883442ae6dc78119d963fb4eadffd9b2e", 194,
        # Exact Git source: be4813af6771fd6a088de236f87a0ccb84cc4bed
        (
            "LS0gQWx0ZXJUYWJsZQpBTFRFUiBUQUJMRSAiVWJlckl0ZW1DaGFubmVsQ29uZmlnIiBBREQgQ09MVU1OICAgICAi"
            "aXNQcmljZU92ZXJyaWRkZW4iIEJPT0xFQU4gTk9UIE5VTEwgREVGQVVMVCBmYWxzZSwKQUREIENPTFVNTiAgICAg"
            "InByaWNlQWRqdXN0bWVudFBlcmNlbnQiIERPVUJMRSBQUkVDSVNJT04gTk9UIE5VTEwgREVGQVVMVCAwOwo="
        )),
    "current_uber": (
        "20260403220018_add_uber_item_price_adjustment_percent",
        "3269685ed1be943e5647116d6b8635c529a9fd63",
        "606cb4497b95d91ae7bbacaf45e8118717ea3b2d77dd4a8b68df9d1dadff8ef5", 193,
        # Exact Git source: ff5be8d5f3fefe2b30861fe59c1b859e110ce3b8
        (
            "LS0gQWx0ZXJUYWJsZQpBTFRFUiBUQUJMRSAiVWJlckl0ZW1DaGFubmVsQ29uZmlnIiBBREQgQ09MVU1OICAgICAi"
            "aXNQcmljZU92ZXJyaWRkZW4iIEJPT0xFQU4gTk9UIE5VTEwgREVGQVVMVCBmYWxzZSwKQUREIENPTFVNTiAgICAg"
            "InByaWNlQWRqdXN0bWVudFBlcmNlbnQiIERPVUJMRSBQUkVDSVNJT04gTk9UIE5VTEwgREVGQVVMVCAwOw=="
        )),
    "correction_uber": (
        "20260403232838_revert_uber_item_price_adjustment_percent",
        "1984f653786866b8702554c38f53c931466fe63f",
        "b3e2541cdbba79efdfb25d93dd6867164b451573c242513cbdb50920a63ce9ff", 418,
        # Exact Git source: ff5be8d5f3fefe2b30861fe59c1b859e110ce3b8
        (
            "LyoKICBXYXJuaW5nczoKCiAgLSBZb3UgYXJlIGFib3V0IHRvIGRyb3AgdGhlIGNvbHVtbiBgaXNQcmljZU92ZXJy"
            "aWRkZW5gIG9uIHRoZSBgVWJlckl0ZW1DaGFubmVsQ29uZmlnYCB0YWJsZS4gQWxsIHRoZSBkYXRhIGluIHRoZSBj"
            "b2x1bW4gd2lsbCBiZSBsb3N0LgogIC0gWW91IGFyZSBhYm91dCB0byBkcm9wIHRoZSBjb2x1bW4gYHByaWNlQWRq"
            "dXN0bWVudFBlcmNlbnRgIG9uIHRoZSBgVWJlckl0ZW1DaGFubmVsQ29uZmlnYCB0YWJsZS4gQWxsIHRoZSBkYXRh"
            "IGluIHRoZSBjb2x1bW4gd2lsbCBiZSBsb3N0LgoKKi8KLS0gQWx0ZXJUYWJsZQpBTFRFUiBUQUJMRSAiVWJlckl0"
            "ZW1DaGFubmVsQ29uZmlnIiBEUk9QIENPTFVNTiAiaXNQcmljZU92ZXJyaWRkZW4iLApEUk9QIENPTFVNTiAicHJp"
            "Y2VBZGp1c3RtZW50UGVyY2VudCI7Cg=="
        )),
}

LOYALTY = "20260220230352_add_loyalty_account_update_at"
LOYALTY_CORRECTION = "20260303200631_add_payment_total_cents"
UBER = "20260403220018_add_uber_item_price_adjustment_percent"
UBER_CORRECTION = "20260403232838_revert_uber_item_price_adjustment_percent"
ROLLED_BACK = {"name": "20260905145500_add_order_user_stable_id",
               "sha256": "3c9648da938290a7405fefa3a42616083d702dd93f620ac65c61bc3a0a6345bc",
               "state": "rolled-back"}
PREFIX = "/repos/" + release.REPOSITORY


class HistoricalMigrationContractTests(unittest.TestCase):
    def setUp(self):
        self.objects, current, old = {}, {}, {}
        for label, (name, blob, checksum, size, encoded) in SQL_OBJECTS.items():
            raw = base64.b64decode(encoded, validate=True)
            self.assertEqual(len(raw), size)
            self.assertEqual(hashlib.sha256(raw).hexdigest(), checksum)
            self.assertEqual(installer._object(raw), blob)
            self.objects[PREFIX + "/git/blobs/" + blob] = {
                "sha": blob, "size": size, "encoding": "base64", "content": encoded}
            if label.startswith("original_"):
                old[name] = checksum
            else:
                current[name] = raw
        self.inventory = plan.migration_inventory(current)
        self.history = [
            {"name": row["name"], "sha256": old.get(row["name"], row["sha256"]), "state": "applied"}
            for row in self.inventory] + [dict(ROLLED_BACK)]
        self.by_name = {row["name"]: row for row in self.inventory}
        self.applied = {row["name"]: row["sha256"] for row in self.history if row["state"] == "applied"}

    def arguments(self, inventory=None, history=None, pending=None):
        result = fixtures.inputs()
        result.update(inventory=self.inventory if inventory is None else inventory,
                      history=self.history if history is None else history,
                      pending=[] if pending is None else pending)
        return result

    def routes(self, source=fixtures.NEW):
        return {**copy.deepcopy(self.objects),
                PREFIX + "/git/commits/" + source: {"sha": source, "tree": {"sha": fixtures.TREE}},
                PREFIX + "/git/trees/" + fixtures.TREE + "?recursive=1": fixtures.git_tree(self.inventory)}

    def test_exact_original_rows_and_current_source_bytes_pass_without_rewriting(self):
        before = copy.deepcopy((self.inventory, self.history))
        observed = installer._installation_migration_consistency(self.inventory, self.history)
        self.assertEqual(observed["historySha256"], installer._hash(installer._json(self.history)))
        self.assertEqual(observed["rolledBackRows"], 1)
        self.assertFalse(observed["databaseMigrationParityProven"])
        arguments = self.arguments()
        raw = plan.create_plan(created_at=fixtures.NOW, **arguments)
        identity = json.loads(raw)["planId"]
        value = plan.validate_plan(raw, identity)
        self.assertEqual(value["migrationHistory"], self.history)
        self.assertEqual(value["migrationInventory"], self.inventory)
        self.assertEqual(value["pendingMigrations"], [])
        self.assertFalse(value["canExecute"])
        plan.assert_same_observations(raw, identity, observed_at=fixtures.NOW, **arguments)
        self.assertEqual((self.inventory, self.history), before)

    def test_equal_checksums_on_fresh_database_do_not_use_historical_fetches(self):
        history = [{"name": item["name"], "sha256": item["sha256"], "state": "applied"}
                   for item in self.inventory]
        installer._installation_migration_consistency(self.inventory, history)
        plan.create_plan(created_at=fixtures.NOW, **self.arguments(history=history))
        fetch = Mock(side_effect=AssertionError("ordinary equality must not fetch old blobs"))
        release.verify_historical_migration_objects(
            self.by_name, {row["name"]: row["sha256"] for row in history}, fetch)
        fetch.assert_not_called()

    def test_exact_source_authenticates_all_inventory_and_six_historical_objects(self):
        fetch = Mock(side_effect=self.routes().__getitem__)
        result = installer._installation_migration_source(fixtures.NEW, self.inventory, self.history, fetch=fetch)
        self.assertTrue(result["gitMigrationObjectsMatched"])
        self.assertFalse(result["databaseMigrationParityProven"])
        self.assertFalse(result["canExecute"])
        self.assertEqual(fetch.call_count, 2 + len(self.inventory) + 6)
        for key in self.objects:
            self.assertIn(key, [call.args[0] for call in fetch.call_args_list])

    def test_historical_blob_identity_encoding_and_bytes_must_match(self):
        key = PREFIX + "/git/blobs/" + SQL_OBJECTS["original_loyalty"][1]
        for change in ({"sha": "0" * 40}, {"size": True}, {"size": 1312},
                       {"encoding": "utf-8"}, {"content": "!!!!"},
                       {"content": base64.b64encode(b"x" * 1311).decode()}):
            routes = self.routes()
            routes[key].update(change)
            with self.subTest(change=change), self.assertRaises(release.ReleaseContractError):
                installer._installation_migration_source(fixtures.NEW, self.inventory, self.history,
                                                         fetch=routes.__getitem__)

    def test_wrong_identities_or_unapplied_corrections_block_both_readers(self):
        cases = []
        for name, changes in ((LOYALTY, {"gitBlobSha": "f" * 40}),
                              (LOYALTY, {"bytes": 1315}),
                              (UBER, {"sha256": "f" * 64}),
                              (LOYALTY_CORRECTION, {"gitBlobSha": "f" * 40}),
                              (UBER_CORRECTION, {"sha256": "f" * 64})):
            inventory = copy.deepcopy(self.inventory)
            next(row for row in inventory if row["name"] == name).update(changes)
            cases.append((name, inventory, self.history))
        for name, changes in ((LOYALTY, {"sha256": "f" * 64}),
                              (UBER, {"sha256": "f" * 64}),
                              (LOYALTY_CORRECTION, {"state": "rolled-back"}),
                              (UBER_CORRECTION, {"sha256": "f" * 64}),
                              (UBER_CORRECTION, {"state": "failed"})):
            history = copy.deepcopy(self.history)
            next(row for row in history if row["name"] == name).update(changes)
            cases.append((name, self.inventory, history))
        cases += [("missing correction", self.inventory, [row for row in self.history
                   if row["name"] != UBER_CORRECTION]),
                  ("duplicate", self.inventory, self.history + [dict(self.history[0])]),
                  ("unknown", self.inventory, self.history + [
                      {"name": "999_unknown", "sha256": "e" * 64, "state": "applied"}])]
        for label, inventory, history in cases:
            with self.subTest(label=label):
                with self.assertRaises(release.ReleaseContractError):
                    installer._installation_migration_consistency(inventory, history)
                with self.assertRaises(release.ReleaseContractError):
                    plan.create_plan(created_at=fixtures.NOW, **self.arguments(inventory, history))

    def test_correction_pending_with_correct_pending_list_still_blocks(self):
        # Use a complete applied prefix, with the correction genuinely pending.
        history = [row for row in self.history if row["name"] != UBER_CORRECTION]
        pending = [{key: self.by_name[UBER_CORRECTION][key] for key in ("name", "sha256")}]
        with self.assertRaisesRegex(release.ReleaseContractError, "applied migration missing, modified or duplicated"):
            plan.create_plan(created_at=fixtures.NOW, **self.arguments(history=history, pending=pending))

    def test_live_migration_observer_rechecks_historical_blobs_and_raw_history(self):
        api_id, db_id = "a" * 64, "b" * 64
        pair = {"sanq-api": {"ref": "model", "digest": "sha256:" + "c" * 64}}
        docker = {"containers": {"api": {"containerId": api_id}, "db": {"containerId": db_id}},
                  "currentImageSeal": {"images": pair}}
        database = {"database": "sanqin_db", "history": self.history}
        prerequisites = {"databaseIdentity": {"database": "sanqin_db"}, "databaseContainerId": db_id,
                         "migrationHistorySha256": installer._hash(installer._json(self.history))}
        routes = self.routes()
        calls = []

        def run(args):
            self.assertTrue(installer._runtime_observation_allowed(args))
            calls.append(args)
            if args == installer._installation_inventory_args(api_id):
                return json.dumps(self.inventory)
            self.assertEqual(args, installer._installation_history_args(db_id))
            return json.dumps(database)

        proof = {"sourceSha": fixtures.NEW, "images": pair, "ciRunId": 1}
        with patch.object(release, "verify_exact_candidate", return_value=proof):
            result = installer._installation_migration_snapshot(fixtures.NEW, docker, prerequisites, run,
                                                                  fetch=routes.__getitem__)
            self.assertTrue(result["databaseMigrationParityProven"])
            self.assertFalse(result["canExecute"])
            self.assertEqual(result["historySha256"], prerequisites["migrationHistorySha256"])
            self.assertEqual(len(calls), 4)
            original = PREFIX + "/git/blobs/" + SQL_OBJECTS["original_loyalty"][1]
            fetch_count = 0

            def drift(path):
                nonlocal fetch_count
                value = routes[path]
                if path == original:
                    fetch_count += 1
                    if fetch_count == 2:
                        return {**value, "content": "AAAA"}
                return value

            with self.assertRaises(release.ReleaseContractError):
                installer._installation_migration_snapshot(fixtures.NEW, docker, prerequisites, run, fetch=drift)
            self.assertEqual(fetch_count, 2)
            # Semantically compatible is not equal to the original history.
            changed = copy.deepcopy(self.history)
            next(row for row in changed if row["name"] == LOYALTY)["sha256"] = self.by_name[LOYALTY]["sha256"]
            database["history"] = changed
            with self.assertRaisesRegex(release.ReleaseContractError, "database history changed"):
                installer._installation_migration_snapshot(fixtures.NEW, docker, prerequisites, run,
                                                           fetch=routes.__getitem__)

    def test_new_pending_sql_is_not_absorbed_by_historical_contract(self):
        pending = plan.migration_inventory({"20261214000000_future": b"SELECT 1;\n"})[0]
        inventory = self.inventory + [pending]
        row = {key: pending[key] for key in ("name", "sha256")}
        with self.assertRaisesRegex(release.ReleaseContractError, "pending migrations"):
            installer._installation_migration_consistency(inventory, self.history)
        raw = plan.create_plan(created_at=fixtures.NOW, **self.arguments(inventory, pending=[row]))
        value = json.loads(raw)
        review = plan.sql_review(raw, value["planId"])
        self.assertEqual(review["migrations"], [pending])
        self.assertTrue(review["requiresExplicitApproval"])
        after = self.history + [{**row, "state": "applied"}]
        migration.assert_applied_history(value, after)
        changed = copy.deepcopy(after)
        next(item for item in changed if item["name"] == LOYALTY)["sha256"] = self.by_name[LOYALTY]["sha256"]
        with self.assertRaises(release.ReleaseContractError):
            migration.assert_applied_history(value, changed)

    def test_unknown_newline_change_is_not_a_compatibility_rule(self):
        raw = b"SELECT 2;\n"
        inventory = plan.migration_inventory({"20261214000000_unknown": raw})
        history = [{"name": inventory[0]["name"], "sha256": hashlib.sha256(raw.rstrip()).hexdigest(),
                    "state": "applied"}]
        with self.assertRaises(release.ReleaseContractError):
            installer._installation_migration_consistency(inventory, history)
        with self.assertRaises(release.ReleaseContractError):
            plan.create_plan(created_at=fixtures.NOW, **self.arguments(inventory, history))

    def test_forward_collector_reauthenticates_exception_and_preserves_history(self):
        case = forward_fixtures.CollectorFlowTests("test_exact_plan_has_original_proofs_and_no_business_mutation")
        case.setUp()
        self.addCleanup(case.doCleanups)
        case.probe.return_value = self.inventory
        case.history.return_value = self.history
        case.responses.update(self.routes())
        raw = case.collect()
        value = plan.validate_plan(raw, json.loads(raw)["planId"])
        self.assertEqual(value["migrationHistory"], self.history)
        self.assertEqual(value["pendingMigrations"], [])
        self.assertEqual(sum("/git/blobs/" in call.args[0] for call in case.fetch.call_args_list), 6)
        case.responses[PREFIX + "/git/blobs/" + SQL_OBJECTS["original_uber"][1]]["content"] = "AAAA"
        with self.assertRaises(release.ReleaseContractError):
            case.collect()

    def test_rollback_collector_reauthenticates_and_preserves_exact_target_prefix(self):
        case = rollback_fixtures.RollbackCollectorTests("test_exact_previous_both_sql_sources_and_no_health_or_application_mutation")
        case.setUp()
        self.addCleanup(case.doCleanups)
        case.values["inventory"] = self.inventory
        case.values["history"] = self.history
        case.review.target_inventory = copy.deepcopy(self.inventory)
        case.history.return_value = self.history
        case.responses.update(self.routes())
        tree = fixtures.git_tree(case.review.target_inventory)
        tree["sha"] = "d" * 40
        case.responses[PREFIX + "/git/trees/" + "d" * 40 + "?recursive=1"] = tree
        raw = case.collect(cache_images=False)
        value = plan.validate_rollback_review(raw, json.loads(raw)["planId"])
        self.assertEqual(value["migrationHistory"], self.history)
        self.assertEqual(value["targetMigrationInventory"], self.inventory)
        self.assertFalse(plan.rollback_review_summary(raw, value["planId"])["databaseCompatibilityProven"])
        self.assertEqual(sum("/git/blobs/" in call.args[0] for call in case.fetch.call_args_list), 6)
        case.review.target_inventory = copy.deepcopy(self.inventory)
        case.review.target_inventory[0]["sha256"] = "f" * 64
        with self.assertRaisesRegex(release.ReleaseContractError, "unchanged source prefix"):
            case.collect(cache_images=False)


if __name__ == "__main__":
    unittest.main()
