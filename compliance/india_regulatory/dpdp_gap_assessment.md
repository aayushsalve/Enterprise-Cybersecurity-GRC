# Simulated DPDP Act and Rules Gap Assessment

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-IN-DPDP-GAP-001 |
| Version | 1.0 |
| Owner | Information Security Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Review frequency | Quarterly until phased commencement is complete and annually thereafter |
| Position date | 2026-12-15 |

> **Educational legal disclaimer:** This document is a fictional readiness assessment, not legal advice. It distinguishes currently commenced administrative provisions from deferred substantive duties.

## Processing Context

XYZ likely determines processing purposes for employee, applicant, customer-support, contract, security, and service-management data. It may act as a Data Processor where a contract limits processing to a customer's instructions. Its HRIS, customer database, collaboration, identity, security monitoring, and supplier platforms contain or process personal data.

## Data Fiduciary and Role Assessment

The organization should maintain a processing-purpose inventory for:

- Whether XYZ is Data Fiduciary or Data Processor for each activity.
- Data categories, subjects, purpose, source, recipient, processor, location, retention, rights channel, and security owner.
- Consent or other lawful-use assumptions, including employment and statutory processing as reviewed by qualified counsel.
- Cross-border, child, disability-guardian, government-request, or Significant Data Fiduciary conditions.

No complete inventory or legal role conclusion is currently evidenced.

## Commencement Categories

### Currently In Force

- DPDP Act definitions and Board/administrative provisions listed in the 13 November 2025 commencement notification.
- Section 6(9) and section 27(1)(d) from 13 November 2026.
- Rules 1, 2, and 17-21 from 13 November 2025.
- Rule 4, Consent Manager registration and duties, from 13 November 2026.

### Not Yet In Force

- Substantive processing, notice, rights, safeguards, breach, children's, retention, Significant Data Fiduciary, and penalty provisions listed on the 18-month track.
- Rules 3, 5-16, 22-23.

These are treated as taking effect on 13 May 2027 for project planning, subject to recheck of the Official Gazette and any subsequent notification.

### Conditional

- Consent Manager role, child or disability processing, specified exemptions, State processing, and Significant Data Fiduciary obligations.
- Service-specific CERT-In provider duties are separate from the DPDP conditional analysis.

### Recommended Readiness

Privacy inventories, notices, consent and rights workflows, security safeguards, breach templates, retention, contracts, evidence, and legal monitoring may be prepared before commencement. Preparation does not change legal status.

## Gap Findings

