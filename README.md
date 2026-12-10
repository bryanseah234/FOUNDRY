# FOUNDRY

FOUNDRY is a public design foundation for an Enterprise ATT&CK threat-hunting and coverage-engineering system. It turns credible leads and documented adversary behaviour into deterministic, source-aware hunt logic, evidence-led findings, and candidate detections.

It is deliberately separate from ticket-investigation systems. Its upstream hand-off is a traceable hunt case and, when routing policy permits, a ServiceNow ticket for another investigation workflow to assess.

## What it does

1. Maintains a version-pinned Enterprise ATT&CK coverage matrix.
2. Runs deterministic **micro-playbooks** for a technique and data source.
3. Combines those into versioned **scenario playbooks**, such as enterprise data exfiltration.
4. Creates a tamper-evident evidence trail, a hunt case, and a configurable ticket hand-off.
5. Promotes a playbook only through `draft -> static validation -> replay validated -> shadow -> active`.

## What it does not do

- Attribute a public actor to a local environment.
- Automatically block, contain, or change source systems.
- Treat missing telemetry as proof that activity did not occur.
- Put logs, customer data, credentials, malware, or proprietary case material in this repository.

## Design documents

Start with the [documentation index](docs/README.md) for what to read when; the documents are:

- [Architecture](docs/ARCHITECTURE.md)
- [Deterministic coverage model](docs/COVERAGE-MODEL.md)
- [Playbook model](docs/PLAYBOOKS.md)
- [Threat-informed reference scenarios](docs/SCENARIOS.md)
- [Validation, routing, and audit controls](docs/VALIDATION.md)
- [Source-contract research plan](docs/SOURCE-CONTRACTS.md)
- [Settled design decisions](docs/DESIGN-DECISIONS.md)
- [Delivery roadmap](docs/ROADMAP.md)
- [Source-owner question pack](docs/SOURCE-OWNER-QUESTIONS.md)

## Setup (clone and run)

No dependencies, no model, no GPU and no internet are needed: the scaffold is
standard-library Python (3.11+) over synthetic fixtures, so it runs the same on
any machine.

```bash
git clone https://github.com/hongyime/FOUNDRY.git
cd FOUNDRY
python -m unittest discover -s tests     # 10 tests; `py` instead of `python` on Windows if needed
```

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `python` not found (Windows) | The `py` launcher is the installed entry point | Use `py -m unittest discover -s tests` |
| `ModuleNotFoundError` for a third-party package | Something outside the scaffold is being imported | The scaffold itself is stdlib-only; check `pyproject.toml` before adding a dependency |
| A test fails on a fresh clone | Local edits or generated files in the tree | `git status` should be clean; the ledger writes to a path from the config, never into fixtures |

## MVP scaffold

The executable scaffold is standard-library Python and uses only synthetic,
read-only fixtures. It includes normalized evidence contracts, safe mock
connectors, an append-only local SQLite ledger, eight source-aware candidate
micro-playbooks, and the generic enterprise data-exfiltration scenario.

Run the checks from the repository root:

```powershell
python -m unittest discover -s tests
```

The mock source labels are planning contracts, not proof that a tenant feed is
enabled. See the source-owner pack before replacing a mock connector.

## Status

This repository is a design and research foundation, not a deployed detector. Source-specific integrations and public claims must be verified against the relevant product, tenant configuration, retention, access controls, and safe sample data before implementation.

Licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
