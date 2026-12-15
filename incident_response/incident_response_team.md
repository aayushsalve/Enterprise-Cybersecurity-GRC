# CSIRT Team and Authority

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-IR-003 |
| Version | 0.1 |
| Owner | Information Security Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Status | Draft |
| Review frequency | Annual and after material incident, exercise, risk, legal, or technology change |

> **Draft simulation notice:** XYZ Technologies Pvt. Ltd. and all incidents, investigations, evidence, exercises, recovery scenarios, and results are fictional. This document is unapproved and is not an audit, legal opinion, certification, or evidence of operating control effectiveness.


## Structure

| Role | Core responsibility | Escalation and decision authority |
| --- | --- | --- |
| Incident Commander | Leads strategy, objectives, severity, coordination, cadence and closure recommendation | May activate CSIRT and request containment; major live-service, High/Critical, regulatory, and external decisions escalate to CEO/authorities |
| Information Security Manager | Owns process, risk, evidence governance, regulatory/privacy coordination and improvement | Direct access to CEO; approves security response strategy subject to management authority |
| SOC Analyst | Detects, validates, records, triages, correlates and preserves initial chronology | Escalates without waiting for complete investigation |
| Incident Response Analyst | Investigates scope, timeline, IOC, attack vector and impact | Recommends severity, containment and eradication |
| Digital Forensics Analyst | Identifies, acquires and examines authorized evidence; maintains integrity and custody | May halt unsafe collection; cannot bypass authorization |
| IT Infrastructure Manager | Coordinates endpoints, servers, storage, identity, backups and restoration | Approves technical recovery within delegated authority |
| Network Security Engineer | Controls segmentation, firewall, DNS, proxy, VPN and traffic containment | May execute preapproved emergency containment |
| Cloud Security Engineer | Coordinates cloud IAM, logs, configuration, storage, backup and region actions | Escalates supplier/shared-responsibility decisions |
| Legal and Compliance Officer | Provides qualified legal, regulatory, contractual and authority analysis | Determines legal pathway; external submissions require authorized sender |
| Privacy Officer | Assesses personal data, Data Principal/Board readiness, notices and data impact | Coordinates with legal; does not claim deferred DPDP duties are in force |
| HR Representative | Manages workforce, discipline, welfare and employee privacy | Approves HR information use and sensitive personnel handling |
| Business Continuity Manager | Coordinates BCP, workarounds, dependencies and customer operations | Recommends continuity activation to Incident Commander/CEO |
| Vendor Manager | Coordinates vendor incident, contract, SLA, evidence and corrective action | Escalates critical vendor dependency or refusal |
| Communications Manager | Coordinates internal, customer, partner and public messages | Only publishes approved factual messages |
| Executive Management | Provides strategic, risk, funding and external authority | CEO makes High/Critical risk acceptance and material public/regulatory decisions |

Role-based contact placeholders:

- SOC channel: `soc-oncall@example.invalid`
- Incident commander: `ir-commander@example.invalid`
- Legal/privacy: `legal-privacy@example.invalid`
- Executive: `executive-incident@example.invalid`
- Vendor: `vendor-incident@example.invalid`

The `.invalid` domains are placeholders and must not be used for real communication.
