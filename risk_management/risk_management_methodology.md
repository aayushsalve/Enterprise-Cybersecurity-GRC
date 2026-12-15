# Cybersecurity Risk Management Methodology

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-RM-001 |
| Version | 1.0 |
| Owner | Information Security Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Review frequency | Annual and after material methodology, threat, or business change |

> **Simulation notice:** XYZ Technologies Pvt. Ltd. and all risk records are fictional and prepared for educational and portfolio purposes. This methodology is not an audit, legal opinion, certification, or claim of implemented control effectiveness.

## Purpose and Scope

This methodology establishes the process for identifying, analyzing, evaluating, treating, monitoring, and documenting cybersecurity risks across the organizational, information, technology, physical, cloud, and supplier scope defined in Phase 2. It applies to the Phase 3 asset inventory and to changes, incidents, dependencies, and processes that affect those assets.

## Risk Management Principles

- Risk management supports business objectives and informed decisions.
- Risk is owned by the accountable business or functional owner, not by the GRC coordinator.
- Inherent and residual risk are assessed separately.
- Existing controls reduce residual risk only when their operation and coverage are supported by documented assumptions or reviewable evidence.
- Planned controls have no effect on the current residual score.
- Uncertainty, missing ownership, unknown exposure, and weak evidence must not be treated as low risk.
- Acceptance is a time-bound decision, not the default response to overdue treatment.
- Confidentiality, integrity, availability, privacy, financial, contractual, regulatory, and operational consequences are considered.

## Risk Identification

Risks are identified from:

- Asset inventories, data classification, ownership, criticality, and technical architecture.
- Threat trends, vulnerabilities, incident lessons, phishing results, and security monitoring.
- Access, configuration, patching, cloud, backup, development, and supplier reviews.
- New projects, acquisitions, major changes, privacy assessments, continuity analysis, and exceptions.
- Internal audit observations, customer concerns, contractual changes, and regulatory applicability reviews.

Each scenario states a relevant asset, threat, vulnerability, event, and credible business consequence. Generic concerns without an asset and plausible consequence are returned for clarification.

## 5 by 5 Risk Model

### Likelihood Scale

| Score | Rating | Description |
| --- | --- | --- |
| 1 | Rare | Highly unlikely |
| 2 | Unlikely | Could occur occasionally |
| 3 | Possible | May occur under normal circumstances |
| 4 | Likely | Expected to occur |
| 5 | Almost Certain | Expected to occur frequently |

Likelihood considers threat capability and frequency, exposure, attractiveness, vulnerability prevalence, incident history, and control effectiveness. When data is unavailable, assessors record a justified conservative assumption rather than inventing historical evidence.

### Impact Scale

| Score | Rating | Description |
| --- | --- | --- |
| 1 | Insignificant | Minimal business impact |
| 2 | Minor | Limited disruption |
| 3 | Moderate | Noticeable operational impact |
| 4 | Major | Significant business disruption |
| 5 | Severe | Critical business or regulatory impact |

Impact is the highest credible consequence across people, confidentiality, integrity, availability, customer commitments, financial loss, privacy, contractual duties, and regulatory exposure.

### Risk Calculation and Categories

The score is:

```text
Risk Score = Likelihood × Impact
```

| Score | Risk level |
| --- | --- |
| 1-4 | Low |
| 5-9 | Medium |
| 10-16 | High |
| 17-25 | Critical |

## Risk Analysis

### Inherent Risk

Inherent risk is the likelihood and impact before considering existing controls. It answers what could happen in the unmitigated scenario for the stated asset and context.

### Existing Control Evaluation

Assessors document existing controls and rate their effectiveness only as:

- **Effective:** Supported design and operation assumptions indicate broad and reliable coverage.
- **Partially Effective:** Some applicable coverage exists, but scope, consistency, timeliness, or evidence is limited.
- **Ineffective:** No dependable control exists for the material failure mode or the known design or operation is inadequate.
- **Not Assessed:** Effectiveness is unknown; uncertainty is documented and should not be used to justify an automatic reduction.

