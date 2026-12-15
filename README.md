# Enterprise Cybersecurity GRC Assessment & Management Framework

Independent educational simulation for **XYZ Technologies Pvt. Ltd.**, a fictional 250-employee IT services and cloud solutions company in Mumbai, India.

This repository connects governance, assets, risk, compliance, policy, assurance, third parties, incidents, continuity and recovery into a traceable Python-based GRC framework and local Streamlit dashboard.

> **Simulation disclaimer:** All organizations, assessments, incidents, evidence, vendor records and results are fictional. The project is not a certification, legal opinion, real audit, evidence of control operation or production platform.

## Why This Project

GRC programs commonly lose context when governance documents, control assessments, risk registers, evidence, audit findings and management reports are maintained separately. This project demonstrates how those artifacts can remain connected, validated and reportable without treating missing evidence as a positive result.

## Highlights

- Governance, RACI, stakeholder, scope and risk appetite records.
- 40 assets and 32 enterprise risks.
- 93 ISO/IEC 27001:2022 Annex A controls and a complete SoA structure.
- 66 NIST CSF 2.0 profile records and 31 Indian regulatory obligations.
- 12 Draft policies and 56 control mappings.
- 211 audit checks, 18 simulated findings and CAPA tracking.
- 24 vendors, 100-question questionnaire, 48 vendor risks and fourth-party mapping.
- 25 incidents, 10 playbooks, 45 evidence requirements and 75 timeline events.
- 18 BIA processes, 20 recovery objectives and 14 planned DR tests.
- 17-module Streamlit dashboard with 57 core GRC datasets (64 datasets when final QA/release registers are included).
- PDF, Excel, CSV, JSON and Markdown reporting.

Actual dashboard screenshots are available in [portfolio/screenshots/](portfolio/screenshots/).
- Centralized validation, security checks, tests, CI definitions and release tooling.

## Technology

Python 3.12 · Streamlit · Pandas · NumPy · Plotly · PyYAML · OpenPyXL · ReportLab · Pytest · Ruff · Bandit · pip-audit · detect-secrets · GitHub Actions

## Architecture

```mermaid
flowchart LR
    A[Phase 1-10 GRC Data] --> B[Dataset Registry]
    B --> C[Safe Cached Loader]
    C --> D[Normalization and Validation]
    D --> E[Risk Compliance Audit Vendor Incident Continuity Engines]
    E --> F[17 Streamlit Modules]
    E --> G[Reporting Engine]
    F --> H[Local Executive Dashboard]
    G --> I[PDF XLSX CSV JSON Markdown]
```

## Repository Structure

```text
.
├── dashboard/                 # Streamlit application and shared engines
├── asset_management/          # Asset inventory and lifecycle
├── risk_management/           # Enterprise risk register and method
├── compliance/                # ISO, NIST and Indian regulatory work
├── policies/                  # Draft enterprise policy hierarchy
├── audit/                     # Internal audit and CAPA framework
├── vendor_management/         # TPRM framework and vendor records
├── incident_response/         # Incident, forensics and playbook work
├── business_continuity/       # BIA and continuity planning
├── disaster_recovery/         # DR objectives, backup and test planning
├── exercises/                 # Tabletop exercise plans
├── quality_assurance/         # Final QA, integration and release evidence
├── portfolio/                 # Case study, resume, interview and demo material
├── scripts/                   # Validators, metrics, reports and release tools
├── tests/                     # Automated tests
├── docs/                      # Architecture, operations and final reports
├── reports/                   # Controlled generated report locations
└── .github/                   # CI, security and repository templates
```

## Project Phases

| Phase | Status |
| --- | --- |
| 1. Project Initialization | Completed |
| 2. Organization and Governance | Completed |
| 3. Asset Management | Completed |
| 4. Enterprise Risk Management | Completed |
| 5. ISO 27001 Assessment | Completed |
| 6. NIST CSF and Indian Regulatory Mapping | Completed |
| 7. Security Policies and Procedures | Completed |
| 8. Internal Security Audit | Completed |
| 9. Third-Party Risk Management | Completed |
| 10. Incident Response and Business Resilience | Completed |
| 11. GRC Automation and Interactive Dashboard | Completed |
| 12. Final Validation and Portfolio Preparation | Release Candidate |

