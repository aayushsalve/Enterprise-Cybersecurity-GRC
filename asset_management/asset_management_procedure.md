# Asset Management Procedure

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-AM-002 |
| Version | 1.0 |
| Owner | IT Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Review frequency | Annual and after significant lifecycle, technology, or business process change |

> **Simulation notice:** All assets, records, roles, and scenarios are fictional and prepared for educational and portfolio use. This procedure does not represent actual control operation or assessment evidence.

## Purpose and Principles

This procedure establishes a traceable lifecycle for information, hardware, software, cloud resources, and services. Every asset must have an identifier, owner, custodian, classification, criticality, lifecycle state, and defined security requirements proportionate to its use.

## Responsibilities

### Information Security Manager

Maintains the asset-management governance requirements, validates classifications and security requirements, defines escalation criteria, coordinates risk exceptions, and reports material inventory or control gaps.

### IT Manager

Owns operational asset administration, inventory accuracy, technical configuration, maintenance, reconciliation, decommissioning coordination, and evidence from custodians. The IT Manager is accountable for systems under IT Operations and coordinates with other business owners.

### Asset Owner

Approves business use, classification, criticality, access, retention, continuity expectations, accepted transfer, and final removal. The owner understands business value and must not delegate accountability to a custodian.

### Asset Custodian

Implements operational safeguards, records technical details, monitors health, applies approved changes and patches, produces evidence, and reports discrepancies to the owner and IT Manager.

### Department Heads

Identify departmental assets, approve user access, initiate ownership changes, report joiner/mover/leaver and service changes, and escalate missing or unsuitable controls.

### Employees

Use assets only as authorized, protect assigned equipment, report loss or suspicious activity promptly, follow return requirements, and do not install unapproved software or move information to unapproved services.

### Vendor Manager

Coordinates supplier-owned or supplier-supported asset identification, contract requirements, assurance evidence, security contacts, access expiry, and return or deletion obligations.

## Lifecycle Procedure

### 1. Asset Identification

The requester, custodian, discovery tool, or Department Head identifies new or changed hardware, software, cloud resource, data set, application, service, or supplier dependency. Discovery findings are compared with the authorized inventory. Unauthorized or unrecognized assets are quarantined, investigated, and escalated.

### 2. Asset Registration

The custodian records the required inventory fields before production use, including unique Asset ID, category, description, department, owner, custodian, location, deployment model, classification, criticality, CIA ratings, exposure, personal-data flag, vendor, lifecycle state, review dates, and security requirements.

Asset IDs are stable and never reused. If an asset is replaced, the replacement receives a new ID and the previous item is marked through its lifecycle history.

### 3. Asset Classification

The asset owner assigns Public, Internal, Confidential, or Restricted based on the highest classification of information processed, stored, or accessed. The owner also assigns Low, Medium, High, or Critical business criticality and Low, Medium, or High confidentiality, integrity, and availability requirements. The Information Security Manager reviews unusual or disputed classifications.

### 4. Asset Ownership Assignment

Every asset must have one accountable business owner and one or more documented technical custodians. An asset may not enter service without an owner. Transfers require written acceptance by the new owner and update of access, support, and continuity responsibilities.

### 5. Asset Acquisition

The requester obtains business, budget, licensing, architecture, security, privacy, supplier, and support approval appropriate to criticality. New suppliers or substantial changes involving Restricted data or critical services require consultation with the Information Security Manager and Vendor Manager.

### 6. Asset Deployment

Before deployment, the custodian verifies supported versions, approved architecture, secure configuration, logging, vulnerability status, malware protection, encryption, backup, network restrictions, inventory registration, support contact, and test results. Production use requires technical approval from the IT Manager and business acceptance from the owner.

### 7. Asset Configuration

Custodians apply approved hardening and configuration standards, remove unnecessary services and accounts, protect administration, record deviations, and control changes. Changes are tested, approved, logged, and recoverable. Configuration drift is remediated or risk-assessed.

### 8. Asset Access Management

Department Heads or owners approve access based on role and need. The IT Manager ensures provisioning uses authenticated, unique identities and least privilege. Restricted and critical assets require MFA and periodic access recertification. Temporary or emergency access is time-limited, logged, and reviewed.