The assessment considers design, scope, implementation, frequency, ownership, monitoring, and available evidence. Merely naming a policy, tool, or contractual clause does not reduce risk.

### Residual Risk

Residual risk is the likelihood and impact after considering the demonstrated or explicitly assumed effectiveness of existing controls. Proposed mitigations in a treatment plan do not reduce the current residual score. Residual likelihood and impact may remain unchanged where controls are ineffective or unverified.

## Risk Evaluation

The residual level is compared with the Phase 2 risk appetite:

- Low risk may be accepted locally where authority and criteria are met.
- Medium risk requires the Information Security Manager and accountable owner.
- High risk exceeds normal tolerance and requires prioritized treatment and CEO approval for temporary acceptance.
- Critical risk is outside appetite, requires immediate escalation and containment, and permits only explicit emergency acceptance by the CEO.

Evaluation also considers risk velocity, affected assets, aggregation, privacy harm, customer commitments, uncertainty, and concentration in a supplier or technology.

## Risk Treatment

Approved options are:

- **Avoid:** Stop or redesign the risky activity or capability.
- **Mitigate:** Reduce likelihood or impact through owned and verifiable actions.
- **Transfer:** Allocate defined exposure through contract, insurance, or service arrangements while retaining accountability for residual risk.
- **Accept:** Authorize retention of the current residual risk within the applicable authority, criteria, and expiry.

Treatment plans identify actions, owners, resources, milestones, target date, dependencies, intended effect, evidence of completion, and expected residual risk. A transfer does not guarantee performance by a counterparty and does not remove all operational or reputational exposure.

## Risk Ownership

The risk owner is the role accountable for the affected business objective and treatment decision. Common owners include the IT Manager, Information Security Manager, relevant Department Head, HR Manager, Vendor Manager, Application Delivery Lead, and CEO. Technical teams may be responsible for actions but do not become accountable solely because they implement controls.

## Risk Assessment Frequency

- At least quarterly reassessment of open High and Critical risks and all active treatment progress.
- Full register review at least annually.
- Annual owner confirmation for Low and Medium risks, with quarterly status monitoring.
- Event-driven reassessment after a significant incident, critical vulnerability, major technology or supplier change, material privacy event, repeated control failure, or change in appetite.
- Reassessment before an acceptance expires or a material treatment milestone is declared complete.

## Escalation

1. The risk owner records or confirms the scenario and notifies the Information Security Manager.
2. Immediate containment is considered where delay could materially increase harm.
3. High risks are reported to the CEO and treatment begins; Critical risks are escalated immediately.
4. Suspected privacy, customer, or regulatory consequences are referred to the designated legal/privacy coordination role.
5. Overdue treatment, worsening risk, failed controls, or expired acceptance is reassessed and re-escalated.
6. Only authorized roles make external, legal, customer, regulator, or media communications.

## Risk Acceptance Authority

| Residual level | Minimum approval authority |
| --- | --- |
| Low | Accountable Department Head; recorded by Information Security Manager |
| Medium | Information Security Manager and accountable Department Head/owner |
| High | CEO with Information Security Manager and affected owner consultation |
| Critical | CEO for an explicit documented emergency only, with executive-level review and immediate escalation |

Acceptance never overrides law, regulation, contract, or an available mandatory safeguard without qualified review.

## Documentation Requirements

Each registered risk records:

- Unique Risk ID and concise title.
- Asset and business context.
- Threat, vulnerability, event, and consequence.
- Existing controls and explicit effectiveness assumption.
- Inherent likelihood, impact, score, and level.
- Treatment strategy, planned mitigation, owner, target date, and status.
- Residual likelihood, impact, score, and level based only on current controls.
- Review date, decisions, dependencies, evidence references, and acceptance details where applicable.

Planned actions must not be described as implemented. Dates and approvals in this repository are simulated and do not represent actual evidence.
