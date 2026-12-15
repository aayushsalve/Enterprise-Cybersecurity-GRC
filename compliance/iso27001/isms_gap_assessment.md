# ISMS Preliminary Gap Assessment

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-ISO-GAP-001 |
| Version | 1.0 |
| Owner | Information Security Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Review frequency | Quarterly during implementation and after major change |

> **Simulation notice:** Every finding below is a simulated assessment finding for educational and portfolio use. It is not an audit result, factual statement about a real company, or evidence of legal or certification status.

## Assessment Objectives

The assessment identifies gaps between the documented Phases 1-4 baseline and the preliminary ISO/IEC 27001:2022 ISMS design. It prioritizes establishment, evidence, operating verification, and management oversight without asserting control conformity.

## Scope and Method

The review covers ISO clauses 4-10, all 93 Annex A controls, Phase 3 assets, Phase 4 risks, documented responsibilities, and current evidence requirements. The method compares documented practice with original summaries of expected practice and marks evidence unavailable where no operating record exists.

## Limitations

No interviews, technical inspection, sampling, live configuration review, legal interpretation, external assurance, or independent audit was performed. Findings reflect documentation and intentionally simulated assumptions only.

## Findings

| Finding ID | Reference | Current State | Expected State | Gap Description | Risk/Business Impact | Priority | Recommended Corrective Action | Responsible Role | Target |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FIND-ISO-001 | Clause 4.1 | Company profile and scope document context. | Periodic context review with changes and decisions. | No operating context-review cadence or evidence is defined. | New threats or business changes may not reach the ISMS. | High | Approve annual and event-triggered context review; record owners and decisions. | Information Security Manager Role | 2027-02-28 |
| FIND-ISO-002 | Clause 4.2 | Stakeholders are registered. | Relevant requirements are approved and tracked. | Interested-party requirements are not formally assigned or reviewed. | Contractual, customer, privacy, or supplier duties may be missed. | High | Validate requirements with qualified internal owners and record review outcomes. | Information Security Manager Role | 2027-03-15 |
| FIND-ISO-003 | Clause 5.2 | Governance principles exist; no approved standalone policy exists. | Controlled information-security policy with communication and review. | Policy hierarchy and senior approval are incomplete. | Conflicting or unclear direction may weaken ownership. | Critical | Draft, approve, publish, and record communication of the policy. | CEO | 2027-02-15 |
| FIND-ISO-004 | Clauses 5.1 and 5.3 | Roles and executive oversight are described. | Leadership acknowledges responsibilities and resources through records. | No approval, resource, or role-acceptance evidence is available. | ISMS actions may lack authority or resources. | High | Record simulated role confirmations, resource decisions, and escalation rights. | CEO | 2027-03-31 |
| FIND-ISO-005 | Clause 6.2 | Proposed objectives and KPIs exist. | Measurable, approved objectives with owners and results. | Objective approval and baseline performance are absent. | Management cannot evaluate achievement. | High | Approve a controlled objective register and define baselines and thresholds. | Information Security Manager Role | 2027-03-31 |
| FIND-ISO-006 | Clauses 6.1 and 8.2 | Thirty-two simulated risks are scored using a 5x5 model. | Periodic, evidence-informed reassessment and owner confirmation. | Risk assumptions are not backed by actual control evidence. | Current scores may misstate residual exposure. | Critical | Validate scenarios with owners and sample evidence; perform quarterly reassessment. | Information Security Manager Role | 2027-02-28 |
| FIND-ISO-007 | Clause 6.1.3 | Treatment plans exist for risks. | Approved treatment, completion evidence, and residual-risk validation. | Proposed mitigations remain planned. | R-001 to R-023 remain exposed to documented threats. | Critical | Prioritize P1/P2 treatments and verify completed actions before rescoring. | Risk Owners | 2027-04-30 |
| FIND-ISO-008 | Clause 7.2 | Role competence needs are described. | Competence matrix and verified qualification/training evidence. | Required competence is not measured or evidenced. | Errors and inconsistent decisions may persist. | High | Create role competence criteria and training plans with completion evidence. | HR Manager Role | 2027-04-30 |
| FIND-ISO-009 | Clause 7.3 | Awareness responsibility exists. | Completed awareness, reporting, and effectiveness records. | Training delivery and user outcomes are Not Collected. | Phishing R-002 and malware R-016 remain likely. | High | Approve a campaign plan and collect completion and reporting metrics. | HR Manager Role | 2027-03-31 |
| FIND-ISO-010 | Clauses 7.5.2 and 7.5.3 | Document IDs and metadata are present. | Approved version, access, review, retention, and distribution records. | Repository control and approval history are not evidenced. | Incorrect or unauthorized documents could be used. | High | Establish document control procedure, approval log, and access review. | Information Security Manager Role | 2027-03-15 |
| FIND-ISO-011 | Annex A 5.15, 5.18, 8.2, 8.5 | Access principles and risks are documented. | Current entitlement evidence and effective authentication operation. | Privileged and workforce access effectiveness is not verified. | R-003, R-004, R-007, R-008, and R-026. | Critical | Perform scoped access and privileged reviews; collect MFA and recertification evidence. | IT Manager Role | 2027-02-28 |
| FIND-ISO-012 | Annex A 8.8 and 8.9 | Patch and configuration risks are documented. | Timely vulnerability remediation and verified baselines. | Coverage, age, exceptions, and drift are unknown. | R-005, R-009, R-017, and R-027. | Critical | Define service levels, validate scanner coverage, and verify configuration compliance. | IT Manager Role | 2027-03-15 |
| FIND-ISO-013 | Annex A 8.15 and 8.16 | Monitoring roles and logging risks are documented. | Required sources, coverage, integrity, alerting, and review evidence. | Logging coverage and operation are Not Assessed. | R-018, R-019, and R-032 may delay detection. | Critical | Approve log catalog, source-health alerts, retention checks, and monitoring metrics. | Information Security Manager Role | 2027-03-31 |
| FIND-ISO-014 | Annex A 5.24-5.28 | Escalation roles and evidence-preservation risks are documented. | Approved incident, decision, response, lessons, and evidence procedures with exercises. | Operational incident package is future-phase work. | Response may be inconsistent and evidence unreliable. | High | Establish interim procedures and tabletop the highest-risk scenarios. | Information Security Manager Role | 2027-04-15 |
| FIND-ISO-015 | Annex A 5.30 and 8.13 | Backup and continuity risks and asset requirements are documented. | Tested restoration, dependencies, recovery objectives, and action closure. | No current recovery evidence exists. | R-010, R-011, R-013, R-020. | Critical | Complete restoration and continuity exercises for Critical assets. | IT Manager Role | 2027-03-31 |
| FIND-ISO-016 | Annex A 5.19-5.23 | Supplier scope and risks are documented. | Current due diligence, contract, cloud-responsibility, and reassessment evidence. | Supplier assurance and contractual controls are Not Assessed. | R-014 and R-028 could affect customer services. | High | Tier suppliers, collect assurance, review contracts, and define escalation. | Vendor Manager Role | 2027-05-31 |
| FIND-ISO-017 | Clause 9.1 | KPIs are described. | Defined methods, baselines, results, analysis, and action. | No operational metrics are collected. | Weak controls may remain invisible to leadership. | High | Approve KPI definitions and begin controlled quarterly collection. | Information Security Manager Role | 2027-04-30 |
| FIND-ISO-018 | Clause 9.2 | Internal audit is reserved for Phase 8. | Approved independent audit programme and completed results. | No audit evidence or auditor-independence controls exist. | Management lacks independent assurance. | High | Develop a risk-based audit programme in the approved later phase. | Information Security Manager Role | Phase 8 approval |
| FIND-ISO-019 | Clause 9.3 | Management review agenda is described. | Dated inputs, attendance, decisions, actions, and closure. | No review record or action history exists. | Executive direction and resource decisions may not be traceable. | High | Hold and retain a quarterly management review with owners and target dates. | CEO | 2027-03-31 |
| FIND-ISO-020 | Clause 10 | Review and corrective concepts are documented. | Root-cause analysis, corrective records, effectiveness validation, and improvement tracking. | No corrective-action records are available. | Repeated failures and overdue treatments may persist. | High | Establish a corrective-action register and effectiveness checks. | Information Security Manager Role | 2027-04-30 |

## Annex A Control Gap Summary

All 93 controls are recorded. Ninety-two are applicable and one, A.8.30, is currently not applicable because outsourced software development is not documented within scope. No control is marked Implemented. Partially Implemented controls have some Phase 1-4 governance or procedure documentation but no verified operating evidence; Not Assessed controls lack sufficient evidence for a preliminary implementation judgment.

## Cross-Cutting Gap Themes

- **Governance:** documented roles require approval, acknowledgements, resource records, and sustained executive review.
- **Operational security:** identity, endpoint, cloud, vulnerability, backup, monitoring, incident, and supplier controls need operating evidence.
- **Monitoring:** KPI definitions need source, baseline, owner, target, and result records.
- **Audit and assurance:** the audit program and independent review are future-phase work.
- **Improvement:** corrective actions and effectiveness evidence must be created after approved implementation.

The gap register is a simulated planning input and must not be converted into an audit conclusion without a controlled assessment.
