# Audit Scope and Methodology

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-AUD-004 |
| Version | 0.1 |
| Owner | Lead Auditor Role |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Status | Draft |
| Review frequency | Annual and before each engagement |

> **Simulation notice:** This methodology is intended for the fictional project. No actual interviews, inspections, configuration tests, or control execution is claimed.

## Scope

The proposed audit universe is the Phase 2 ISMS scope, Phase 3 assets, Phase 4 risks, Phase 5 ISMS controls, Phase 6 NIST/regulatory outcomes, and Phase 7 draft policy set. Scope includes relevant third-party interfaces, but excludes real production data, certification, legal opinions, unsupported customer systems, and offensive testing.

## Audit Lifecycle

### 1. Initiation

Define sponsor, purpose, criteria, scope, exclusions, audit type, team, timing, authority, resources, confidentiality, and independence. Obtain approval before requesting access.

### 2. Preliminary Document Review

Review approved and draft records for contradiction, risk, control, evidence, and ownership. Draft status is a scope condition, not implementation evidence.

### 3. Risk-Based Audit Planning

Prioritize by residual risk, criticality, incident, regulatory timing, change, prior findings, supplier concentration, evidence maturity, and management concern. Record why lower-risk areas are sampled or deferred.

### 4. Opening Meeting

Confirm scope, timing, participants, evidence handling, restrictions, safety, escalations, methods, and fact-validation process.

### 5. Evidence Collection

Collect documentary, testimonial, observational, configuration, system-generated, statistical, and trace records through authorized channels. Record source, date, population, method, limitations, and hash where an actual file is used.

### 6. Control Assessment

Assess:

- **Design effectiveness:** whether the approved or proposed control, if implemented as designed, could reasonably address the stated risk or requirement.
- **Operating effectiveness:** whether the control actually operated, over the relevant period, for the defined population, consistently enough to meet its objective.

A drafted policy may support design evaluation but cannot demonstrate operation.

### 7. Evidence Verification

Check authenticity, source, authorization, completeness, period, scope, consistency, exception handling, and correlation to the relevant control and population. Interviews require corroboration for significant conclusions.

### 8. Findings Identification

Classify evidence-supported conditions as Major or Minor Nonconformity, Observation, or Opportunity for Improvement. Missing evidence may remain `Not Assessed` or an evidence gap unless criteria and significance support a nonconformity.

### 9. Root Cause Analysis

Validate cause hypotheses with owners and evidence. Separate direct cause, contributing factors, and systemic governance/process/technology/people causes. Corrective action addresses root cause; correction only handles the immediate symptom.

### 10. Closing Meeting

Present criteria, facts, samples, limitations, and proposed findings. Resolve factual errors and record unresolved views. Management response is separate from the audit conclusion.

### 11. Audit Report

Provide objectives, criteria, scope, method, limitations, evidence summary, findings, impact, CAPA, response template, follow-up, and conclusion. Statistics are generated from registers.

### 12. Corrective Action Tracking

Owners record root cause, immediate correction, corrective action, preventive action, resources, dates, verification evidence, effectiveness review, and residual risk.

### 13. Follow-Up Verification

An independent auditor or qualified reviewer validates evidence, retests the affected control or sample, and confirms sustained effectiveness. Owner-reported completion is not closure.

### 14. Audit Closure

Close only when criteria, scope, evidence, retesting, effectiveness, residual risk, authority, and records are complete. Reopen when evidence is false, control operation fails, risk worsens, or recurrence occurs.

## Assessment Methods

| Method | Use | Limitation |
| --- | --- | --- |
| Documentation review | Confirm intended design, authority, scope, roles, risk, and traceability | A document may not be approved or operating |
| Interviews | Understand process, decisions, handoffs, exceptions and context | Testimony requires corroboration and is not a technical test |
| Observation | Observe a process or system in operation | A point-in-time observation may not represent the full period |
| Configuration review | Compare system parameters and exports with approved criteria | Access, source authenticity, and hidden settings affect reliability |
| Evidence sampling | Infer process operation over a defined population | Sampling error and selection bias remain |
| Control effectiveness testing | Re-perform or inspect evidence across a relevant period | Test may not cover every transaction or failure mode |
| Compliance mapping | Connect obligations, controls, risks, owners, policies and evidence | Mapping does not establish legal compliance or control equivalence |

## Assessment Ratings

- **Not Assessed:** no test or insufficient authorized evidence.
- **Conforming:** criteria met for the defined scope and sample.
- **Partially Conforming:** material part operates, but one or more criteria elements fail or lack evidence.
- **Nonconforming:** criteria are not met or a requirement is demonstrably absent.
- **Not Applicable:** scope-based rationale and approval exist.

All Phase 8 checklist rows begin Not Assessed.
