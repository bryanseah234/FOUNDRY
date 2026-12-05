# Delivery roadmap

## Phase 0 — contracts and safety

- Pin the Enterprise ATT&CK version.
- Obtain source-owner confirmation and safe schema samples.
- Define data classification, retention, access, audit, and kill-switch ownership.
- Create the coverage matrix with explicit unknown/no-telemetry rows.

## Phase 1 — deterministic prototype

- Implement the normalised evidence schema and immutable ledger.
- Implement micro-playbook manifests and static validation.
- Build the generic enterprise data-exfiltration scenario.
- Add safe replay data and independent expected labels.

## Phase 2 — shadow and tuning

- Run configured playbooks in shadow mode.
- Measure correctness, duplicate suppression, evidence completeness, latency, and ticket volume.
- Tune only through immutable new versions and rerun held-out replay tests.

## Phase 3 — controlled activation

- Enable active monitoring only after approved quality thresholds and observation windows are met.
- Use `auto-ticket`, `review-then-ticket`, or `ledger-only` per playbook policy.
- Maintain rollback predicates, a kill switch, and periodic coverage reviews.

## Research backlog

- Complete official source contracts for all integrations.
- Curate public threat-intelligence references with confidence/provenance tiers.
- Build a licensed, structured fine-tuning dataset only after retrieval/replay baselines exist.
- Add scenario families beyond data exfiltration only after the first one passes evaluation.