## Installation

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Validate and Test

```powershell
python scripts/validate_all_datasets.py
python -m ruff check dashboard scripts tests
python -m pytest -v
python scripts/run_security_checks.py
python scripts/final_project_validation.py
```

## Run the Dashboard

```powershell
python -m streamlit run dashboard/app.py --server.address 127.0.0.1
```

Open `http://localhost:8501`.

## Generate Reports

```powershell
python scripts/generate_grc_report.py --type executive --format pdf
python scripts/generate_grc_report.py --type risk --format xlsx
python scripts/generate_grc_report.py --type comprehensive --format pdf
```

## Verified Project Results

The latest local validation evidence records:

- 57 core GRC datasets in the application baseline; 64 total discovered after Phase 12 QA registers, with 0 missing and 0 blocking errors.
- 184 automated tests passed.
- Ruff passed.
- All 17 dashboard modules rendered in Streamlit AppTest.
- Local dashboard returned HTTP 200.
- PDF, XLSX, CSV, JSON and Markdown reports generated.
- pip-audit: 0 known vulnerabilities after pytest remediation.
- Bandit: no High/Medium issues; low fixed-command subprocess patterns documented.
- Test coverage: 57% across dashboard/scripts; the 80% production-oriented target remains outstanding.

GitHub Actions executes on the published repository. The CI and security workflows passed after the initial `main` branch publication.

## Security and Limitations

The local application uses safe path containment, `yaml.safe_load`, read-only source loading, controlled output paths, spreadsheet formula protection, restricted logging and local 127.0.0.1 binding. It does **not** implement production authentication, RBAC, encrypted persistence, TLS, multi-user authorization or secure public hosting.

See:

- [Security architecture](docs/SECURITY_ARCHITECTURE.md)
- [Project limitations](docs/PROJECT_LIMITATIONS.md)
- [Security policy](SECURITY.md)
- [Handover](docs/HANDOVER_DOCUMENT.md)

## GitHub Publishing

The project is published at [aayushsalve/Enterprise-Cybersecurity-GRC](https://github.com/aayushsalve/Enterprise-Cybersecurity-GRC). The local repository tracks `origin/main`, and both CI and security workflows execute remotely.

Inspect synchronization with:

```powershell
git status
git remote -v
git branch
```

For an existing repository, preserve history and configured remotes. Stage only reviewed files, inspect `git diff --cached --stat`, and commit normally.

For a new repository:

```powershell
git init
git add .
git diff --cached --stat
git commit -m "Complete enterprise cybersecurity GRC framework"
git branch -M main
git remote add origin <YOUR_GITHUB_REPOSITORY_URL>
git push -u origin main
```

Published repository name: `Enterprise-Cybersecurity-GRC`

Recommended description:

`Enterprise cybersecurity GRC simulation featuring ISO 27001, NIST CSF 2.0, risk management, internal audit, vendor risk, incident response, business continuity and an interactive Python Streamlit dashboard.`

Suggested topics: `cybersecurity`, `grc`, `risk-management`, `iso27001`, `nist-csf`, `compliance`, `internal-audit`, `vendor-risk-management`, `incident-response`, `digital-forensics`, `business-continuity`, `disaster-recovery`, `python`, `streamlit`, `security-automation`.

Do not force-push, change visibility, create releases or publish additional changes without review and authorization.

## Portfolio and Handover

- [Project case study](portfolio/PROJECT_CASE_STUDY.md)
- [Executive summary](portfolio/EXECUTIVE_SUMMARY.md)
- [Resume description](portfolio/RESUME_PROJECT_DESCRIPTION.md)
- [Interview preparation](portfolio/INTERVIEW_PREPARATION.md)
- [Demonstration script](portfolio/PROJECT_DEMONSTRATION_SCRIPT.md)
- [Final project report](docs/FINAL_PROJECT_REPORT.md)
- [Release notes](docs/RELEASE_NOTES.md)

## License

MIT License. See [LICENSE](LICENSE).
