# NIST Cybersecurity Framework 2.0 Overview

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-NIST-001 |
| Version | 1.0 |
| Owner | Information Security Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Review frequency | Annual and after material framework, risk, scope, or service change |

> **Simulation notice:** XYZ Technologies Pvt. Ltd. and all Current Profile findings are fictional. This document is an educational mapping, not an audit, attestation, certification, or legal opinion.

## Introduction and Purpose

The NIST Cybersecurity Framework (CSF) 2.0 provides a voluntary taxonomy of desired cybersecurity risk-management outcomes for organizations of any size or sector. It helps an organization discuss, govern, measure, prioritize, and communicate risk without prescribing a single control set or implementation technology.

This profile package applies the CSF to XYZ Technologies' existing governance, asset, risk, treatment, ISO/IEC 27001, and regulatory records. It does not replace the ISMS risk method, a legal analysis, or control-operation testing.

## Applicability to XYZ Technologies

The framework is relevant to XYZ Technologies' simulated Mumbai-based IT services and cloud-solutions scope because the company depends on:

- Managed cloud and identity services.
- Customer, employee, commercial, and security information.
- Endpoints, network services, SaaS platforms, backup, and security monitoring.
- Suppliers and shared-responsibility arrangements.
- Timely detection, response, and recovery for service customers.

## Core Structure

The CSF Core contains six Functions, Categories, and Subcategories. Phase 6 assesses 66 relevant outcomes across all 22 categories; it is a prioritized Profile rather than a declaration that every CSF 2.0 outcome has been exhaustively assessed.

### Govern

Establishes cybersecurity strategy, expectations, policy, leadership, resources, oversight, and supply-chain risk management. Govern is the connection between enterprise objectives and the other five Functions.

### Identify

Improves understanding of assets, vulnerabilities, threats, impacts, likelihood, dependencies, and improvement opportunities.

### Protect

Organizes safeguards for identity, access, awareness, data, software and platform security, network protection, and resilience.

### Detect

Supports monitoring and analysis of networks, systems, people, suppliers, adverse events, context, and declared incidents.

### Respond

Addresses incident management, analysis, communication, evidence, containment, and eradication.

### Recover

Restores affected capabilities, validates backups and restored assets, communicates progress, and closes incident recovery.

## Organizational Profiles

A Profile is the CSF outcome set and status used to describe a particular organization's cybersecurity posture. This phase contains:

- **Current Profile:** a documentation-based view of present intent and evidence limitations.
- **Target Profile:** desired, measurable outcomes prioritized around Phase 4 risks.

The difference between the two is used for the gap assessment and roadmap. The current assessment marks a practice `Partially Implemented` only where Phase 1-5 documents establish intent. It does not treat a document as operating evidence.

## Current and Target Status

Current statuses are:

- `Not Assessed`: insufficient or no operational evidence is available.
- `Partially Implemented`: relevant governance, asset, risk, or procedure documents exist, but operation, coverage, or effectiveness is not verified.
- `Implemented`: reserved for future use after suitable evidence is reviewed. No Current Profile row is marked Implemented.
- `Not Implemented`: reserved for a verified absence of required practice; no automatic inference is made from missing portfolio evidence.

The Target Profile uses `Implemented` as a desired future status with measurable completion criteria. It is not a maturity claim.

## Implementation Tiers

Implementation Tiers characterize how an organization's cybersecurity risk management is approached. They are not a score, certification level, or substitute for a Profile. XYZ Technologies should initially target a repeatable, risk-informed approach:

- Risk decisions use approved criteria.
- Responsibilities, suppliers, and assets are known.
- External requirements inform decisions.
- Lessons and metrics drive adjustment.
- Priorities are proportionate to the 250-employee service model.

A formal Tier selection requires management review and evidence; this phase therefore does not assign a numeric or named Tier as if it had been validated.

## Cybersecurity Risk Integration

The CSF profile is linked to:

- The Phase 2 scope and risk appetite.
- The Phase 3 asset inventory and classification.
- The Phase 4 5 by 5 risk register and treatment plan.
- The Phase 5 Annex A register, SoA, gap assessment, and evidence register.
- Phase 6 regulatory obligations and commencement status.

Risk treatment actions influence desired outcomes, while a target outcome does not reduce residual risk until implementation and evidence review are complete.

## Relationship with ISO/IEC 27001:2022

The CSF describes outcomes; ISO/IEC 27001:2022 defines ISMS requirements and Annex A reference controls. They can support each other, but a mapping is not evidence of equivalence or conformity. `nist_iso27001_mapping.csv` provides traceability from 66 CSF outcomes to relevant ISO clauses and controls.

## Benefits

- Creates a common governance and operational language.
- Connects technical gaps to enterprise and supplier risk.
- Supports prioritization across all six Functions.
- Reuses ISO, risk, asset, and evidence traceability.
- Provides a dashboard-ready, structured current-versus-target data model.

## Limitations

- The framework is not a legal compliance checklist.
- Profiles depend on scope, assumptions, and evidence quality.
- A Profile row is not a control test.
- Mappings do not make NIST and ISO requirements interchangeable.
- Implementation Tiers are contextual and are not a maturity ladder.
- This assessment contains no live evidence or real operational results.

## Official NIST Sources

- [NIST Cybersecurity Framework 2.0, CSWP 29](https://doi.org/10.6028/NIST.CSWP.29)
- [NIST CSF 2.0 Core with Withdrawn CSF 1.1 Elements](https://www.nist.gov/system/files/documents/2024/03/25/The_NIST_CSF_2-0_Core_With_Withdrawn_CSF_1-1_Elements.pdf)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)
