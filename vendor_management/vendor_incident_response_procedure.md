# Vendor Incident Response Procedure

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-TPRM-007 |
| Version | 0.1 |
| Owner | Information Security Manager |
| Approval authority | CEO |
| Status | Draft |
| Classification | Internal - Simulated |
| Review frequency | Annual and after supplier incident or material contract change |

> **Draft simulation notice:** Procedures and scenarios are fictional. No vendor incident, notification, legal filing, or recovery is represented as real.

## Lifecycle

1. **Identification:** SOC, owner, vendor, user, customer, or supplier identifies an event.
2. **Vendor Notification:** confirm approved contact and obtain initial facts without waiting for completeness.
3. **Registration:** record Vendor_ID, service, asset/data, timestamp, source, contract/SLA, and initial risk.
4. **Initial Assessment:** validate affected scope, data, identities, connectivity, fourth parties, and materiality.
5. **Severity:** use P1 Critical, P2 High, P3 Medium, or P4 Low enterprise incident criteria.
6. **Escalation:** involve Vendor Manager, IT, business owner, Information Security, HR/privacy, and CEO as appropriate.
7. **Containment:** restrict or suspend access, isolate integration, revoke credentials, block traffic, or invoke alternate service.
8. **Evidence:** preserve alerts, vendor statements, logs, configuration, contracts, communications, timelines, custody, and hashes.
9. **Regulatory Assessment:** evaluate CERT-In and other obligations from notice time. For DPDP, apply the Phase 6 commenced/deferred distinction and qualified legal advice.
10. **Recovery:** validate service, data, configuration, identity, backup integrity, and owner acceptance.
11. **Root Cause:** validate direct/systemic cause with vendor, independent evidence, and subcontractor role.
12. **Corrective Action:** assign owner, target, evidence, verification, and residual-risk review.
13. **Post-Incident Review:** record lessons, SLA, contract, fourth-party, evidence, and communication improvements.
14. **Closure:** close only after recovery, obligations, CAPA, evidence, residual risk, and management decision are complete.
15. **Reassessment:** update tier, risk, controls, contract, monitoring, evidence, and reassessment date.

## Notification Timelines

Contractual notification is an agreement between XYZ and the supplier and must be early enough to support XYZ's own actions. Statutory CERT-In Annexure I reporting may require XYZ to report within six hours of noticing or being brought to notice of a covered incident. The vendor's separate regulatory filing does not discharge XYZ's decision.

As of 2026-12-15, DPDP personal-data breach notification duties are on the 18-month commencement track and treated as not yet in force, while preparation should continue. Any actual event requires current official-source and qualified legal verification.

## Simulated Third-Party Data Breach

A fictional HR platform provider reports that an unauthorized party accessed an administrative support account and downloaded simulated workforce records. XYZ records the vendor notice time, suspends vendor access, preserves identity/API/log evidence, assesses employee data and fourth parties, starts contractual and CERT-In applicability decisions, evaluates future DPDP workflow, coordinates HR/legal/customer communication, obtains root cause, and reclassifies residual risk. No report or disclosure is claimed.

## Simulated Cloud Outage

A fictional Tier 1 cloud provider reports a regional control-plane outage affecting customer service. XYZ validates service impact, initiates continuity/alternate routing, monitors vendor status, preserves SLA and operational records, coordinates customers, tests recovery integrity, and triggers supplier risk and contract review. Statutory breach reporting is assessed only if security or data facts support it.
