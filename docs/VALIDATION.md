# Validation, routing, and audit controls

## Lifecycle

```text
draft -> static validation -> replay validated -> shadow -> active -> retired
```

Each version has one state. Transition records are immutable and evaluated using a pinned policy version.

- Static validation checks schema, permissions, determinism, evidence links, and absence of source-system mutation.
- Replay validation uses safe historical/pseudonymised and synthetic data with independent expected labels.
- Shadow mode records prospective findings but does not emit tickets by default.
- Active mode requires a completed shadow window, minimum sample count, and a pre-approved policy version containing quality/safety gates. Per-playbook promotion may then be automatic; it cannot waive a gate.

Missing, stale, or indeterminate inputs fail closed. `retired` is terminal; reactivation needs a new version.

## Routing modes

| Mode | Behaviour |
|---|---|
| `auto-ticket` | Create an idempotent ticket for every eligible finding. |
| `review-then-ticket` | Place the finding in an authorised review queue first. |
| `ledger-only` | Preserve finding/evidence without a ticket. |

Routing applies to future findings only. It does not rewrite prior decisions. Use a stable idempotency key derived from playbook version, event identity, entity grouping, and time window.

## Required measures

Report TP, FP, FN, precision, recall, F1, duplicate-case rate, merge/split correlation error, evidence-link completeness, latency percentiles, and projected ticket volume. A metric with a zero denominator is undefined, not passing.

## Rollback and kill switch

A safety/integrity failure suspends evaluation and ticket emission. A quality breach returns the version to shadow. An authenticated, audited kill switch disables evaluation, promotion, and outbound routing while keeping the evidence ledger readable. It cannot block systems or make production changes.

Before automatic shadow-to-active promotion is enabled, the accountable SOC/rules-engineering owners must approve numeric thresholds, sample minima, observation windows, ticket-volume caps, routing exceptions, and the false-positive disposition taxonomy. Those are configuration inputs, not values inferred by an AI.

## Acceptance cases

1. A labelled positive produces the expected finding and evidence links.
2. Benign and near-match synthetic cases behave as expected.
3. Duplicate inputs create one routed case and record suppression.
4. Missing, stale, or hash-mismatched evidence prevents ticket emission.
5. Identical pinned inputs produce identical decisions.
6. Each routing mode has the specified, idempotent result.
7. Ledger export reproduces a finding, transition, and rollback decision.
