# Simulated Incident Root Cause Analysis

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-IR-008 |
| Version | 0.1 |
| Owner | Information Security Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Status | Draft |
| Review frequency | Annual and after material incident, exercise, risk, legal, or technology change |

> **Draft simulation notice:** XYZ Technologies Pvt. Ltd. and all incidents, investigations, evidence, exercises, recovery scenarios, and results are fictional. This document is unapproved and is not an audit, legal opinion, certification, or evidence of operating control effectiveness.


## Ransomware - INC-SIM-003 / R-001 / A.8.7, A.8.13

Hypothesis: ransomware expanded because detection, segmentation, protected backup, and service-account restrictions were not validated together.

1. Why were files affected? An exposed service identity reached application paths.
2. Why could it reach them? Segmentation and privilege least privilege were unverified.
3. Why did detection not limit impact? Alert coverage and automated containment were Not Assessed.
4. Why was recovery uncertain? Restore integrity and clean recovery had no evidence.
5. Why did gaps persist? Controls were documented but no operating drill joined response and recovery.

**Cause:** People/process/technology/governance integration was incomplete. **Action:** validate segmentation, protected backup, ransomware playbook, exercise and owner evidence.

## Phishing - INC-SIM-001 / R-002 / A.6.3, A.8.5

Hypothesis: a reported lure was not supported by complete recipient, header, identity, and awareness correlation.

1. Why did the lure enter? Email controls did not guarantee human detection.
2. Why was impact uncertain? Header and recipient scope were not yet evidenced.
3. Why could accounts remain exposed? MFA/session and recipient review were unverified.
4. Why was awareness not measurable? Completion/behavior evidence was absent.
5. Why was no threshold defined? Email incident criteria and metrics were not operating.

**Action:** preserve message/header, assess SPF/DKIM/DMARC and authentication, quarantine, revoke if needed, and measure reporting behavior.

## Data Breach - INC-SIM-010 / R-005 / A.5.34, A.8.9

Hypothesis: cloud storage exposure resulted from configuration drift and weak closure evidence.

1. Why was access possible? Policy/configuration permitted an unauthorized path.
2. Why was it not blocked? Preventive policy and review effectiveness were unverified.
3. Why was scope uncertain? Data inventory, access and cloud logs were not consolidated.
4. Why was notification delayed? Applicability and authority were not prebuilt.
5. Why could it recur? Configuration, evidence, contract and lessons were not connected.

**Action:** close exposure, determine scope/data, preserve cloud audit logs, review legal/contract clocks, and add preventive configuration and expiry evidence.

## Account Compromise - INC-SIM-006 / R-002, R-004 / A.5.18, A.8.5

Hypothesis: identity signals lacked a fully evidenced response for session, token, privilege, and post-activity review.

1. Why was use anomalous? Token/session or credential may have been abused.
2. Why was control insufficient? MFA factor/conditional access effectiveness was unverified.
3. Why did scope expand? Session and privilege logs were not yet correlated.
4. Why was recurrence possible? Reset alone did not prove application/token remediation.
5. Why was assurance missing? Access and authentication review evidence was not operating.

**Action:** revoke sessions, reset safely, review MFA, privilege, OAuth, mail/cloud actions, and re-establish identity controls.

## Third-Party Incident - INC-SIM-013 / R-028 / A.5.19, A.5.20

Hypothesis: supplier notification and evidence contract terms were not sufficient to support XYZ's decision clock.

1. Why was data/service impact uncertain? Vendor scope and fourth-party facts were incomplete.
2. Why was evidence late? Notification content, channel and timing were unverified.
3. Why could XYZ not decide promptly? Contract and service/data dependency mapping lacked operation evidence.
4. Why was regulatory timing at risk? Vendor delay was not integrated with XYZ's six-hour assessment.
5. Why could it recur? Supplier monitoring, contract, exercise, and CAPA closure were incomplete.

**Action:** isolate integration/access, preserve vendor facts, start independent clocks, obtain evidence, reassess tier/risk, and strengthen contract/monitoring.

Every cause is an unverified hypothesis and must be validated with evidence and owner input.
