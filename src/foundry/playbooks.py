"""Manifest validation and promotion/routing gates; no source calls are made here."""

import json
from pathlib import Path
from typing import Mapping

from .contracts import CoverageState


REQUIRED_MICRO_FIELDS = {"id", "version", "type", "technique", "source", "coverage_state", "eligibility", "query", "evidence_output"}
REQUIRED_POLICY_FIELDS = {
    "automatic_promotion_enabled", "approved_by", "approved_at",
    "minimum_labeled_positive_cases", "minimum_labeled_negative_cases",
    "minimum_shadow_findings", "minimum_shadow_hours", "minimum_precision",
    "minimum_recall", "maximum_ticket_rate_per_day", "ticket_route",
}


def load_manifest(path: str | Path) -> dict[str, object]:
    manifest = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(manifest, dict) or not manifest.get("id") or not manifest.get("version"):
        raise ValueError("manifest requires id and version")
    if manifest.get("type") == "micro":
        missing = REQUIRED_MICRO_FIELDS - set(manifest)
        if missing:
            raise ValueError(f"micro manifest missing: {', '.join(sorted(missing))}")
        CoverageState(manifest["coverage_state"])
    return manifest


def can_activate(manifest: Mapping[str, object], policy: Mapping[str, object], metrics: Mapping[str, float]) -> bool:
    """Fail closed until an approved policy and every measurable gate pass."""
    if manifest.get("coverage_state") in {CoverageState.NO_TELEMETRY.value, CoverageState.TELEMETRY_ONLY.value}:
        return False
    if not REQUIRED_POLICY_FIELDS <= set(policy) or not policy.get("automatic_promotion_enabled"):
        return False
    if not policy.get("approved_by") or not policy.get("approved_at"):
        return False
    gate_pairs = (
        ("labeled_positive_cases", "minimum_labeled_positive_cases"),
        ("labeled_negative_cases", "minimum_labeled_negative_cases"),
        ("shadow_findings", "minimum_shadow_findings"),
        ("shadow_hours", "minimum_shadow_hours"),
        ("precision", "minimum_precision"),
        ("recall", "minimum_recall"),
    )
    try:
        return all(metrics[key] >= policy[threshold] for key, threshold in gate_pairs) and (
            metrics["ticket_rate_per_day"] <= policy["maximum_ticket_rate_per_day"]
        )
    except (KeyError, TypeError):
        return False


def ticket_allowed(manifest: Mapping[str, object], lifecycle_state: str) -> bool:
    if lifecycle_state == "shadow":
        return bool(manifest.get("shadow_ticket_exception") and manifest.get("version"))
    return lifecycle_state == "active" and manifest.get("ticket_route") in {"auto-ticket", "review-then-ticket"}