### 9. Asset Monitoring

Custodians monitor availability, health, security events, vulnerabilities, configuration changes, license status, expiry, and unauthorized access. Security events are sent to the SOC where required. Monitoring gaps affecting Critical or High assets are escalated promptly.

### 10. Asset Maintenance

Maintenance includes approved patching, upgrades, replacement planning, license renewal, support renewal, backups, recovery tests, physical servicing, and corrective actions. Unsupported assets require documented migration planning or a time-limited exception accepted under the risk appetite statement.

### 11. Asset Review

Reviews use the asset review checklist and occur:

- **Quarterly:** Critical assets and those that are internet-facing or process Restricted data.
- **Semiannually:** High and Medium assets and standard managed endpoints.
- **Annually:** Low or Public assets.
- **Event-driven:** After ownership, deployment, major configuration, supplier, incident, legal, or business impact change.

The review validates inventory accuracy, owner, custodian, classification, criticality, access, patching, encryption, monitoring, backup, supplier status, lifecycle status, and evidence currency. A review status of “Not Assessed” is not evidence of conformity.

### 12. Asset Transfer

Transfers between departments, sites, users, owners, or third parties require asset identification, approval, custody record, data-removal or access-validation decision, updated location and ownership, and acceptance by the receiving party. Restricted assets require Information Security Manager review.

### 13. Asset Decommissioning

The owner approves retirement based on replacement, obsolescence, contract expiry, or loss of business need. The custodian preserves required records, transfers ownership of necessary information, removes access and monitoring connections, revokes credentials and certificates, terminates licenses, updates dependencies, and changes the inventory lifecycle state.

### 14. Secure Disposal

Confidential or Restricted information and all authentication material are removed using an approved sanitization or destruction method proportionate to media type and risk. Disposal vendors must be authorized and provide required evidence. Inventory and disposal records reference the Asset ID without embedding secrets or personal data.

### 15. Lost or Stolen Asset Handling

Employees report loss or suspected theft immediately to the IT Manager and Information Security Manager. The IT Manager restricts access, revokes sessions and credentials, locates or remotely wipes the device if authorized, and preserves records. The Information Security Manager determines incident escalation, privacy impact review, and management notification. Law-enforcement or external communication occurs only through authorized roles.

### 16. Cloud Asset Management

Cloud subscriptions, workloads, services, identities, storage, network components, APIs, repositories, and material SaaS services are inventoried through configuration exports and owner confirmation. Custodians define the shared-responsibility boundary, enabled security services, region, data classification, access, logging, backup, recovery, encryption, expiry, and supplier owner. Ephemeral resources are tracked through tags and authoritative service inventories.

### 17. Software Asset Management

Software assets include operating systems, licensed applications, SaaS services, open-source components, and approved internal software. The inventory records authorization, business purpose, supported version, publisher or vendor, license scope, installation or subscription, and decommission date where applicable. Unauthorized or unsupported software is removed, migrated, or placed under a time-limited exception.

### 18. Asset Inventory Reconciliation

The IT Manager coordinates reconciliation at least quarterly for Critical and High assets and semiannually for the full inventory. Sources include endpoint management, network discovery, cloud configuration, software inventory, procurement, service-management records, HR lifecycle data, backup systems, and supplier inventories. Differences are investigated, assigned, and closed or accepted through documented authority.

## Approval and Escalation

- Routine asset registration and technical deployment: IT Manager or delegated custodian.
- Restricted or critical asset entry: Information Security Manager and accountable business owner consultation.
- Ownership and classification changes: current and proposed owner; Information Security Manager for disputed or Restricted classification.
- Security exceptions: Information Security Manager and accountable owner, with CEO approval for high or critical residual risk.
- Missing owner, custodian, classification, or required control: service escalation to the IT Manager and Information Security Manager.
- Potential compromise, data loss, or critical asset outage: immediate escalation to the Information Security Manager and activation of the applicable incident procedure.
- Repeated inventory discrepancies or overdue remediation: escalation through executive management review.

All Phase 3 records are planning and simulated inventory artifacts; “Not Assessed” checklist statuses must not be changed without reviewable evidence.
