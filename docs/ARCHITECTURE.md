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

## Correlation rule

Never join records on hostname alone. A correlation requires time proximity plus an additional suitable attribute such as a device identifier, user, session, destination, cloud principal, cluster, or institution. Every output must state its join basis and confidence.

## Safety boundary

FOUNDRY is read-only with respect to monitored systems. Its only external workflow action is a configurable, idempotent ticket hand-off. A kill switch disables evaluation, promotion, and ticket emission while retaining access to prior evidence.
