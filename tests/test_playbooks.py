from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from foundry.playbooks import can_activate, load_manifest, ticket_allowed


ROOT = Path(__file__).parents[1]
METRICS = {
    "labeled_positive_cases": 10,
    "labeled_negative_cases": 100,
    "shadow_findings": 20,
    "shadow_hours": 168,
    "precision": 0.95,
    "recall": 0.8,
    "ticket_rate_per_day": 2,
}
POLICY = {
    "automatic_promotion_enabled": True,
    "approved_by": "SOC rules owner",
    "approved_at": "2026-01-01T00:00:00Z",
    "minimum_labeled_positive_cases": 10,
    "minimum_labeled_negative_cases": 100,
    "minimum_shadow_findings": 20,
    "minimum_shadow_hours": 168,
    "minimum_precision": 0.9,
    "minimum_recall": 0.75,
    "maximum_ticket_rate_per_day": 3,
    "ticket_route": "review-then-ticket",
}


class PlaybookTests(unittest.TestCase):
    def test_all_micro_manifests_have_the_required_contract(self):
        paths = sorted((ROOT / "playbooks" / "micro").glob("*.json"))
        self.assertEqual(len(paths), 8)
        for path in paths:
            self.assertEqual(load_manifest(path)["type"], "micro")

    def test_no_telemetry_cannot_activate(self):
        manifest = load_manifest(ROOT / "playbooks" / "micro" / "weborion-t1041.json")
        self.assertFalse(can_activate(manifest, POLICY, METRICS))

    def test_approved_measured_candidate_can_activate(self):
        manifest = load_manifest(ROOT / "playbooks" / "micro" / "crowdstrike-t1560-001.json")
        self.assertTrue(can_activate(manifest, POLICY, METRICS))
        self.assertFalse(can_activate(manifest, {**POLICY, "approved_by": None}, METRICS))

    def test_shadow_cannot_ticket_without_versioned_exception(self):
        manifest = load_manifest(ROOT / "playbooks" / "micro" / "crowdstrike-t1560-001.json")
        self.assertFalse(ticket_allowed(manifest, "shadow"))
        self.assertTrue(ticket_allowed({**manifest, "shadow_ticket_exception": True}, "shadow"))
