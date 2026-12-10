# FOUNDRY documentation index

Start at the repo root README, which links every document below. Conventions shared with the
sibling SIEVE repo (`hongyime/SIEVE`, which keeps its build sources in `docs/` subfolders):

- Every file opens with a literal `# Title` heading, so GitHub always shows the right title.
- Files are plain Markdown with no templating — what you see on GitHub is the final text.
- Design stays separate from code: documents here state contracts and gates; behaviour lives in
  `src/foundry/` and is pinned by `tests/`.

| File | What it covers | Read it when |
|---|---|---|
| [ARCHITECTURE.md](ARCHITECTURE.md) | Purpose, runtime flow, core records, ingestion, correlation rule, safety boundary | First — the system shape |
| [COVERAGE-MODEL.md](COVERAGE-MODEL.md) | Version-pinned ATT&CK coverage states and evidence-led completeness | Understanding what “covered” means |
| [PLAYBOOKS.md](PLAYBOOKS.md) | Micro-playbooks, scenario playbooks, execution model | Writing or reviewing a hunt |
| [SCENARIOS.md](SCENARIOS.md) | Public-safe reference scenarios (enterprise data exfiltration) | Seeing the model applied |
| [VALIDATION.md](VALIDATION.md) | Lifecycle (`draft → … → active`), routing modes, required measures, rollback/kill switch, acceptance cases | Promotion or routing decisions |
| [SOURCE-CONTRACTS.md](SOURCE-CONTRACTS.md) | Ingest decision tree and source onboarding order | Planning a connector |
| [SOURCE-OWNER-QUESTIONS.md](SOURCE-OWNER-QUESTIONS.md) | Questions to put to each source owner before integrating | Before any real data |
| [DESIGN-DECISIONS.md](DESIGN-DECISIONS.md) | Settled decisions (append-only style, as in SIEVE's decision log) | “Why is it like this?” |
| [ROADMAP.md](ROADMAP.md) | Phase 0 contracts → Phase 3 controlled activation, plus research backlog | Planning capacity |

Companion material outside `docs/`: `SPEC.md` (MVP contracts/invariants/tasks),
`governance/promotion-policy.template.json` (gate thresholds awaiting owners), `playbooks/`
(manifests), `tests/` (behaviour pinned by tests).
