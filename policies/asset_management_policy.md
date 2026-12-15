# Asset Management Policy

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-POL-009 |
| Version | 0.1 |
| Owner | IT Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Status | Draft |
| Review frequency | Annual and after major lifecycle, discovery, or business change |

> **Draft simulation notice:** This policy is unapproved. It governs the intended lifecycle for fictional Phase 3 assets.

## Asset Ownership

Every asset must have an accountable business owner and a technical custodian. Ownership cannot be replaced by technical custody. Owners approve business use, classification, criticality, access, retention, continuity, transfer, and final removal.

## Asset Inventory

Hardware, endpoints, network devices, cloud resources, virtual systems, databases, applications, SaaS, software, storage, backup, security tools, information, and material supplier services are inventoried when they can process, store, transmit, protect, or materially support in-scope information and services.

## Asset Registration

Before production use, the custodian records unique ID, name, category, description, department, owner, custodian, location, deployment, platform, classification, criticality, CIA requirements, internet exposure, personal-data flag, vendor, lifecycle status, review dates, and security requirements. Asset IDs are not reused.

## Asset Classification

Assets are classified according to the highest data handled: Public, Internal, Confidential, or Restricted. Business criticality uses Low, Medium, High, or Critical, and CIA requirements use Low, Medium, or High.

## Acceptable Handling

Assets are used only for authorized business purposes, protected from loss, misuse, malware, exposure, unauthorized software, and unsupported configuration, and processed through approved access, backup, monitoring, and transfer controls.

## Asset Transfer

Transfers require current and receiving owner/custodian, custody record, access and data review, location update, security requirements, and acceptance. Restricted or Critical transfers require Information Security Manager review.

## Maintenance

Assets receive supported versions, approved patches, configuration, licensing, repair, firmware, backup, monitoring, supplier maintenance, and evidence review. Unsupported assets are removed, migrated, or placed under a risk-assessed, time-limited exception.

## Monitoring

Custodians monitor health, availability, vulnerabilities, configuration, patch status, endpoint protection, discovery, unauthorized connections, lifecycle, license, and supplier changes. Critical monitoring gaps are escalated to the IT Manager and Information Security Manager.

## Software Asset Management

All installed or subscribed software must be authorized and linked to owner, business purpose, publisher/vendor, supported version, deployment, licensing, criticality, and lifecycle. Unauthorized or unsupported software is removed or governed by an approved exception.

## Cloud Asset Management

Cloud identities, subscriptions, workloads, data stores, networks, repositories, APIs, SaaS, and critical supplier dependencies are inventoried through authoritative configuration exports and owner confirmation. Shared responsibility, region, tags, access, logging, backup, encryption, expiry, and data classification are documented.

## Lost or Stolen Asset Reporting

Employees report loss, theft, or unexplained absence immediately. IT may revoke sessions, restrict accounts, locate or remotely wipe managed devices, and preserve records. The Information Security Manager determines incident, privacy, and management escalation.

## Decommissioning

Retirement requires business approval, dependency review, preservation of necessary records, transfer of information, access removal, session and credential revocation, monitoring and license changes, supplier notice, and lifecycle update.

## Secure Disposal

Confidential and Restricted information, keys, credentials, logs, and storage are sanitized or destroyed using an approved method proportionate to media risk. Physical disposal records and vendor evidence reference the Asset ID without exposing content.

## Inventory Reconciliation

The IT Manager coordinates:

- Quarterly reconciliation for Critical and High assets.
- Semiannual full reconciliation.
- Event-driven review after acquisition, disposal, transfer, incident, cloud, supplier, or ownership change.

Authoritative sources include endpoint and network discovery, cloud configuration, SaaS and software lists, procurement, service management, HR, backup, vulnerability, and supplier records.

## Review and Exceptions

The Information Security Manager and owners review classification and security requirements. Missing ownership, classification, criticality, or required safeguards are escalated and may block service approval. Exceptions require expiry, compensating controls, and risk authority.
