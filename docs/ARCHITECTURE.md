# Architecture

## Purpose

FOUNDRY accepts credible leads—external indicators, analyst questions, suspicious patterns, incident lessons, and coverage gaps—and also performs scheduled coverage campaigns. Its first campaign family is enterprise data exfiltration.

## Runtime flow

```text
source connectors
  -> provenance-aware normalisation
  -> deterministic micro-playbook runners
  -> scenario-playbook orchestration and correlation
  -> hunt case + append-only evidence ledger
  -> routing policy
       -> ServiceNow ticket
       -> analyst review queue
       -> ledger only
```

The AI may retrieve cited threat intelligence, explain evidence, correlate authorised results, and propose improvements. It must not decide raw query matches: those belong to versioned deterministic playbooks.

## Core records

| Record | Required purpose |
|---|---|
| Evidence event | Normalised fields plus original source, event identity, ingestion time, content hash, and integrity state. |
| Coverage row | ATT&CK version, technique/sub-technique, source, state, supporting evidence, and owner. |
| Micro-playbook | Technique x source eligibility, query, time window, thresholds, output schema, test set, and version. |
| Scenario playbook | Ordered/conditional orchestration of approved micro-playbooks around an attack objective. |
| Finding | Deterministic predicate result, evidence links, correlation explanation, confidence, and case grouping key. |
| Transition | Immutable record of validation, promotion, rollback, policy version, and actor/service identity. |

### Evidence envelope

Each normalised event preserves `source_system`, `source_record_id` when provided,
source event time and timezone, ingestion time, source-native event type, raw-record
reference, mapping/provenance, and integrity state. `principal_ref`, `device_ref`,
`resource_ref`, `network_endpoint_ref`, and `activity_ref` are nullable: they must
never be inferred merely to make a correlation possible.

## Ingestion modes

Use event-driven delivery only after the owner confirms its tenant configuration,
permission, schema, and measurable lag. Otherwise use a bounded API pull with a
persisted cursor and overlapping windows for late arrivals; use a scheduled export
only when its timing is recorded separately from event time. A source without a
verified interface remains `no-telemetry` and may have a mock adapter, but no
production-coverage claim.

## Correlation rule

Never join records on hostname alone. A correlation requires time proximity plus an additional suitable attribute such as a device identifier, user, session, destination, cloud principal, cluster, or institution. Every output must state its join basis and confidence.

## Safety boundary

FOUNDRY is read-only with respect to monitored systems. Its only external workflow action is a configurable, idempotent ticket hand-off. A kill switch disables evaluation, promotion, and ticket emission while retaining access to prior evidence.
