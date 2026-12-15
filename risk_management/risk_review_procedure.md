# Risk Review and Monitoring Procedure

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-RM-004 |
| Version | 1.0 |
| Owner | Information Security Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Review frequency | Annual and after material change to the risk process |

> **Simulation notice:** This procedure and all monitoring targets are fictional planning artifacts, not evidence of performed reviews.

## Purpose

This procedure maintains a current, decision-useful risk register and ensures that owners, treatment actions, residual exposure, acceptances, and escalations are reviewed on a measurable schedule.

## Periodic Reviews

- Risk owners and the Information Security Manager review all open High and Critical risks monthly.
- Executive management receives a consolidated quarterly review of High and Critical risks, trends, treatment progress, acceptances, and resource decisions.
- Medium risks are reviewed quarterly for status and at least annually for full reassessment.
- Low risks are reviewed annually unless an event trigger occurs.
- Accepted risks are reviewed according to the Risk Acceptance Policy.

## Quarterly Reassessment

Each quarter, the Information Security Manager requests owner confirmation of asset scope, threat and vulnerability assumptions, existing control effectiveness, treatment status, likelihood, impact, target date, and residual level. The assessment uses current evidence and does not lower risk merely because a planned control is overdue or configured but untested.

## Incident-Triggered Reassessment

A material or recurring incident triggers prompt reassessment of related risks, assets, controls, treatment priorities, and acceptance. The Information Security Manager also considers aggregated or emerging scenarios not represented in the incident record. If a Critical consequence is plausible, the CEO is notified immediately.

## Vulnerability-Triggered Reassessment

A critical vulnerability, active exploitation, unsupported product, or exposed management interface affecting an in-scope asset triggers technical validation and risk reassessment. The IT Manager records exposure, compensating controls, patch status, and target action. Exploitability and uncertainty may increase likelihood even when no incident is observed.

## Third-Party Reassessment

Supplier breach, assurance deterioration, service dependency change, control exception, contract change, or ownership gap triggers review by the Vendor Manager and affected business owner. Supplier transfer does not reduce residual risk unless coverage, scope, and enforceability are understood.

## Status Tracking

Permitted statuses are:

- `Open - Untreated`
- `Treatment Planned`
- `Treatment In Progress`
- `Mitigation Implemented - Pending Verification`
- `Accepted Pending Approval`
- `Accepted`
- `Closed`
- `Closed - Superseded`

Status changes require a date and responsible role. A risk is not closed by reaching a target date or updating the action status; it requires verification and documented residual-risk review.

## Treatment Progress Monitoring

Owners provide the Information Security Manager with status, completed milestones, blockers, changed assumptions, resource needs, evidence references, and next milestone. High and Critical treatment is reviewed at least monthly. Missed milestones and ineffective compensating controls trigger rescoring.

## Overdue Escalation

- At due date: owner and Information Security Manager review blockers and reassess.
- 10 days overdue: escalate to the affected Department Head.
- High or Critical risk overdue: immediate CEO escalation without waiting 10 days.
- Acceptance expiry: immediately invalidate the acceptance and escalate for treatment or new explicit approval.

## Residual Risk Validation

Residual risk validation considers scope, operation, coverage, evidence, exceptions, recency, and tested outcome of existing controls. The reviewer records why each likelihood or impact score changed. If evidence is missing, uncertainty remains visible and prior control assumptions may be reduced.

## Management Reporting

The quarterly report includes:

- Risk profile by level, category, owner, and asset criticality.
- New, closed, escalating, de-escalating, and overdue risks.
- High and Critical residual risks, treatment milestones, and executive decisions.
- Accepted risks, approval status, review and expiry dates.
- Aggregated concentration in suppliers, cloud identities, endpoints, and critical services.
- Control failures, incidents, vulnerabilities, and material changes affecting risk.

Only role-based simulated reporting is stored in this portfolio.

## Risk Register Maintenance

The Information Security Manager maintains headers, IDs, calculations, controlled values, review dates, links to evidence, and change history. CSV edits must pass automated score and reference validation before management use. Existing risk IDs are never reused. Superseded risk records retain their history and receive `Closed - Superseded`.

## KPIs

| KPI | Measure | Target |
| --- | --- | --- |
| Scheduled reviews completed | Reviewed risks / risks due for review × 100 | At least 95% |
| High and Critical treatment-plan coverage | Open High/Critical risks with complete treatment plans / total open High/Critical risks × 100 | 100% |
| Overdue treatments | Count of open treatment actions past target date | 0 High/Critical; downward trend overall |
| Accepted risks with valid approval | Accepted risks with current authority and unexpired approval / accepted risks × 100 | 100% |
| Critical residual risks | Count of open risks with residual score 17-25 | 0 except active CEO-escalated emergencies |
| Treatment verification timeliness | Completed mitigations independently reviewed within 10 business days / completed mitigations × 100 | At least 90% |
| Asset-linked risks | Risks with valid asset ID / total risks × 100 | 100% |
| Owner confirmation coverage | Risks with owner confirmation in the quarter / risks due × 100 | At least 95% |

Targets are management goals for the simulated framework and do not represent measured performance.
