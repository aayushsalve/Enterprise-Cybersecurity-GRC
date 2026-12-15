# Simulated Incident Investigation Reports

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-IR-010 |
| Version | 0.1 |
| Owner | Lead Incident Response Analyst |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Status | Draft |
| Review frequency | Annual and after material incident, exercise, risk, legal, or technology change |

> **Draft simulation notice:** XYZ Technologies Pvt. Ltd. and all incidents, investigations, evidence, exercises, recovery scenarios, and results are fictional. This document is unapproved and is not an audit, legal opinion, certification, or evidence of operating control effectiveness.


## Case 1 - Phishing Email Investigation (INC-SIM-001)

**Initial complaint:** A fictional employee reported a login lure. **Evidence:** email header/attachment requirements are IEV records, not collected. **Header example:** `Received: from mail.example.invalid (192.0.2.45) by mx.example.invalid` using reserved domains/IPs; SPF/DKIM/DMARC results would be assessed against trusted source and message path. Sender display, envelope, Reply-To, return path, received headers, URL destination, attachment metadata, and recipient list require preservation.

**Findings:** The planned investigation would identify whether the message was delivered, opened, linked, or followed by authentication. **Containment:** quarantine, block approved indicators, revoke affected sessions, reset if compromise. **Conclusion:** simulated case remains evidence-constrained; no account conclusion is fabricated.

## Case 2 - Ransomware Incident (INC-SIM-003)

**Detection:** EDR/cloud alerts. **Scope:** XYZ-CLD-003 and dependent customer service; no actual acquisition. **Evidence:** volatile state, EDR, cloud control, identity, network, storage, backup, and file timeline. **Impact:** Critical service and recovery risk. **Containment:** isolate, revoke service credentials, preserve volatile evidence, block lateral movement. **Recovery:** restore only from approved clean backup after integrity, malware, dependency, RTO/RPO and owner validation. **Cause:** hypothesis tied to unverified identity/segmentation/backup controls.

## Case 3 - Personal Data Breach (INC-SIM-010)

**Detection:** cloud configuration alert. **Classification:** Restricted customer information; exposure quantity and duration unknown. **Systems:** XYZ-CLD-001 and linked processing services. **Response:** secure exposure, preserve cloud audit/data-access logs, validate data and recipients, start CERT-In/DPDP/contract analysis without treating every requirement as in force. **Recovery/prevention:** configuration, monitoring, least privilege, data inventory, notices and qualified legal review.

## Case 4 - Compromised User Account (INC-SIM-006)

**Alert:** anomalous identity token use. **Log plan:** success/failure, MFA, token, device, location, session, mailbox/cloud, privilege and OAuth. **Response:** revoke sessions/tokens, reset through trusted process, reassess MFA/conditional access, preserve logs, review unauthorized actions and recipients. **Validation:** clean device/identity, no residual token/application, owner and SOC acceptance.

## Case 5 - Third-Party Cloud Outage (INC-SIM-015)

**Notification:** fictional VND-001 outage. **Impact:** critical cloud customer service. **Assessment:** service facts, vendor bridge, SLA, alternate work, dependencies, data integrity and recovery. **Continuity:** invoke approved workaround, communication and recovery sequencing. **Risk:** no security breach is assumed solely from availability; vendor risk and contract/SLA require reassessment.

Every case is simulated. Existing project documentation is a design reference; no forensic evidence is treated as verified.
