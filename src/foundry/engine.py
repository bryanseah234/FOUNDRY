"""Deterministic correlation and finding identity helpers."""

from dataclasses import asdict
from datetime import timedelta
import hashlib
import json
from typing import Mapping, Sequence

from .contracts import EvidenceEvent


def correlate(left: EvidenceEvent, right: EvidenceEvent, window: timedelta) -> str | None:
    """Return a verified join key only when the events are time-proximate."""
    if abs(left.event_time - right.event_time) > window:
        return None
    for key in sorted(left.verified_correlation_keys & right.verified_correlation_keys):
        value = getattr(left, key)
        if value and value == getattr(right, key):
            return f"{key}:{value}"
    return None


def finding_id(
    manifest: Mapping[str, object], policy: Mapping[str, object], evidence: Sequence[EvidenceEvent]
) -> str:
    """Hash canonical inputs so identical evidence yields the same finding ID."""
    payload = {
        "manifest": manifest,
        "policy": policy,
        "evidence": [
            {
                **asdict(event),
                "event_time": event.event_time.isoformat(),
                "ingested_at": event.ingested_at.isoformat(),
                "verified_correlation_keys": sorted(event.verified_correlation_keys),
            }
            for event in evidence
        ],
    }
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()
