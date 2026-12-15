# Project Case Study â€” Enterprise Cybersecurity GRC Assessment & Management Framework

## Background

This independent project models a complete, connected cybersecurity GRC program for XYZ Technologies Pvt. Ltd., a fictional 250-employee IT services and cloud solutions company in Mumbai. It is an educational simulation, not an engagement or real organizational implementation.

## Business Problem

Early-stage GRC work often becomes a collection of disconnected policies and registers. The project objective was to show how governance, assets, risk, compliance, evidence, audit, suppliers, incidents and resilience can remain traceable from source record to executive view.

## Scope and Method

The 12 phases cover organization, assets, risk, ISO 27001, NIST CSF and Indian regulatory mapping, policies, audit, TPRM, incident/continuity/DR, dashboard automation, and final validation.

The method used:

- Risk-based, documentation-first GRC design.
- 5Ã—5 enterprise and vendor risk scoring.
- 93-control ISO Annex A applicability and SoA.
- Evidence-aware control, audit, vendor and incident status.
- Draft and simulated states instead of fabricated assurance.
- Python/Pandas for calculation and validation.
- Streamlit/Plotly for local executive interaction.
- ReportLab/OpenPyXL for actual report exports.

## Key Deliverables

- 40 assets, 32 risks, 12 Draft policies.
- 93 ISO controls, 66 NIST Current Profile records, 31 regulatory obligations.
- 211 audit checks, 18 simulated findings, 14 audit CAPA.
- 24 vendors, 100 questionnaire questions, 48 vendor risks, 19 fourth parties.
- 25 incidents, 10 playbooks, 18 BIA processes, 20 recovery objectives.
- 57 validated datasets and 17 dashboard modules.

## Architecture

The local application has a registry-driven loader, normalization/validation, domain engines, reusable UI components and reporting. It reads original files, rejects path escape, protects spreadsheet formulas and generates controlled reports.

## Technical Validation

- 57 core GRC datasets, zero blocking centralized validation errors.
- Ruff passed.
- 184 pytest tests passed in the Phase 12 run.
- All 17 pages rendered in AppTest and the local endpoint returned HTTP 200.
- PDF/XLSX/CSV/JSON/Markdown reporting generated.
- pip-audit reported zero known vulnerabilities after pytest remediation.
- Bandit reported low fixed-command subprocess patterns, manually reviewed and recorded.
- Measured coverage: 57% across dashboard/scripts; the proposed 80% is a future target.

## Limitations and Lessons

The strongest lesson was that a written policy or control is not operating evidence. Status distinctionsâ€”Draft, Not Assessed, Not Collected, Not Conducted, self-reported and simulatedâ€”had to remain explicit in the dashboard and tests.

The project does not include live controls, production identities, external evidence, real audit, legal decisions or certifications. The local dashboard also lacks production auth/RBAC, encrypted persistence and secure hosting.

## Future

Potential v2-v5 improvements include PostgreSQL, authentication/RBAC, workflow approvals, automated monitoring/evidence, and authorized integrations. These are proposals, not implemented Phase 12 features.

