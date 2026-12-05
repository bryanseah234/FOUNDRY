# Settled design decisions

| ID | Status | Decision | Rationale |
|---|---|---|---|
| D-01 | Accepted | FOUNDRY is a separate, upstream threat-hunting and coverage-engineering product. | Ticket investigation and proactive hunting have different triggers and controls. |
| D-02 | Accepted | The initial coverage universe is Enterprise ATT&CK only. | Mobile and ICS sources are not in scope. |
| D-03 | Accepted | Playbooks have two layers: deterministic technique x source micro-playbooks and scenario playbooks that orchestrate them. | Atomic logic stays reusable and testable while scenarios model attacker objectives. |
| D-04 | Accepted | Execution is hybrid: eligible event-triggered checks plus scheduled sequence/long-window checks. | Continuous coverage does not require running every query on every event. |
| D-05 | Accepted | A positive finding creates a hunt case and append-only evidence ledger, with configurable `auto-ticket`, `review-then-ticket`, and `ledger-only` routing. | It supports downstream investigation while allowing false-positive control. |
| D-06 | Accepted boundary | Promotion follows `draft -> static validation -> replay validated -> shadow -> active`; automatic final promotion is allowed only under a pre-approved policy. | Automation must not bypass deterministic gates, safety controls, or initial governance. |
| D-07 | Accepted | Public threat reporting supplies cited reference behaviour, never local attribution or local-compromise proof. | ATT&CK behaviour and evidence are more durable than actor labels. |
| D-08 | Pending owner evidence | Tenant-specific source capabilities are not coverage until owners validate interfaces, permissions, schemas, latency, retention, and safe samples. | Public product documentation is not tenant evidence. |
| D-09 | Pending owner evidence | A private, approved, pseudonymised true-positive replay overlay may be used for evaluation but is never published here. | It needs protected provenance, labels, and handling approval. |

The accepted decisions reflect the project sponsor's stated direction. Pending items require evidence or accountable-owner approval before implementation.
