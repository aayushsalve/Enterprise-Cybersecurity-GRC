# Vendor Risk Assessment Methodology

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-TPRM-005 |
| Version | 0.1 |
| Owner | Information Security Manager |
| Approval authority | CEO |
| Status | Draft |
| Classification | Internal - Simulated |
| Review frequency | Annual and after method or risk change |

> **Simulation notice:** This methodology extends Phase 4 for third parties and contains no actual control testing.

## Risk Model

Use the Phase 4 5x5 scale:

| Likelihood | Rating |
| --- | --- |
| 1 | Rare |
| 2 | Unlikely |
| 3 | Possible |
| 4 | Likely |
| 5 | Almost Certain |

| Impact | Rating |
| --- | --- |
| 1 | Insignificant |
| 2 | Minor |
| 3 | Moderate |
| 4 | Major |
| 5 | Severe |

Risk score is Likelihood × Impact:

| Score | Level |
| --- | --- |
| 1-4 | Low |
| 5-9 | Medium |
| 10-16 | High |
| 17-25 | Critical |

## Categories

Cybersecurity, operational, data privacy, regulatory, financial, reputational, supply chain, business continuity, concentration, and geographic risk.

## Separate Assessments

- **Inherent risk:** before existing third-party controls.
- **Control design effectiveness:** whether the described control could reasonably address the scenario.
- **Control operating effectiveness:** whether current, credible evidence shows the control operated across the relevant scope and period.
- **Residual risk:** after independently justified existing control operation.
- **Target risk:** expected state after approved future treatment; not current residual risk.

## Questionnaire

Scores support triage but do not determine risk:

```text
Score = Sum(Weight × Response Score) /
        Maximum Weighted Score of assessed applicable questions × 100
```

Yes=2, Partially=1, No=0, Not Applicable is excluded, and Not Assessed is unscored and reported separately as assessment coverage.

## Residual Rationale

Any likelihood or impact reduction states:

- Control and evidence.
- Source, date, period, and scope.
- What changed and why.
- Remaining uncertainty, exception, concentration, and supplier dependency.
- Owner and review date.

Planned controls, unverified evidence, vendor self-attestation, and a questionnaire score alone do not reduce residual risk.

## Treatment and Acceptance

Avoid, mitigate, transfer, or accept. Transfer through contract or insurance does not eliminate service, reputation, customer, privacy, or continuity exposure. High/Critical residual risk requires CEO approval if temporarily accepted; Critical is outside normal appetite.

## Reporting

Report inherent and residual risk separately, target only as a future goal, evidence status, questionnaire coverage, tier, owner, treatment, due date, SLA, incidents, fourth parties, and uncertainty.
