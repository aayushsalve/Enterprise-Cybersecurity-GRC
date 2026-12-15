# Business Email Compromise Response

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-PB-010 |
| Version | 0.1 |
| Owner | Information Security Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Status | Draft |
| Review frequency | Annual and after material incident, exercise, risk, legal, or technology change |

> **Draft simulation notice:** XYZ Technologies Pvt. Ltd. and all incidents, investigations, evidence, exercises, recovery scenarios, and results are fictional. This document is unapproved and is not an audit, legal opinion, certification, or evidence of operating control effectiveness.


## 1. Purpose
Provide a defensive, authorized response plan for business email compromise response.

## 2. Scope
In-scope accounts, assets, services, vendors, people, data, communications, evidence, and recovery actions relevant to the scenario.

## 3. Incident Indicators
Mailbox anomaly, forwarding rule, OAuth app, fraudulent payment or impersonation.

## 4. Detection Sources
Identity, email audit, SIEM, finance and user report.

## 5. Initial Triage
Validate source, time, user/service, affected asset, data, recurrence, severity and potential regulatory/customer impact. Register the incident and preserve initial chronology.

## 6. Severity Assessment
Apply P1-P4 based on CIA, users, critical assets, personal data, financial, operational, regulatory, reputation and business impact. Increase severity as scope grows.

## 7. Evidence Collection
Preserve relevant authorized logs, messages, headers, configuration, alerts, identity, endpoint/cloud/network, user/vendor statements and timeline. Hash actual files, restrict access, and use chain of custody.

## 8. Investigation Workflow
Review logins, sessions, rules, OAuth consent, headers, recipients, sent items, payment requests and bank verification.

## 9. Containment
Revoke session, remove rules/apps, reset, notify recipients, block fraudulent transfer and preserve evidence

## 10. Eradication
Remove persistence, unauthorized access/configuration, malicious artifacts or risky integration after sufficient evidence and recovery planning.

## 11. Recovery
Restore from trusted state, validate identity/configuration/integrity, monitor, confirm owner/service acceptance, and apply RTO/RPO and continuity criteria.

## 12. Communication
Coordinate SOC, Incident Commander, IT, business owner, executive, legal/privacy, HR, vendor and communications as applicable. Use approved factual templates.

## 13. Regulatory Reporting Assessment
Start CERT-In applicability and deadline assessment when a specified category may apply; prepare DPDP breach readiness without treating deferred provisions as currently in force. Obtain qualified legal review.

## 14. Escalation
Escalate P1/P2, privileged/Restricted data, critical service, material privacy, regulatory, vendor, repeated or prolonged incident.

## 15. Recovery Validation
Verify service, security, integrity, logging, monitoring, dependencies and owner acceptance before closure.

## 16. Post-Incident
Perform root cause, lessons, risk/control/policy/vendor updates, metrics, CAPA, and exercise updates.

## 17. Closure Checklist
Evidence complete; containment/eradication/recovery validated; obligations decided; communications done; CAPA owned; risk updated; independent/management review recorded.

## Workflow

```mermaid
flowchart TD
 A[Indicator] --> B[Preserve and Register]
 B --> C[Triage and Classify]
 C --> D[Scope and Investigate]
 D --> E[Contain]
 E --> F[Eradicate]
 F --> G[Recover and Validate]
 G --> H[Legal and Communication Review]
 H --> I[Lessons and CAPA]
 I --> J{"Closure criteria met?"}
 J -- No --> D
 J -- Yes --> K[Authorized Closure]
```

## Safety and Limitation
Use out-of-band verification and avoid tipping off where investigation requires controlled timing. All playbook actions require authorization, skill, change control, evidence handling, and business context.
