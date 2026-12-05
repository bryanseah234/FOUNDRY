from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from foundry.contracts import CoverageState, EvidenceEvent
from foundry.engine import correlate, finding_id


def event(**overrides):
    values = {
        "source_system": "mock-source",
        "source_record_id": "record-1",
        "event_time": datetime(2026, 1, 1, 10, tzinfo=timezone.utc),
        "ingested_at": datetime(2026, 1, 1, 10, 1, tzinfo=timezone.utc),
        "raw_reference": "fixture://record-1",
        "integrity": "verified",
    }
    values.update(overrides)
    return EvidenceEvent(**values)


class ContractTests(unittest.TestCase):
    def test_coverage_states_are_fixed(self):
        self.assertEqual(CoverageState.NO_TELEMETRY.value, "no-telemetry")
        with self.assertRaises(ValueError):
            CoverageState("unknown")

    def test_hostname_alone_never_correlates(self):
        left = event(attributes={"hostname": "synthetic-host"})
        right = event(source_record_id="record-2", attributes={"hostname": "synthetic-host"})
        self.assertIsNone(correlate(left, right, timedelta(minutes=5)))

    def test_verified_reference_and_time_correlate(self):
        left = event(device_ref="device-1", verified_correlation_keys=frozenset({"device_ref"}))
        right = event(
            source_record_id="record-2", device_ref="device-1",
            verified_correlation_keys=frozenset({"device_ref"}),
        )
        self.assertEqual(correlate(left, right, timedelta(minutes=5)), "device_ref:device-1")

    def test_finding_id_is_deterministic(self):
        evidence = [event(device_ref="device-1")]
        manifest = {"id": "demo", "version": "1"}
        policy = {"version": "1"}
        self.assertEqual(finding_id(manifest, policy, evidence), finding_id(manifest, policy, evidence))

    def test_timezone_is_required(self):
        with self.assertRaises(ValueError):
            event(event_time=datetime(2026, 1, 1, 10))
