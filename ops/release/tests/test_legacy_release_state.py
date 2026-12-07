"""Bounded historical release-state compatibility, not new completion evidence."""
import hashlib
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import deployment_plan as plan
import install_minimal_executor as installer
import release_contract as release


HISTORICAL = {
    "schemaVersion": 1,
    "phase": "active",
    "current": "ff5be8d5f3fefe2b30861fe59c1b859e110ce3b8",
    "previous": "a84b72007e6b4e82c981101e56c897355757c0ff",
    "updatedAt": "2026-10-10T02:13:24.806537+00:00",
    "reason": "readiness-verified-after-startup-race",
}


def state_bytes(state):
    return (json.dumps(state, indent=2) + "\n").encode()


def install_observation(state, *, env=None, raw=None):
    return installer._installation_configuration_value({
        ".env": env if env is not None else (
            "SANQ_IMAGE_SHA=" + state["current"] + "\n").encode(),
        ".sanq-release-state.json": state_bytes(state) if raw is None else raw,
        ".sanq-backup-layout-activated": b"SANQ_BACKUP_LAYOUT_C4_V1\n",
    })


def rollback_observation(state, *, raw=None, current=None, previous=None, digest=None,
                         created_at="2026-12-07T17:40:33Z"):
    raw = state_bytes(state) if raw is None else raw
    return plan._rollback_state(
        raw,
        {"applicationSha": current if current is not None else state["current"],
         "releaseStateSha256": digest if digest is not None else hashlib.sha256(raw).hexdigest()},
        {"sourceSha": previous if previous is not None else state["previous"]},
        created_at,
    )


class LegacyReleaseStateTests(unittest.TestCase):
    def test_exact_historical_receipt_is_resolved_in_both_readers(self):
        self.assertEqual(install_observation(HISTORICAL), {
            "applicationSha": HISTORICAL["current"],
            "previousApplicationSha": HISTORICAL["previous"],
            "releaseStatePhase": "active",
        })
        self.assertEqual(rollback_observation(HISTORICAL), HISTORICAL)

    def test_legacy_reason_is_not_a_general_completion_reason(self):
        for changes in (
            {"current": "c" * 40}, {"previous": "d" * 40},
            {"updatedAt": "2026-10-10T02:13:25+00:00"},
            {"phase": "rolled-back"}, {"phase": "pending"},
            {"reason": "readiness-verified-after-startup-race "},
            {"reason": "readiness-verified-after-another-race"},
            {"schemaVersion": True}, {"schemaVersion": 2},
            {"extra": "unsupported"},
        ):
            state = {**HISTORICAL, **changes}
            with self.subTest(changes=changes):
                with self.assertRaises(release.ReleaseContractError):
                    install_observation(state)
                with self.assertRaises(release.ReleaseContractError):
                    rollback_observation(state)

    def test_legacy_record_does_not_bypass_environment_or_rollback_binding(self):
        for env in (
            b"SANQ_IMAGE_SHA=" + b"c" * 40 + b"\n",
            ("SANQ_IMAGE_SHA=" + HISTORICAL["current"] + "\n").encode() * 2,
        ):
            with self.assertRaises(release.ReleaseContractError):
                install_observation(HISTORICAL, env=env)
        for kwargs in (
            {"current": "c" * 40}, {"previous": "d" * 40},
            {"digest": "0" * 64},
            {"created_at": "2026-10-10T02:13:24Z"},
        ):
            with self.subTest(kwargs=kwargs), self.assertRaises(release.ReleaseContractError):
                rollback_observation(HISTORICAL, **kwargs)

    def test_offset_is_allowed_only_for_release_state_timestamps(self):
        state = {**HISTORICAL, "reason": "readiness-verified"}
        self.assertEqual(rollback_observation(state), state)
        with self.assertRaises(release.ReleaseContractError):
            plan._utc(state["updatedAt"])
        for invalid in ("2026-10-10T02:13:24+01:00", "2026-10-10T02:13:24",
                        "2026-02-30T02:13:24+00:00", "2026-10-10T02:13:24Z+00:00",
                        "2026-10-10T02:13:24.1234567+00:00", True):
            with self.subTest(invalid=invalid), self.assertRaises(release.ReleaseContractError):
                rollback_observation({**state, "updatedAt": invalid})

    def test_duplicate_keys_still_rejected(self):
        raw = state_bytes(HISTORICAL).replace(
            b'"schemaVersion": 1,', b'"schemaVersion": 1, "schemaVersion": 1,')
        for reader in (install_observation, rollback_observation):
            with self.assertRaises((ValueError, release.ReleaseContractError)):
                reader(HISTORICAL, raw=raw)

    def test_canonical_completion_reasons_still_work_for_other_releases(self):
        for phase, reason in (("active", "readiness-verified"),
                              ("rolled-back", "rollback-verified")):
            state = {**HISTORICAL, "current": "c" * 40, "previous": "d" * 40,
                     "updatedAt": "2026-12-01T00:00:00Z", "phase": phase, "reason": reason}
            self.assertEqual(install_observation(state)["releaseStatePhase"], phase)
            self.assertEqual(rollback_observation(state), state)


if __name__ == "__main__":
    unittest.main()
