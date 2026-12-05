# Source-contract research plan

First-class sources are Google SecOps/UDM, CrowdStrike, ExtraHop, WebOrion, application/ECS logs, Nexthink, CyberArk, and BigQuery.

The repository does **not** claim that any particular deployment has these logs, fields, APIs, retention periods, or streaming capability. Product documentation establishes possible capabilities; tenant configuration and safe samples establish actual coverage.

| Source | Publicly documented starting point | Must be verified locally |
|---|---|---|
| Google SecOps/UDM | UDM normalisation, data feeds, APIs, and detection capabilities. [Documentation](https://docs.cloud.google.com/chronicle/docs/secops/secops-overview) | Enabled feeds, parser coverage, fields, retention, access. |
| ExtraHop | Passive network telemetry depends on sensor deployment and visible traffic. [Overview](https://www.extrahop.com/platform/revealx/how-it-works) | Deployment points, TLS visibility, record schema, retention. |
| Nexthink | Endpoint/user operational data is documented, but is not proof of content-level collection. [Data documentation](https://docs.nexthink.com/platform/getting-started/understanding-key-data-platform-concepts/data-we-collect-and-store) | Enabled modules, fields, retention, export capability. |
| BigQuery | Audit logs and Information Schema can provide data-access/job context. [Documentation](https://docs.cloud.google.com/bigquery/docs/introduction-audit-workloads?hl=en) | Data Access audit enablement, accessible metadata, retention, principal mapping. |
| CrowdStrike | Public product-level knowledge is insufficient for a deployed schema contract. | Product/module, API scope, event schema, retention, safe samples. |
| CyberArk | Public product-level knowledge is insufficient for the deployed audit contract. | Module, audit settings, session/credential fields, retention, export method. |
| WebOrion | No verified public product/event model is assumed. | Full system name, owner, function, schema, retention, export path. |
| Application/ECS logs | No private implementation details are included here. | Log origin, data classification, schema, safe sample, true-positive labels. |

## Ingest decision tree

For each source: use a documented push/stream only if it is enabled and its schema is verified; otherwise use an authorised API pull; otherwise use a protected batch export/replay path; otherwise set the coverage state to `no-telemetry`. Never infer a capability from a different product edition or a marketing page.
