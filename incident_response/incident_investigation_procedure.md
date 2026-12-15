# Incident Investigation Procedure

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-IR-005 |
| Version | 0.1 |
| Owner | Incident Response Analyst Role |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Status | Draft |
| Review frequency | Annual and after material incident, exercise, risk, legal, or technology change |

> **Draft simulation notice:** XYZ Technologies Pvt. Ltd. and all incidents, investigations, evidence, exercises, recovery scenarios, and results are fictional. This document is unapproved and is not an audit, legal opinion, certification, or evidence of operating control effectiveness.


## Intake and Validation

Record reporter, source, time, confidence, affected account/asset/service, observed action, and safety. Validate scope without contacting an attacker or executing suspicious content.

## Scope and Evidence

Identify systems, identities, data, networks, suppliers, time range, logs, dependencies, and authorization. Preserve relevant evidence before destructive actions where safe.

## Sources

Windows Event Logs, Linux logs, firewall/DNS/proxy/VPN, identity/MFA, email headers, endpoint alerts, SIEM, cloud audit, database, application, backup, supplier, and network captures.

## Timeline and Analysis

Normalize to Asia/Kolkata plus source time zones. Record source timestamp, timezone, collection method, confidence, and clock uncertainty. Correlate IOCs, behavior, authentication, data movement, configuration, and change.

## Defensive Tool Use

- Wireshark: authorized captures and protocol analysis; no interception without authority.
- Autopsy/FTK Imager: controlled examination/imaging of authorized copies.
- Volatility: analysis of authorized memory evidence.
- CyberChef: local/approved decoding and transformation of non-secret samples.
- VirusTotal/public services: only approved non-confidential hashes or samples; do not upload company-confidential artifacts.
- SIEM platforms: approved search, correlation, timeline, evidence export, and access.

## Investigation Decisions

Identify attack vector, accounts, affected data, persistence, lateral movement, impact, control failure, root-cause hypothesis, and recurrence. Distinguish confirmed, corroborated, inferred, and unknown.

## Documentation and Reporting

Record objective, methods, commands/tools, source, date, analyst, limitations, findings, evidence IDs, timeline, severity, decisions, and residual risk. No actual malware execution or unauthorized access is required.
