# Audit Sampling Methodology

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-AUD-005 |
| Version | 0.1 |
| Owner | Lead Auditor Role |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Status | Draft |

> **Simulation notice:** Sampling plans are proposed examples. No population was obtained, no sample was selected, and no result is represented as real.

## Principles

Sampling is designed to reduce audit effort while remaining reasonable for risk and population characteristics. It must never be used to hide exceptions, substitute for required full-population review, or create unsupported statistical confidence.

## Population Identification

The owner and auditor agree the population boundaries: time period, source system, inclusion/exclusion, completeness, owner, and reconciliation to authoritative totals. Examples include all active user accounts, all privileged changes, Critical assets, backup jobs, vulnerability items, or supplier reviews.

## Sampling Methods

### Risk-Based Sampling

Select items with highest criticality, privilege, exposure, change, prior exception, incident, or missing evidence. This method supports focused assurance but is intentionally biased.

### Random Sampling

Use an approved reproducible random method across a complete population. Record seed or selection method where practicable.

### Judgmental Sampling

Select based on professional knowledge where population or risk makes random selection insufficient. Document the reason and do not generalize beyond the basis.

## Sample Size

Proposed minimums:

| Population | Planning sample |
| --- | --- |
| Up to 10 | All items |
| 11-50 | At least 5, plus all Critical or exceptions |
| 51-250 | 10-25 based on risk and process maturity |
| More than 250 | At least 25, plus stratified high-risk items |

Increase the sample when expected control reliance is high, errors are detected, the population is heterogeneous, key systems are unrepresented, or automation is absent. Decrease only with documented justification.

## Simulated Sampling Plans

### User Accounts

Population: all active employee, supplier, privileged, emergency, and service identities for the review period.

Plan:

- All privileged, emergency, and supplier accounts for selected systems.
- Random 20 active workforce accounts from the remaining population.
- Judgmental samples of recent leavers, movers, dormant accounts, and prior exceptions.
- Verify approval, role, MFA, last use, owner, removal, and segregation.

### Security Logs

Population: required log sources and events across the relevant period.

Plan:

- All Critical identity, cloud, firewall, SIEM, backup, and administrative log sources.
- Random dates and events across at least three periods, including one high-risk period.
- Trace alert, chronology, time source, retention, access, export, and integrity.

### Asset Records

Population: Phase 3 inventory and discovered hardware/software/cloud/service population.

Plan:

- All Critical and internet-facing assets.
- Random 10% or 20 assets, whichever is lower but not less than 10, from the remainder.
- Judgmental inclusion of recent acquisitions, transfers, unsupported products, and supplier-managed assets.

### Backup Records

Population: scheduled jobs and restoration records for Critical and High services.

Plan:

- All Critical service failures and selected last completed jobs.
- At least one end-to-end restore per Critical service class in the period.
- Random 10 otherwise successful jobs and judgmental inclusion of policy/deletion alerts.

### Access Review Records

Population: all completed or due reviews for identity, privileged, supplier, emergency, and business roles.

Plan:

- All Critical and Restricted service reviews.
- At least five workforce/system reviews across different owners.
- All overdue, rejected, or exception-linked reviews.

## Selection Documentation

Record population source, population count, period, reconciliation, method, stratification, randomization, selected identifiers, exclusions, replacement, exceptions, and rationale. Do not include unnecessary personal data.

## Evidence Reliability

Source-system records and independently generated timestamps are generally stronger than owner-prepared summaries, but no source is automatically reliable. Verify authorization, completeness, time, access, transformation, and correlation. An interview alone is insufficient for material operating conclusions.

## Limitations

Sampling cannot guarantee that every exception is found. Limitations include incomplete population, data extraction errors, rare conditions, selective evidence, short operating history, technical restrictions, and inaccessible supplier data. The report states these limitations and avoids unsupported generalization.
