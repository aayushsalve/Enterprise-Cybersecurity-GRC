# Incident Response Policy

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-POL-006 |
| Version | 0.1 |
| Owner | Information Security Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Status | Draft |
| Review frequency | Annual and after every material incident or exercise |

> **Draft simulation notice:** This policy is unapproved and describes intended response roles. No incident, report, notification, or response evidence is represented as real.

## Objectives

XYZ intends to identify, triage, contain, eradicate, recover from, document, learn from, and communicate cybersecurity incidents while protecting affected people, services, information, evidence, and obligations.

## Scope

The policy applies to employees, contractors, suppliers, technology, information, cloud, customer-service, privacy, third-party, and business-continuity events in the Phase 2 scope.

## Incident Classification

An event becomes an incident when it meets defined security, service, privacy, contractual, or customer-impact criteria and requires coordinated response. A suspicious condition should be reported even before classification is certain.

## Severity Levels

| Severity | Meaning | Examples | Notification |
| --- | --- | --- | --- |
| P1: Critical | Actual or imminent severe impact, systemic compromise, material customer or personal-data impact, or critical service interruption. | Ransomware on Critical assets, widespread privileged compromise, destructive attack, major data breach. | Immediate SOC, Information Security Manager, IT Manager, and CEO; regulatory/customer decision promptly. |
| P2: High | Major but contained or limited impact with significant confidentiality, integrity, availability, or compliance concern. | Compromised high-value account, contained malware, serious cloud misconfiguration, prolonged service degradation. | Immediate technical and Information Security Manager escalation; executive update per criteria. |
| P3: Medium | Limited or controlled event requiring coordinated investigation and remediation. | Single endpoint malware, low-volume phishing success, localized policy violation. | SOC triage and same-day management escalation. |
| P4: Low | Minor event, control alert, or observation requiring routine handling and tracking. | Blocked phishing, unsuccessful scan, minor access anomaly. | Normal ticket and monitoring review. |

Severity may increase or decrease as facts and impact change.

## Identification and Reporting

Employees and suppliers report suspected incidents immediately to the approved security or IT channel, manager, or on-call role. Reports must include what was observed, time, affected service or device, suspected data, and contact information, but reporters must not delay while gathering perfect facts.

## Initial Triage

SOC validates the event, records time and source, checks affected assets and identities, applies provisional severity, preserves volatile information where safe, and escalates. The Information Security Manager confirms coordination and identifies potential regulatory, contractual, privacy, or customer pathways.

## Containment

IT, SOC, and owners contain the event using risk-proportionate actions such as access suspension, network isolation, session revocation, traffic restriction, supplier access removal, or service limitation. Containment must preserve safety and evidence and must not constitute risk acceptance.

## Eradication

After sufficient analysis, technical teams remove malicious persistence, unauthorized access, vulnerable configurations, compromised credentials, affected software, or fraudulent changes. Root cause and similar exposure are reviewed.

## Recovery

Systems and data are restored from trusted sources, integrity and security are validated, monitoring is increased, and business owners approve service restoration. Recovery follows the Backup and Recovery Policy and relevant continuity decisions.

## Evidence Preservation

Investigators preserve alerts, logs, messages, snapshots, device information, access records, configuration, hashes, decisions, and action chronology. Access to evidence is restricted, changes are recorded, and provenance and integrity are maintained.

## Communication and Escalation

- SOC provides technical facts and triage.
- Information Security Manager coordinates response, management, privacy/legal, and regulatory decision-making.
- IT Manager coordinates technical containment and recovery.
- Department Heads assess business, customer, and service impact.
- Vendor Manager coordinates suppliers.
- HR handles workforce and employee-privacy issues.
- Only authorized roles make CERT-In, Board, regulator, customer, law-enforcement, media, or public communications.

## Management Notification

The CEO is notified immediately for P1, and promptly for P2 incidents with material customer, financial, privacy, regulatory, reputation, or service risk. Updates include confirmed facts, assumptions, actions, decisions, risk, and forecast.

## Regulatory Reporting

### CERT-In

Where the 28 April 2022 directions apply, Annexure I incidents must be reported within six hours of XYZ Technologies noticing them or being brought to notice. The team records the notice time, reportability decision, known information, authorized sender, and follow-up.

### DPDP

Personal-data breach duties in DPDP Act section 8(6) and Rule 7 are on the notified 18-month track and are treated as not yet in force as of 2026-12-15. XYZ nevertheless prepares a parallel workflow for affected-person and Board intimation, without representing the deferred deadlines as currently binding.

Different timelines, recipients, and legal tests must not be merged into one unsupported conclusion. Qualified legal review is required for an actual notification decision.

## Lessons Learned

A post-incident review is conducted after material events and exercises. It identifies root cause, detection, response, decisions, recovery, obligations, control effectiveness, risk changes, and corrective actions.

## Closure

The Information Security Manager confirms containment, recovery approval, evidence completeness, required notification decisions, open actions, and owner assignment. Risks and affected controls are reassessed; an incident record is not closed merely because the service is restored.

## Incident Review

P1 and P2 incidents receive documented executive review. Recurring P3 and P4 trends are reviewed in normal security reporting. Exercises and actual incidents may update this policy, plans, risk register, control mappings, and training.
