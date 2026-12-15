# XYZ Technologies Pvt. Ltd. ISMS Manual

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-ISO-IMS-001 |
| Version | 1.0 |
| Owner | Information Security Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Review frequency | Annual and after material scope, risk, organizational, technology, or regulatory change |

> **Simulation notice:** XYZ Technologies Pvt. Ltd., this ISMS manual, its assessments, and its implementation state are fictional portfolio artifacts. The manual is neither certification evidence nor proof of control operation or legal compliance.

## 1. Status and Purpose

This manual describes the proposed and documented Information Security Management System (ISMS) for XYZ Technologies. It uses ISO/IEC 27001:2022 clauses 4-10 as the organizing framework without reproducing copyrighted standard text.

Throughout this manual:

- **Documented** means a Phase 1-5 artifact defines the intended process or responsibility.
- **Not verified** means no operating evidence, sustained implementation result, or independent assessment is available.
- **Not implemented** means the process or control has not been established in this simulated project.

No control is treated as implemented merely because this manual, a policy, a register, or a recommendation exists.

## 2. Scope and Objectives

The ISMS applies to the Phase 2 scope:

- Simulated Mumbai headquarters and approximately 250 employees.
- Executive, cybersecurity, IT, HR, customer delivery, sales, finance, administration, and vendor-management functions.
- Corporate identity, endpoints, network, cloud, applications, logging, backup, and managed-service technology.
- Customer, employee, commercial, security, cloud-configuration, and business-continuity information.
- Physical information-security considerations and relevant suppliers supporting covered services.

Customer-owned systems outside XYZ Technologies' contracted responsibility, real production data, general health and safety, formal legal determinations, penetration testing, and certification activities are outside scope.

The ISMS objectives are to:

1. Establish clear information-security governance and risk ownership.
2. Protect confidentiality, integrity, and availability in proportion to business need.
3. Link risks, assets, treatments, controls, owners, and evidence.
4. Maintain measurable oversight, periodic review, and corrective improvement.
5. Support responsible cloud and supplier governance without claiming legal compliance.

### Clause 4 - Context of the Organization

#### 4.1 Internal and External Issues

The documented company profile, scope statement, Phase 4 risks, and treatment plan identify cloud dependence, customer trust, ransomware, identity compromise, supplier concentration, privacy, availability, and regulatory change as relevant issues.

**Current state:** The context is documented. Formal periodic context review, evidence of decision-making, and approved issue-change criteria are not verified.

#### 4.2 Interested Parties and Requirements

The stakeholder register identifies the CEO, Information Security Manager, IT, SOC, HR, department heads, employees, supplier roles, and external assurance or service providers. Requirements include security, service continuity, privacy, contractual commitments, access, reporting, and incident coordination.

**Current state:** Stakeholders are documented. Legal, contractual, and regulatory obligations require qualified review before use in a real organization.

#### 4.3 ISMS Scope

The approved portfolio scope is the Phase 2 scope statement. Interfaces include customers, cloud suppliers, connectivity and SaaS suppliers, workforce activity, and managed physical or digital assets. Scope changes require Information Security Manager review and CEO approval where risk or accountability materially changes.

#### 4.4 ISMS Establishment and Improvement

The GRC framework, risk process, asset process, SoA, assessments, roadmap, evidence register, and corrective-action records collectively define the intended ISMS process model.

**Current state:** The process model is designed but not yet operating end to end.

### Clause 5 - Leadership

#### 5.1 Leadership and Commitment

The CEO sponsors the security program, approves risk appetite, provides executive escalation, and approves High or Critical residual-risk acceptance. The Information Security Manager has direct access to executive management and coordinates governance and reporting.

**Current state:** Roles are documented. Evidence of recurring executive review, resource approval, and decisions is not available.

#### 5.2 Policy

No stand-alone approved information-security policy exists in the repository. Phase 2 governance, Phase 3 classification and asset procedures, and Phase 4 risk policies form an intended policy hierarchy.

Planned policy commitments:

- Protect information according to business need and approved classification.
- Integrate risk-based decision-making and legal/contractual review.
- Assign ownership, competence, and accountability.
- Support measurable objectives and continual improvement.

The policy remains a Phase 5 implementation action.

#### 5.3 Roles, Responsibilities, and Authorities

Primary roles remain:

- **CEO:** executive sponsorship, strategy, funding decisions, High/Critical risk approval.
- **Information Security Manager:** ISMS ownership, risk coordination, SoA maintenance, evidence governance, reporting, escalation.
- **IT Manager:** technical control operation, identity, cloud, endpoint, network, backup, patching, and remediation.
- **SOC Analyst:** monitoring, event triage, incident escalation, and evidence preservation.
- **HR Manager:** screening coordination, workforce lifecycle, awareness, employee information, disciplinary coordination.
- **Department Heads:** business ownership, access approval, local control responsibility, and corrective action.
- **Vendor Manager:** supplier assurance, contract coordination, reassessment, and exit dependencies.
- **Employees:** authorized use, prompt reporting, awareness, and asset protection.

**Current state:** Governance and RACI responsibilities are documented; role acknowledgement and operating samples are not verified.

### Clause 6 - Planning

#### 6.1 Risks and Opportunities

The organization uses the Phase 4 5 by 5 methodology:

```text
Risk Score = Likelihood × Impact
```

Low is 1-4, Medium 5-9, High 10-16, and Critical 17-25. Inherent risk is assessed before existing controls. Residual risk is assessed only after the actual or explicitly stated assumed effectiveness of existing controls. Planned mitigations do not reduce residual risk.

Risk assessment results feed the risk treatment plan, Annex A register, SoA, objectives, resources, and management reporting.

