# Vendor Security Requirements

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-TPRM-006 |
| Version | 0.1 |
| Owner | Vendor Manager |
| Approval authority | CEO |
| Status | Draft |
| Classification | Internal - Simulated |
| Review frequency | Annual and after material supplier or risk change |

> **Draft simulation notice:** These are proposed contractual and operational requirements, not signed or implemented terms.

## Proportionality

Tier 1 and Tier 2 suppliers are expected to meet all applicable high-assurance requirements. Tier 3 and 4 suppliers meet requirements proportionate to data, access, criticality, and risk. A low-tier supplier can become higher risk if it gains privilege, Restricted data, network access, or critical dependency.

## Minimum Requirements

### Identity, MFA, and Least Privilege

Named access, owner approval, MFA for privileged/remote/high-risk access, least privilege, separation, periodic review, prompt revocation, service-account ownership, session logging, and no shared supplier identities except controlled exception.

### Encryption and Transmission

Confidential and Restricted data encrypted in transit and at rest; managed keys; secure protocols; certificate and key lifecycle; approved transfer; no plaintext passwords or secrets.

### Logging and Evidence

Authentication, privilege, security, cloud, administrative, application, incident, and relevant data-access logs retained and accessible to support risk, incident, contract, and legal needs. Time synchronization, integrity, access, and source health are defined. CERT-In and DPDP timelines are evaluated separately.

### Vulnerability and Patch

Risk-based discovery, remediation, verification, exception, emergency patch, penetration-testing scope, dependency review, secure configuration, and unsupported-software restrictions proportionate to service.

### Incident Notification

Supplier notifies XYZ without undue delay under the contract and sufficiently early to support XYZ's own assessment. Contracts define incident categories, preliminary and detailed facts, channels, contacts, updates, evidence, root cause, and remediation. Contract timing never replaces CERT-In or DPDP legal analysis.

### Data Protection

Purpose, role, minimization, access, location, transfer, processor/subprocessor, retention, deletion, rights assistance, breach, encryption, key, audit, and return/exit controls.

### Security Audits and Testing

XYZ may review relevant assurance and, where justified, audit rights. Penetration testing and vulnerability summaries are current, scoped, and remediated. Independent audit access respects privacy, confidentiality, other customers, and law.

### Business Continuity and Disaster Recovery

Documented RTO/RPO, redundancy, backup, integrity, recovery tests, capacity, alternate provider/dependency, contacts, annual or risk-based tests, incident exercise, failure actions, and exit.

### Subcontractors and Fourth Parties

Advance disclosure/approval where material, flow-down requirements, inventory, data/access/location, due diligence, monitoring, incident notice, exit, and prohibition of unauthorized subcontracting.

### Secure Deletion and Exit

Return or securely delete XYZ data at termination or approved retention expiry, verify completion, remove access, revoke keys, return assets, preserve required evidence, identify backup deletion windows, support migration, and confirm subcontractor deletion.

### Regulatory Cooperation

Maintain qualified contacts and support relevant evidence, authority requests, CERT-In, DPDP, customer, and contractual processes, without compromising confidentiality or making unsupported legal representations.

## Contract Control

Each requirement must define applicability, owner, evidence, frequency, consequence, exception, remediation, and termination. Absence or ambiguity is a gap, not an assumed acceptance.