| Gap ID | Legal Reference | Requirement | Current State | Expected State | Applicability | Gap Description | Risk Impact | Priority | Responsible Role | Recommended Action | Required Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DPDP-GAP-001 | Act ss.3-4 and Rules 3 | Scope and processing notice | Asset/data categories are described. | Complete processing inventory and approved notices. | Not yet in force; preparation required | No purpose-level Data Principal, recipient, location, or notice record exists. | R-003; R-007; R-021 | Critical | HR and Information Security Managers | Complete data mapping and draft notices for qualified legal review. | Processing register and approved notices |
| DPDP-GAP-002 | Act ss.5-7 and Rules 3 | Notice, consent, and lawful use | Consent and rights are not governed by an implemented workflow. | Traceable lawful basis, consent, withdrawal, and purpose decisions. | Not yet in force; applicability depends on processing | No complete consent/legitimate-use assessment. | R-007; R-021 | Critical | Information Security Manager Role | Review each purpose and implement consent or other-use logic as legally validated. | Purpose decisions, notices, consent/withdrawal record |
| DPDP-GAP-003 | Act ss.6 and 11; Rule 14 | Data Principal requests | No request-handling procedure is documented. | Verified intake, search, correction, update, erasure, response, and nominee handling. | Not yet in force | Rights requests could be missed or inconsistently fulfilled. | R-021 | High | Human Resources Manager Role | Design and tabletop a request process and identity-verification standard. | Request register, workflow, response records |
| DPDP-GAP-004 | Act s.8 and Rule 6 | Reasonable security safeguards | Encryption, access, logs, backup, and contracts are planned. | Effective Rule 6 safeguards including one-year security logs and processor contracts. | Not yet in force | Operation, scope, and evidence are unverified. | R-003; R-007; R-021; R-028 | Critical | IT Manager Role | Implement a Rule 6 control/evidence matrix and validate data-processors. | Encryption, access, monitoring, backup, contract samples |
| DPDP-GAP-005 | Act s.8(6); Rule 7 | Personal data breach management | Broad incident escalation exists. | Timely affected-person and Board notification process after commencement. | Not yet in force; readiness required | No DPDP-specific decision, content, recipient, or 72-hour tracking workflow exists. | R-003; R-021; R-032 | Critical | Information Security Manager Role | Prepare parallel DPDP and CERT-In workflows and exercise them. | Incident clock, decision, notifications, detailed report |
| DPDP-GAP-006 | Act s.8(7); Rule 8 | Retention and erasure | Classification policy defines broad retention principles. | Purpose-specific periods, inactivity trigger, notice, deletion, and one-year processing records/logs. | Not yet in force | No complete retention schedule or deletion evidence exists. | R-021; R-030 | High | HR and Information Security Managers | Create a schedule linked to processing purposes and systems. | Retention schedule, deletion and processor records |
| DPDP-GAP-007 | Act s.8(2); Rule 9 | Processing-question contact | No role-based Data Principal contact is published. | Approved DPO, if applicable, or other contact and rights-response mechanism. | Not yet in force | Individuals have no documented channel. | R-021 | High | HR Manager Role | Establish role-based privacy contact and workflow. | Published contact, request records |
| DPDP-GAP-008 | Act s.9; Rules 10-12 | Children | No child-processing scope analysis exists. | Verified consent and restrictions, or documented non-applicability/exemption. | Conditional and not yet in force | Applicability is unknown. | R-021 | High | HR Manager Role | Screen products and HR/customer processes for child data. | Applicability assessment and consent process |
| DPDP-GAP-009 | Act s.9; Rule 11 | Persons with disability and lawful guardian | No applicability assessment exists. | Guardian verification where the rule applies. | Conditional and not yet in force | Affected processing could lack due verification. | R-021 | Medium | HR Manager Role | Document screen and applicable guardian workflow. | Applicability and verification record |
| DPDP-GAP-010 | Act s.10; Rule 13 | Significant Data Fiduciary readiness | No designation is established. | Monitor official designation and apply additional duties if applicable. | Conditional and not yet in force | Business volume, sensitivity, or future notification could change status. | R-021 | High | CEO | Reassess status quarterly and after material growth or government notice. | SDF analysis, DPIA/audit readiness |
| DPDP-GAP-011 | Act s.8 and Rules 6/8 | Data Processor contracts and controls | Supplier risk requirements are broad. | Contractual privacy, safeguard, breach, retention, deletion, and assistance obligations. | Not yet in force | Cloud and HR SaaS contracts may not contain required detail. | R-014; R-028 | High | Vendor Manager Role | Add processor/fiduciary role, instruction, safeguard, breach, deletion, and evidence terms. | Contract review and supplier confirmation |
| DPDP-GAP-012 | Act ss.28-34; Rules 17-23 | Board procedures and enforcement | Definitions and Board administrative framework are in force. | Prepared legal intake, response, preservation, and qualified advice. | Partially commenced; substantive enforcement deferred | No Board-response playbook exists. | R-021; R-032 | High | CEO | Create legal escalation and evidence package; monitor Board procedures. | Regulatory request and response record |

## Remediation Approach

1. Complete processing inventory and role analysis.
2. Reconcile data with Phase 3 assets and Phase 4 privacy risks.
3. Prepare notices, consent, rights, breach, retention, erasure, processor, and SDF processes.
4. Align security safeguards with the Phase 5 control/evidence framework.
5. Recheck commencement and Board publications quarterly.
6. Validate every binding interpretation with qualified Indian counsel.

No obligation is marked Implemented in the associated register.