#### 6.1.3 Risk Treatment

Treatment options are Avoid, Mitigate, Transfer, and Accept. Each plan identifies action, owner, target date, evidence need, and residual-risk review. High risk requires prioritized treatment and CEO consultation for temporary acceptance. Critical risk requires immediate executive escalation.

#### 6.2 Information Security Objectives

Proposed objectives include:

| Objective | Proposed measure | Owner | Review |
| --- | --- | --- | --- |
| Complete scheduled risk reviews | At least 95% of due risks reviewed | Information Security Manager | Quarterly |
| Treat High/Critical exposure | 100% have approved treatment plans | Information Security Manager and risk owners | Monthly/quarterly |
| Protect privileged access | 100% of defined privileged roles reviewed on schedule | IT Manager | Quarterly |
| Improve vulnerability action | No overdue Critical internet-facing remediation | IT Manager | Monthly |
| Validate resilience | Planned critical-service recovery tests completed | IT Manager and Department Heads | Semiannually |
| Maintain workforce awareness | At least 95% assigned completion | HR Manager | Quarterly |
| Verify supplier risk decisions | 100% of critical suppliers with current owner and review | Vendor Manager | Quarterly |

Targets are planning goals; no achievement is asserted.

#### 6.3 Planning of Changes

ISMS changes are proposed, assessed for scope, risk, documentation, evidence, role, dependency, approval, and rollback before implementation. The asset change process provides a technical starting point, but an enterprise ISMS change register is not yet operating.

### Clause 7 - Support

#### 7.1 Resources

The treatment plan identifies internal role time, cloud/identity platforms, audit and testing capability, awareness, evidence tooling, and supplier support as resource needs. The CEO resolves material resource constraints. No funding or resource commitment is fabricated.

#### 7.2 Competence

Role competence requirements must cover risk assessment, cloud security, monitoring, privacy handling, supplier assurance, incident response, evidence management, and audit skills. HR and managers determine training, experience, mentoring, or external support. Completion evidence is not collected.

#### 7.3 Awareness

Employees must understand relevant policy, asset handling, phishing reporting, data classification, access, incident reporting, and personal consequences. The awareness platform and HR responsibilities are documented, but campaign and completion evidence is Not Collected.

#### 7.4 Communication

Security communication is defined by audience, need, sensitivity, channel, owner, and frequency. Executive reporting is quarterly and incident-triggered. Critical incidents, privacy exposure, and intolerable risk require immediate escalation. Only authorized roles make external statements.

#### 7.5 Documented Information

Controlled information includes governance, scope, asset, risk, assessment, control, evidence, audit, and decision records. Documents use IDs, version, owner, approval authority, classification, and review frequency. Actual approval signatures and confidential evidence are not fabricated.

Creation, revision, access, retention, distribution, and disposal follow the simulated classification policy. Version history and repository access records remain evidence requirements.

### Clause 8 - Operation

#### 8.1 Operational Planning and Control

Operational security is planned through the asset lifecycle, risk treatment, owner assignments, evidence register, review procedure, and Annex A applicability decisions. Third-party and outsourced activities remain within supplier governance boundaries.

**Current state:** Planning artifacts exist. Control operation and effectiveness are generally Not Assessed.

#### 8.2 Operational Risk Assessment

Risks are reassessed quarterly for active High and Critical items, annually for the full register, and after incidents, critical vulnerabilities, supplier events, material changes, or acceptance expiry.

#### 8.3 Risk Treatment

Treatments are tracked from planned through verified completion. Implementation status may not be changed to Implemented until scope, operation, exceptions, and evidence are reviewed. Residual risk is recalculated separately and submitted to the correct authority.

### Clause 9 - Performance Evaluation

#### 9.1 Monitoring, Measurement, Analysis, and Evaluation

Proposed measures include risk-review completion, treatment coverage, overdue actions, valid acceptance rate, critical residual-risk count, asset ownership completeness, vulnerability remediation, access review, awareness, backup tests, supplier reviews, and evidence verification.

Metric records must identify owner, source, period, target, actual result, trend, interpretation, and action. No results are fabricated in this manual.

#### 9.2 Internal Audit

A documented, independent audit program must define scope, criteria, methods, independence, competence, frequency, reporting, and retention. Phase 8 is reserved for the future internal audit program, so Phase 5 does not claim any audit completion.

#### 9.3 Management Review

The CEO and executive management review the ISMS at least quarterly and after major incidents or material change. Required inputs include objectives, metrics, audit status, interested-party changes, context, risks, treatment, suppliers, incidents, nonconformity, improvement, and resources.

Outputs record scope or policy changes, objectives, resources, risk decisions, corrective action, and improvement. Minutes and action tracking are Not Collected.

### Clause 10 - Improvement

#### 10.1 Continual Improvement

The improvement cycle uses risk review, assessment gaps, treatment verification, objectives, incidents, metrics, audit, and management-review decisions. Improvement initiatives receive owners, dates, evidence, and effectiveness checks.

#### 10.2 Nonconformity and Corrective Action

The proposed process is:

1. Contain or control the immediate effect.
2. Record the issue, affected requirement, evidence, scope, and owner.
3. Determine root cause and whether similar conditions exist.
4. Select corrective action proportionate to consequence and risk.
5. Implement and preserve records.
6. Verify effectiveness and timing.
7. Reassess related risk, treatment, SoA, evidence, and documented information.

**Current state:** The process is designed; corrective-action records and effectiveness checks are Not Collected.

## Manual Limitations

This preliminary manual reflects documentation from Phases 1-5 only. No operating evidence, interviews, technical testing, legal analysis, independent audit, certification decision, or real organizational record exists in scope.
