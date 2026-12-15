# Logging and Monitoring Policy

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-POL-012 |
| Version | 0.1 |
| Owner | IT Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Status | Draft |
| Review frequency | Annual and after material detection, legal, supplier, or architecture change |

> **Draft simulation notice:** This policy is unapproved. It defines intended retention and monitoring; it does not claim that logs are currently collected or retained.

## Objectives

Logs support security monitoring, incident investigation, service management, access accountability, privacy and risk review, audit, continuity, and applicable reporting. Monitoring must be risk-based, privacy-aware, and technically supportable.

## Systems Requiring Logs

At minimum, in-scope logging includes:

- Identity, SSO, MFA, password reset, and directory services.
- Privileged access, vault, administrative consoles, and emergency access.
- Firewalls, routers, switches, wireless, VPN, DNS, proxy, web, and network security appliances.
- Endpoints, EDR, MDM, malware, operating-system, and application-control events.
- Cloud control plane, IAM, storage, security policy, backup, and configuration events.
- Business applications, databases, service management, source repositories, and CI/CD.
- Security monitoring, vulnerability, DLP, SaaS, backup, and supplier access systems.

## Log Requirements

Logs must provide sufficient time, actor or identity, action, target, source, outcome, and relevant context without unnecessarily copying sensitive content. Secrets, full tokens, private keys, or excessive personal data must not be logged.

## Access and Integrity

Log access is role-based and restricted, particularly for investigation, privileged, customer, HR, finance, and source data. Administrative alteration is prevented or detected where supported. Export, transfer, retention, and deletion are controlled and recorded.

## Time Synchronization

In-scope ICT systems must use approved accurate time sources and consistent time zones. XYZ intends to follow the Phase 6 CERT-In assessment for NIC/NPL NTP, traceable sources, or an approved source that does not deviate from them. Clock failure and drift are monitored.

## Monitoring

SOC and authorized technical teams review or automate:

- Authentication and MFA failure or anomaly.
- Privilege, emergency, administrative, and sensitive-data access.
- Malware, configuration, vulnerability, and cloud-policy events.
- Network anomaly, DDoS, data transfer, source-health, and service events.
- Supplier access, backup change, log deletion, and integrity alerts.

Detection content is tuned, tested, owned, and mapped to response criteria.

## Alert Escalation

Alerts are assigned severity and owner, triaged, documented, and escalated according to the Incident Response Policy. Critical or regulatory-impact alerts are not allowed to age without owner action. Monitoring gaps for Critical assets are escalated as risks.

## Retention

Retention varies by legal, contractual, security, investigative, operational, storage, and privacy need. The following are proposed policy baselines:

| Log class | Baseline |
| --- | --- |
| ICT logs required by the in-force CERT-In directions for covered entities | Rolling 180 days, securely maintained within India |
| Critical identity, privileged, security, cloud, and incident logs | At least 12 months where feasible, with applicable hot and archive tiers |
| Application, database, endpoint, and network operational logs | 90-180 days based on risk and service need |
| Routine service health and low-risk audit logs | 30-90 days where a shorter period is justified |
| Backup, tax, privacy, contract, or investigation records | Approved specific schedule; longer hold when valid |

DPDP Rule 6 includes a future one-year security-log/personal-data retention concept for specified purposes on the 18-month commencement track. This does not shorten or replace CERT-In's distinct 180-day requirement, and the future DPDP rule is not treated as in force as of 2026-12-15.

## Evidence Preservation

Incident and regulatory records must preserve relevant originals, metadata, chronology, access, transfer, custody, integrity, and collection context. Normal retention deletion must be placed on an authorized hold when legally or operationally required.

## Review Responsibilities

- SOC Analyst: alert triage, correlation, source-health escalation, and investigation support.
- IT Manager: source enablement, retention, time sync, platform availability, and technical evidence.
- Information Security Manager: coverage objectives, detection criteria, risk, evidence, and regulatory decision.
- Asset Custodian: source configuration and remediation.
- Vendor Manager: supplier log and service assurance.

## Quality Review

At least quarterly, owners review source coverage, expected versus received events, delay, time drift, alert usefulness, retention, access, deletion, integrity, and unexplained gaps. Results feed risk, metrics, treatment, incident, and management review.

## Exceptions

Log exclusions, shortened retention, unsupported integration, or monitoring delays require a risk-based exception, owner, alternate detection, expiry, and approval. High or Critical residual risk requires CEO approval.
