# Asset Management Control Reference Mapping

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-AM-003 |
| Version | 1.0 |
| Owner | Information Security Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Review frequency | Annual and after framework-version change |

> **Simulation and interpretation notice:** This is a reference mapping for portfolio planning. It is not a conformity statement, certification, audit result, legal opinion, or implementation assessment. Control identifiers and names were checked on 2026-12-15 against the official sources listed below. Organizations must obtain and use appropriately licensed current publications for real-world application.

## Mapping Method

Each row identifies an asset-management activity and a conceptually related reference from ISO/IEC 27001:2022 Annex A, NIST CSF 2.0, or CIS Controls v8.1. Frameworks use different structures and levels of prescription, so a mapping does not imply equivalence, sufficient implementation, or transferred test evidence.

## ISO/IEC 27001:2022 Annex A References

Only short control identifiers and titles are used; the standard's licensed requirement and guidance text is not reproduced.

| ISO reference | Official short title | Asset-management relevance |
| --- | --- | --- |
| A.5.9 | Inventory of information and other associated assets | Supports complete asset identification, documented inventory, and assigned ownership. |
| A.5.10 | Acceptable use of information and other associated assets | Connects employee handling duties with authorized asset use. |
| A.5.11 | Return of assets | Supports return and custody during transfer, termination, or end of assignment. |
| A.5.12 | Classification of information | Connects business value and sensitivity to handling and protection decisions. |
| A.5.13 | Labelling of information | Supports visible or metadata-based classification labels. |
| A.5.14 | Information transfer | Supports secure internal, external, and third-party transmission. |
| A.7.9 | Security of assets off-premises | Applies to laptops, mobile devices, remote workers, and approved offsite media. |
| A.7.10 | Storage media | Supports managed use, storage, protection, and lifecycle treatment of media. |
| A.7.14 | Secure disposal or re-use of equipment | Supports controlled decommissioning, sanitization, and disposal. |
| A.8.1 | User endpoint devices | Supports managed and protected laptop, desktop, and mobile endpoints. |
| A.8.9 | Configuration management | Supports baseline, monitoring, change control, and drift correction. |
| A.8.10 | Information deletion | Supports deletion when records reach approved retention or transfer boundaries. |
| A.8.19 | Installation of software on operational systems | Supports software authorization, support status, and controlled installation. |
| A.8.20 | Network security | Supports inventory-aware network controls for managed assets. |

## NIST CSF 2.0 References

CSF 2.0 is organized around outcomes rather than a prescriptive control checklist. The mappings below identify related outcomes; actual Profiles and evidence would be required for assessment.

| CSF outcome | Related asset-management activity |
| --- | --- |
| ID.AM-01 | Maintain inventories of organization-managed hardware. |
| ID.AM-02 | Maintain inventories of software, services, and systems managed by the organization. |
| ID.AM-03 | Represent and maintain authorized network communication and data flows to support asset context. |
| ID.AM-04 | Maintain inventories of supplier services and other externally provided services. |
| ID.AM-05 | Prioritize assets based on classification, criticality, business value, and impact. |
| ID.AM-07 | Maintain inventories and identify data through the information and asset lifecycle. |
| ID.AM-08 | Manage platforms and systems throughout their lifecycle. |
| PR.AA-05 | Apply and periodically review appropriate physical and logical access permissions. |
| PR.DS-01 | Protect data at rest in proportion to classification and risk. |
| PR.DS-02 | Protect data in transit in proportion to classification and risk. |
| PR.PS-01 | Apply configuration management practices to platforms and systems. |
| PR.PS-02 | Maintain, replace, and remove software commensurate with risk. |
| PR.PS-03 | Maintain, replace, and remove hardware commensurate with risk. |
| DE.CM-01 | Monitor networks and network services for potentially adverse events. |

## CIS Controls v8.1 References

| CIS reference | Official title | Asset-management relevance |
| --- | --- | --- |
| Control 1 | Inventory and Control of Enterprise Assets | Establishes an authorized asset population and manages unauthorized, discovered, and lifecycle-changing devices. |
| Safeguard 1.1 | Establish and Maintain Detailed Enterprise Asset Inventory | Directly supports the detailed fields, owner, department, location, and recurring review represented in `asset_inventory.csv`. |
| Safeguard 1.2 | Address Unauthorized Assets | Supports quarantine, removal, or other remediation of assets not approved for the environment. |
| Safeguard 1.3 | Utilize an Active Discovery Tool | Supports comparison of the register with dynamically discovered assets. |
| Safeguard 1.4 | Use Dynamic Host Configuration Protocol (DHCP) Logging to Update Enterprise Asset Inventory | Supports network-based reconciliation of connected assets. |
| Safeguard 1.5 | Use a Passive Asset Discovery Tool | Supports discovery where active scanning is inappropriate or incomplete. |
| Control 2 | Inventory and Control of Software Assets | Establishes authorization and lifecycle visibility for installed and subscribed software. |
| Safeguard 2.1 | Establish and Maintain a Software Inventory | Supports the software, version, vendor, business purpose, and lifecycle information in the inventory. |
| Safeguard 2.2 | Ensure Authorized Software is Currently Supported | Supports removal, upgrade, or governed exception for unsupported software. |
| Control 3 | Data Protection | Supports classification-led protection and data lifecycle safeguards. |

## Reference-to-Artifact Traceability

| Phase 3 activity | Primary artifacts |
| --- | --- |
| Asset and service identification | `asset_inventory.csv`, `asset_ownership_matrix.csv`, Asset Management Procedure |
| Data classification and handling | Data Classification Policy, asset inventory classification and requirements fields |
| Ownership and access decisions | Asset Ownership Matrix, Asset Management Procedure, RACI matrix |
| Lifecycle management and disposal | Asset Management Procedure, Asset Review Checklist |
| Inventory reconciliation | Asset Management Procedure, Asset Review Checklist, `scripts/validate_assets.py` |

## Assessment Boundary

The inventory and procedure describe intended governance. The review checklist intentionally begins with every status set to `Not Assessed`. No row in this mapping demonstrates that a safeguard exists, operates effectively, or is suitable for a real organization.

## Official Verification Sources

- [ISO/IEC 27001:2022 - ISO](https://www.iso.org/standard/27001)
- [ISO Online Browsing Platform: ISO/IEC 27001:2022](https://www.iso.org/obp/ui/en/#!iso:std:iso-iec:27001:ed-2:v1:en)
- [NIST Cybersecurity Framework (CSF) 2.0, CSWP 29](https://doi.org/10.6028/NIST.CSWP.29)
- [NIST CSF 2.0 Reference Tool](https://csrc.nist.gov/Projects/Cybersecurity-Framework/Filters#/csf/filters)
- [CIS Control 1: Inventory and Control of Enterprise Assets](https://cas.docs.cisecurity.org/en/latest/source/Controls1/)
- [CIS Control 2: Inventory and Control of Software Assets](https://cas.docs.cisecurity.org/en/latest/source/Controls2/)
- [CIS Controls v8.1](https://www.cisecurity.org/controls/v8-1)
