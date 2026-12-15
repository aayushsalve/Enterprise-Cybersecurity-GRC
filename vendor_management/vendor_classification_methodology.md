# Vendor Classification Methodology

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-TPRM-002 |
| Version | 0.1 |
| Owner | Vendor Manager |
| Approval authority | CEO |
| Status | Draft |
| Classification | Internal - Simulated |

> **Simulation notice:** This is an unapproved fictional methodology. It does not classify real suppliers or assert actual service dependency.

## Classification Tiers

| Tier | Classification | Description |
| --- | --- | --- |
| Tier 1 | Critical | Essential business service, significant privileged/network access, Restricted data, regulated dependency, or major continuity/customer impact. |
| Tier 2 | High | Important service or substantial security/privacy exposure requiring strong due diligence and frequent review. |
| Tier 3 | Medium | Limited operational or information exposure with manageable substitution and controlled access/data. |
| Tier 4 | Low | Minimal information-security exposure and low business dependency, with no substantial access or personal data. |

## Assessment Factors

Score each factor 1-5:

- Business criticality and customer impact.
- Data sensitivity and personal-data processing.
- Privileged and administrative access.
- Network, identity, API, endpoint, or remote connectivity.
- Regulatory, contractual, and notification exposure.
- Availability and recovery expectations.
- Substitutability and lock-in.
- Subcontractor, geographic, and supply-chain dependencies.
- Concentration in a single provider or shared platform.
- Service-owner visibility and control.

Use the highest credible exposure and documented uncertainty rather than averaging critical factors away. A Tier 1 trigger, such as privileged access to Restricted critical services or essential cloud dependency, can override a numerical average.

## Proposed Reassessment Frequency

| Tier | Internal frequency |
| --- | --- |
| Tier 1 | Every 6 months |
| Tier 2 | Every 12 months |
| Tier 3 | Every 18 months |
| Tier 4 | Every 24 months |

These are internal organizational requirements, not legal deadlines. Reassess immediately after:

- Security or privacy incident.
- Material outage or failed recovery.
- Ownership, management, subcontractor, region, processing, access, or service change.
- Critical vulnerability, assurance expiry, regulatory change, or adverse threat intelligence.
- Contract renewal, extension, material SLA failure, or concentration change.

## Decision

The Vendor Manager proposes tier; the business owner and Information Security Manager review. The CEO approves Tier 1 onboarding and High/Critical residual risk. A tier can increase at any point; downgrading requires evidence and approved rationale.
