# Data Classification Policy

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-AM-001 |
| Version | 1.0 |
| Owner | Information Security Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Review frequency | Annual and after material legal, business, or information-handling change |

> **Simulation notice:** XYZ Technologies Pvt. Ltd. and all information in this policy are fictional and created for educational and portfolio purposes. This policy is not legal advice, certification evidence, or a claim of compliance.

## Purpose

This policy establishes a consistent method to classify information so its business value, sensitivity, and potential harm determine access, protection, sharing, retention, and disposal.

## Scope

This policy applies to information in any format created, collected, processed, stored, transmitted, or disposed of by XYZ Technologies, including information on endpoints, applications, cloud services, networks, backups, removable media, paper, and third-party services.

## Classification Levels

The assigned level is the minimum protection requirement. If information combines multiple categories, the highest applicable level governs the complete item.

### Public

- **Definition:** Information approved for release outside the company without confidentiality restriction.
- **Examples:** Published service descriptions, approved vacancy notices, public website content, and approved portfolio material.
- **Impact if disclosed:** Little or no adverse impact is expected.
- **Access:** No access restriction after authorized publication.
- **Storage:** Approved public repositories or systems.
- **Encryption:** Not required for confidentiality, although transport security remains recommended.
- **Transmission:** Approved public channels; integrity should be protected.
- **Retention:** Retain according to the approved business and records schedule.
- **Secure disposal:** Routine deletion or recycling is permitted after retention obligations expire and publication records are updated.

### Internal

- **Definition:** Routine business information intended for employees and authorized service providers but not approved for public release.
- **Examples:** Internal notices, routine procedures, non-sensitive operational plans, and general project documentation.
- **Impact if disclosed:** Limited embarrassment, inconvenience, operational cost, or reduced trust.
- **Access:** Workforce and approved providers with a business need.
- **Storage:** Company-managed systems or an approved third-party service.
- **Encryption:** Encryption is required on portable devices and externally transmitted content; approved managed storage controls apply elsewhere.
- **Transmission:** Use authenticated company channels. Public links and personal accounts are prohibited.
- **Retention:** Retain under the applicable business schedule; delete when no longer required.
- **Secure disposal:** Delete through controlled processes or use approved media sanitization.

### Confidential

- **Definition:** Information whose unauthorized disclosure, alteration, or loss could cause material business, customer, employee, financial, or contractual harm.
- **Examples:** Customer business information, contracts, project designs, security metrics, commercial records, source code, and most employee data.
- **Impact if disclosed:** Material service, financial, contractual, privacy, reputational, or competitive harm.
- **Access:** Least-privilege, role-based access approved by the asset or data owner. Privileged access requires additional control.
- **Storage:** Approved managed repositories with access logging, backup, and security monitoring. Local storage is limited to business need.
- **Encryption:** Encryption at rest and in transit is required for cloud, portable, backup, or externally transmitted copies.
- **Transmission:** Approved encrypted channels, recipient verification, and link restrictions are required. Prohibit open public sharing.
- **Retention:** Use the approved schedule and legal or contractual hold process; unnecessary duplicate copies must be removed.
- **Secure disposal:** Use approved cryptographic erasure, secure deletion, or destruction with appropriate evidence for managed assets.

### Restricted

- **Definition:** Highly sensitive information requiring the strongest available protection because compromise could cause severe harm.
- **Examples:** Authentication secrets, privileged-access data, detailed incident evidence, sensitive employee or customer data, critical security configurations, recovery keys, and cryptographic material.
- **Impact if disclosed:** Severe customer or employee harm, major service disruption, significant financial loss, regulatory exposure, or systemic compromise.
- **Access:** Explicit need-to-know approval, named roles, least privilege, multi-factor authentication, and periodic recertification. Emergency access must be logged and reviewed.
- **Storage:** Approved restricted repositories with strong encryption, segregation, logging, monitoring, protected backups, and restricted administration.
- **Encryption:** Strong approved encryption at rest and in transit is mandatory; keys are separated from the protected information.
- **Transmission:** Approved secure transfer only, with verified recipients and documented business purpose. Prohibit personal email, consumer file sharing, and unmanaged media.
- **Retention:** Minimize retention to the shortest approved period compatible with legal, contractual, investigation, and business needs.
- **Secure disposal:** Verified secure deletion, cryptographic erasure, or physical destruction. Retain destruction or sanitization evidence where required.

## Data Ownership

Each information set or business system must have an accountable business owner. The owner determines the classification, business use, access approval, retention requirements, and acceptable sharing. The technical custodian implements safeguards but does not change the classification without owner and Information Security Manager review.

## Data Handling Responsibilities

- **Information Security Manager:** Maintains this policy, classification guidance, and exception process.
- **Data or Asset Owner:** Assigns and periodically reviews classification and approves access and sharing.
- **IT Manager and Custodians:** Implement approved storage, encryption, backup, logging, access, and disposal controls.
- **Department Heads:** Ensure staff understand information handling duties and report incidents.
- **HR Manager:** Coordinates employee awareness and lifecycle requirements.
- **Employees and Contractors:** Apply the assigned classification, use approved services, and report loss or misclassification.
- **Vendor Manager:** Ensures contractual and security requirements for third-party information handling.

## Data Labelling

Confidential and Restricted information must be labelled in the document header, file metadata, repository, email handling, or system interface where supported. Physical media and exports must display the applicable label. If automated labelling is unavailable, the owner must ensure an equivalent visible instruction and handling record.

## Data Sharing

Information may be shared only with a verified recipient, approved business purpose, and minimum necessary content. Owners must approve external sharing of Confidential or Restricted information. Public sharing is permitted only for explicitly approved Public information.

## Third-Party Data Sharing

Before sharing, the Vendor Manager and relevant data owner must confirm supplier need, contractual obligations, security requirements, location and retention boundaries, incident notification, access controls, return or deletion duties, and reassessment requirements. Supplier handling must not reduce XYZ Technologies' classification or control obligations.

## Personal Data Handling

Personal data must be limited to a defined purpose, accessed on a need-to-know basis, retained no longer than approved, protected according to sensitivity, and corrected or deleted through authorized processes. Suspected unauthorized access, loss, or disclosure must be immediately reported to the Information Security Manager and designated privacy/legal coordination role. Applicable obligations require qualified legal validation.

## Classification Review

Data owners review classification at least annually, and additionally after major business, technology, legal, sharing, retention, or incident changes. Asset reviews must compare system classification with the information actually processed.

## Violations and Exceptions

Potential violations are reported to the Information Security Manager and relevant Department Head. Emergency containment may be performed without waiting for approval. Exceptions must be documented, risk-assessed, time-limited, and approved by the Information Security Manager and accountable owner. High or critical residual risk follows the CEO approval and escalation thresholds in the risk appetite statement.

## Enforcement

Violations may result in access restriction, corrective action, retraining, or disciplinary measures coordinated by HR and management, subject to applicable employment and legal requirements.
