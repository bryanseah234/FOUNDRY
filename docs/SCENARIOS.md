# Threat-informed reference scenarios

These are public reference behaviours used to seed tests and scenario drafts. They are not attribution rules and do not imply local compromise.

| Scenario | Public behaviour | ATT&CK-oriented focus | Public evidence |
|---|---|---|---|
| Cloud email and archive theft | APT29/SolarWinds reporting includes remote email collection and archive exfiltration. | T1114.002, archive creation, HTTPS/cloud egress. | [MITRE C0024](https://attack.mitre.org/campaigns/C0024/) — created 2023-03-24, modified 2026-07-31. |
| Database-to-cloud-storage exfiltration | APT41 DUST reporting describes database collection, archive/staging, and transfer to OneDrive. | T1213.006, T1560.001, T1074.001, T1567.002. | [MITRE C0040](https://attack.mitre.org/campaigns/C0040/) — created 2024-09-16, modified 2026-07-31; [Mandiant report](https://cloud.google.com/blog/topics/threat-intelligence/apt41-arisen-from-dust) — 2024-07-18. |
| Local mailbox archive collection | APT1 is documented using GETMAIL to extract Outlook PST archives. | T1114.001 and T1560.001. | [MITRE G0006](https://attack.mitre.org/groups/G0006/) — created 2017-05-31, modified 2026-07-31. |
| Alternative-protocol exfiltration | Public advisories document data removal through alternative protocols such as FTP, HTTP, SMTP, and DNS. | T1048, with endpoint-to-network evidence correlation. | [MITRE T1048](https://attack.mitre.org/techniques/T1048/) — modified 2026-09-03; [CISA AA23-136A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-136a) — 2023-05-16. |
| Archive and stage before egress | Operation Wocao reporting describes collection, compression, and temporary staging. | T1005, T1560.001, T1074.001, T1041. | [Fox-IT Operation Wocao report](https://www.fox-it.com/media/kadlze5c/201912_report_operation_wocao.pdf) — 2019-12-19. |

## Public-safe application overlay

An organisation may add a separately approved, pseudonymised true-positive case as an evaluation overlay. It must remain private. The public repository should contain only the generic test-contract shape, never case events, identifiers, timelines, or adjudication material.
