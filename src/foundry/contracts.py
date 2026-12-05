"""Normalized, immutable evidence contracts."""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Mapping


class CoverageState(str, Enum):
    NOT_APPLICABLE = "not-applicable"
    NO_TELEMETRY = "no-telemetry"
    TELEMETRY_ONLY = "telemetry-only"
    HUNTABLE = "huntable"
    CANDIDATE_DETECTION = "candidate-detection"
    TESTED_DETECTION = "tested-detection"
    DEPLOYED_DETECTION = "deployed-detection"
    ACCEPTED_GAP = "accepted-gap"


@dataclass(frozen=True)
class EvidenceEvent:
    source_system: str
    source_record_id: str | None
    event_time: datetime
    ingested_at: datetime
    raw_reference: str
    integrity: str
    principal_ref: str | None = None
    device_ref: str | None = None
    resource_ref: str | None = None
    network_endpoint_ref: str | None = None
    activity_ref: str | None = None
    verified_correlation_keys: frozenset[str] = field(default_factory=frozenset)
    attributes: Mapping[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.source_system.strip() or not self.raw_reference.strip():
            raise ValueError("source_system and raw_reference are required")
        if self.event_time.tzinfo is None or self.ingested_at.tzinfo is None:
            raise ValueError("event_time and ingested_at must include a timezone")
        valid = {
            "principal_ref", "device_ref", "resource_ref",
            "network_endpoint_ref", "activity_ref",
        }
        if not self.verified_correlation_keys <= valid:
            raise ValueError("verified correlation keys must be normalized references")
