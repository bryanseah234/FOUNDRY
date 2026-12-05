# Playbooks

## Micro-playbooks

A micro-playbook is the atomic unit: one ATT&CK technique/sub-technique against one source contract. It contains:

- source and schema version;
- eligibility predicates and required fields;
- deterministic query, threshold, and time window;
- expected evidence output and integrity checks;
- false-positive/exception conditions;
- permitted cross-source pivots;
- replay fixtures, expected results, and version metadata.

## Scenario playbooks

A scenario playbook combines approved micro-playbooks into an attack objective. It defines its trigger, technique path, correlation requirements, routing policy, and desired outcome. A scenario draft may be proposed from cited threat intelligence, but it cannot execute until its micro-playbooks and validation gates are satisfied.

### Initial scenario family: enterprise data exfiltration

```text
identity or endpoint access
  -> collection
  -> staging / archive
  -> outbound transfer
  -> evidence correlation
  -> hunt case and routing decision
```

The path is not a claim that every intrusion follows every step. It is a structured coverage campaign that can identify which parts have evidence and which are gaps.

## Execution

Execution is hybrid:

- Event-triggered runs evaluate eligible micro-playbooks when appropriate evidence arrives.
- Scheduled runs cover rare, sequence-based, and long-window behaviour.

No playbook should blindly run over every event. Eligibility constraints, source health, data freshness, and query budgets are part of its deterministic contract.
