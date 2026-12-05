# Source-contract research plan

First-class sources are Google SecOps/UDM, CrowdStrike, ExtraHop, WebOrion, application/ECS logs, Nexthink, CyberArk, and BigQuery.

The repository does **not** claim that any particular deployment has these logs, fields, APIs, retention periods, or streaming capability. Product documentation establishes possible capabilities; tenant configuration and safe samples establish actual coverage.

| Source | Publicly documented starting point | Must be verified locally |
|---|---|---|
| Google SecOps/UDM | Feeds, Bindplane, and Chronicle API ingestion are documented; UDM distinguishes event and ingestion timestamps. [Ingestion methods](https://docs.cloud.google.com/chronicle/docs/reference/ingestion-methods) | Enabled feeds/parsers, actual fields, IAM, retention, and search/export limits. |
| CrowdStrike | Event Streams, NGSIEM queries, and FDR exports are documented candidate modes. [Event Streams](https://developer.crowdstrike.com/api-reference/collections/event-streams/) | Licensed mode, read scopes, stream/schema, rate limits, retention, and safe samples. |
| ExtraHop | Recordstore REST search supports bounded time, filters, pagination, and cursors. [Record query guide](https://docs.extrahop.com/current/rest-query-records/rest-query-records.pdf) | Sensor placement, record formats, read-only access, retention, and query latency. |
| WebOrion | WAF/request inspection and Monitor change detection are publicly described. [FAQ](https://www.cloudsine.tech/faqs/) | Product/version, event export/API, stable identifiers, fields, retention, and role permissions. |
| Nexthink | NQL offers synchronous queries, asynchronous CSV export, and scheduled exports. [NQL API](https://docs.nexthink.com/api/nql) | OAuth/NQL permissions, actual data fields, export cadence, retention, and observed lag. |
| BigQuery | Audit logs and Logging sinks can expose data-access and job context. [Audit logs](https://docs.cloud.google.com/bigquery/docs/reference/auditlogs) | Data Access enablement, sink targets, IAM, retention, cost/quota, and scope. |
| CyberArk | No deployment-appropriate audit/export contract is verified. | Product/module, audit sources, read-only interface, session/identity keys, retention. |
| Application/ECS logs | No private implementation details are included here. | Product identity, data classification, schema, approved safe sample, labels, and provenance. |

## Ingest decision tree

For each source: use a documented push/stream only if it is enabled and its schema is verified; otherwise use an authorised API pull; otherwise use a protected batch export/replay path; otherwise set the coverage state to `no-telemetry`. Never infer a capability from a different product edition or a marketing page.

## Recommended onboarding order

1. Establish mock contracts, provenance, idempotency, late-event handling, and read-only acceptance tests for all sources.
2. Validate Google SecOps/UDM, CrowdStrike, and BigQuery with their owners and safe samples.
3. Add bounded ExtraHop and Nexthink retrieval after their timing and paging behaviour are measured.
4. Keep CyberArk, WebOrion, and application/ECS connectors mock-only until their product and source contracts are verified.
