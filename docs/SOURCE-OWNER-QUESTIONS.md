# Source-owner question pack

This pack turns an integration request into a reviewable answer. A source is
not counted as detection coverage until every applicable answer has evidence.

## Questions for every source owner

| Question | Evidence that accepts the answer |
| --- | --- |
| Who owns the source and escalation path? | Named accountable team, technical contact, and hours of support. |
| Which connector or export is approved? | Product/version, endpoint or delivery method, least-privilege role, and change owner. |
| Which records and fields are available? | Redacted schema/sample showing source event ID, event and ingest timestamps, principal/device/resource references, activity, and integrity/provenance. |
| How complete and fresh is the feed? | Measured coverage scope, expected latency, retention window, and known blind spots. |
| How can it be replayed safely? | Approved synthetic or pseudonymized package, hash, access path, and retention/deletion owner. |
| What is the kill switch? | Named person, documented disable action, and test evidence. |

## Source-specific additions

| Source | Additional question | Acceptance criterion |
| --- | --- | --- |
| Google SecOps / UDM | Which feeds/parsers, UDM event fields, API role, and query retention are enabled? | Read-only query succeeds against an approved sample; parser/version and retention are recorded. |
| CrowdStrike | Is Event Streams, FDR, or NGSIEM approved, and which event families are retained? | Read-only scope and a redacted event schema prove the selected path and source record identity. |
| ExtraHop | Which Recordstore data and flow/asset fields are accessible? | Owner provides cursor/paging limits, retention, and a redacted record with flow identity and timestamps. |
| WebOrion | Can WAF events be exported or queried, and with what schema/retention? | Documented export/API plus a redacted schema; otherwise retain `no-telemetry`. |
| Nexthink | Which NQL/export path, schedule, temporary-link handling, and endpoint fields are approved? | Owner proves query/export access, cadence, retention, and safe artifact handling. |
| CyberArk | Which product/version audit events and export interface are available? | Redacted audit schema and read-only export test; otherwise retain `no-telemetry`. |
| BigQuery | Are Data Access audit logs enabled for the scoped projects/datasets, and where are they delivered? | IAM, logging/sink configuration, sample schema, retention, and scope are approved. |
| Application / ECS | Which application/version emits which ECS-compatible fields? | Versioned schema maps source record ID and timestamps to the normalized contract. |

## Governance decisions waiting on approval

1. Set baseline-labelled positive/negative sample sizes and shadow duration.
2. Set minimum precision/recall and the maximum daily ticket rate.
3. Name the rules-engineering and SOC approvers, ticket-route owner, and kill-switch owner.
4. Choose a default active route: `auto-ticket`, `review-then-ticket`, or `ledger-only`.
5. Confirm ledger and replay-package retention/deletion policies.

Until these answers are evidenced, manifests remain candidate coverage and mock
connectors remain the only executable integrations.
