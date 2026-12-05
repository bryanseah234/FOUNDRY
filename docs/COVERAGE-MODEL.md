# Deterministic coverage model

The coverage universe is a pinned version of **Enterprise ATT&CK**. Each applicable technique/sub-technique x source pair has exactly one state:

| State | Meaning |
|---|---|
| `not-applicable` | The technique is out of scope for the asset/source, with a recorded reason. |
| `no-telemetry` | Required events or fields are absent, inaccessible, or unverified. |
| `telemetry-only` | Events exist but no validated hunt exists. |
| `huntable` | A deterministic read-only hunt is specified and tested. |
| `candidate-detection` | Detection logic exists but has not passed validation. |
| `tested-detection` | Replay validation passed; not necessarily live. |
| `deployed-detection` | Active monitoring passed required promotion gates. |
| `accepted-gap` | A documented risk owner accepted the gap and review date. |

Every row records the ATT&CK version, technique, source contract version, required event classes/fields, query or playbook version, evidence, owner, and review date. Missing or stale evidence fails closed; it cannot be promoted by an AI confidence score.

## Evidence-led completeness

Completeness does not mean that every technique has a detection. It means every applicable technique-source pair has an explicit, traceable state. This makes missing telemetry and unmeasured coverage visible instead of silently assuming protection.
