# SPEC: FOUNDRY MVP foundation

## §G Goals

- G1: Provide a runnable, public-safe MVP foundation for deterministic Enterprise ATT&CK coverage, source-aware micro-playbooks, a generic data-exfiltration scenario, and an append-only evidence ledger.
- G2: Make source-owner requirements and promotion/routing governance reviewable without claiming tenant-specific telemetry or automatically changing monitored systems.

## §C Contracts

| ID | Contract |
|---|---|
| C1 | `EvidenceEvent` preserves source identity, original event/ingestion time, raw reference, integrity state, and explicitly nullable correlation fields. |
| C2 | `CoverageState` is one of the documented fixed states; unknown source capability cannot become coverage. |
| C3 | A micro-playbook manifest has an ATT&CK technique, source, eligibility predicate, deterministic query metadata, evidence output, and version. |
| C4 | The ledger only appends records and retrieves them in append order; it never overwrites a record. |
| C5 | A promotion policy rejects activation when its approval or measurable gates are incomplete. |

## §I Invariants

- V1: No code path issues a source-system write, containment action, or production rule change.
- V2: A correlation cannot be emitted from hostname alone; it needs time proximity and a second verified key.
- V3: Each source-to-coverage claim carries an explicit coverage state; `no-telemetry` and `telemetry-only` cannot be promoted automatically.
- V4: Identical manifest, policy, and input evidence produce an identical finding identity.
- V5: A ledger record, including a routing or rollback record, remains immutable after append.
- V6: Shadow mode does not create a ticket without an explicit, versioned exception.
- V7: Public fixtures and documents contain no credentials, private logs, case identifiers, or tenant-specific claims.

## §T Tasks

| ID | Task | Files | Acceptance | Status |
|---|---|---|---|---|
| T1 | Add source-owner question pack and governance decision template. | docs/SOURCE-OWNER-QUESTIONS.md, governance/promotion-policy.template.json | `python -m unittest discover -s tests` | complete |
| T2 | Add standard-library contracts and deterministic correlation/finding logic. | pyproject.toml, src/foundry/contracts.py, src/foundry/engine.py | `python -m unittest discover -s tests` | complete |
| T3 | Add append-only SQLite ledger, mock connector, and public-safe fixtures. | src/foundry/ledger.py, src/foundry/mocks.py, tests/fixtures/* | `python -m unittest discover -s tests` | complete |
| T4 | Add generic data-exfiltration scenario and micro-playbook manifests with policy validation. | playbooks/*, src/foundry/playbooks.py | `python -m unittest discover -s tests` | complete |
| T5 | Add focused unit tests and MVP usage documentation. | tests/*, README.md | `python -m unittest discover -s tests` | complete |

## §B Bugs (backprop)

| ID | Bug | Root cause | New invariant |
|---|---|---|---|
