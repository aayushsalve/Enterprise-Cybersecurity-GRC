# Simulated CERT-In Compliance Assessment

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-IN-CERT-001 |
| Version | 1.0 |
| Owner | Information Security Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Review frequency | Quarterly and after a CERT-In direction or incident |
| Position date | 2026-12-15 |

> **Educational legal disclaimer:** This is a fictional readiness assessment, not legal advice, a filing, or evidence that XYZ Technologies submitted or reported an incident.

## Regulatory Background

CERT-In issued Directions on 28 April 2022 under section 70B(6) of the Information Technology Act, 2000. The directions became effective after the stated transition period; the 2022 MSME and specified-provider transition extension has expired.

## Applicability

XYZ is assumed to be an Indian body corporate and IT/cloud service provider. Broad six-hour incident, time synchronization, 180-day log, point-of-contact, and cooperation obligations are considered applicable. Additional data-centre, VPS, cloud, VPN, and virtual-asset duties require legal confirmation of the exact service role.

## Covered Incident Categories

The Annexure I categories include, in summarized form:

- Targeted scanning or probing.
- Compromise of critical systems or information.
- Unauthorized access to data, systems, or networks.
- Defacement or intrusion into websites.
- Malicious code or ransomware.
- DDoS attacks.
- Data breach or leakage.
- Identity theft, spoofing, and phishing.
- Fake mobile applications.
- Unauthorized use of computing resources or attacks on internet infrastructure.
- Attacks through application, network, or supply-chain components.
- Other cyber incidents notified or directed by CERT-In.

The official Annexure I should control incident categorization and be consulted at assessment time.

## Incident Reporting Procedure

1. SOC or employee reports an event immediately.
2. Incident responders preserve initial time, system, affected data, and source information.
3. The Information Security Manager starts a documented Annexure I screening decision.
4. The `six hours` clock is treated as beginning when the entity notices the incident or is brought to notice; it is not deferred until complete investigation.
5. The authorized contact sends the known information through approved CERT-In channels.
6. Additional verified information is supplied as it becomes available.
7. Parallel customer, privacy, contractual, Board, and law-enforcement decisions are made by authorized roles.
8. The record preserves decision time, submission time, evidence, communications, and follow-up.

## Point of Contact

A role-based primary and alternate contact must be designated in the prescribed format and reviewed at least quarterly. Personal contact data is intentionally not included in this educational repository.

## Log Retention and Location

Critical firewall, network, identity, endpoint, cloud, application, database, email/web, VPN, SIEM, and administrative logs should be enabled and retained securely for a rolling 180 days in India. The inventory must show source, owner, timestamp, retention, location, access, integrity, and export procedure.

## Time Synchronization

All in-scope ICT clocks should use NIC/NPL NTP, traceable sources, or an approved accurate source that does not deviate. Monitoring should detect clock-source failure and drift, with logs using consistent time.

## Evidence Preservation

Logs, alerts, snapshots, exports, identity records, communications, hashes, custody, approvals, and chronology are retained according to approved legal and security instructions. Evidence integrity is not guaranteed merely because data is stored.

## Internal Escalation

- **Immediate:** SOC Analyst to Information Security Manager and IT Manager.
- **Within minutes:** preserve facts, identify business and data impact, and start screening.
- **Six-hour decision:** authorized role confirms report or documented non-applicability and sends available information if applicable.
- **Ongoing:** CEO, Department Head, privacy/legal coordination, Vendor Manager, and customer contacts as relevant.

## Simulated Scenario

At 09:10 IST, a SOC alert indicates encrypted files on simulated XYZ-CLD-003 and suspected lateral movement. At 09:20, the Information Security Manager starts the Annexure I ransomware screening, records the 09:10 notice time, and identifies potential customer-service impact.

By 12:30, the team should have made a documented reportability decision and, if applicable, supplied available information to CERT-In through an authorized channel. Investigation can continue afterward. A parallel privacy assessment starts because customer data may be affected. This is a fictional exercise; no actual report was made.

## Gaps and Actions

| Priority | Gap | Corrective action | Owner |
| --- | --- | --- | --- |
| Critical | No operating six-hour workflow or exercise record. | Approve screening, authority, timing, and notification playbook; exercise annually and after material change. | Information Security Manager Role |
| Critical | 180-day India log coverage and location are not verified. | Create a source catalog and collect retention/location/integrity evidence. | IT Manager Role |
| High | Point of contact record is not maintained. | Approve primary and alternate role-based contact and quarterly validation. | CEO |
| High | NTP coverage and drift evidence are not available. | Validate all critical clocks and establish drift alerts. | IT Manager Role |
| High | Regulatory evidence export and custody process is missing. | Build an approved package and exercise controlled retrieval. | Information Security Manager Role |
| High | Specific cloud/VPS/VPN provider role is not legally determined. | Complete service-role analysis with qualified counsel. | Vendor Manager Role |

## Sources

- [CERT-In Directions 70B, 28 April 2022](https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf)
- [CERT-In FAQ, May 2022](https://www.cert-in.org.in/PDF/FAQs_on_CyberSecurityDirections_May2022.pdf)
- [CERT-In Directions source page](https://www.cert-in.org.in/Directions70B.jsp)
