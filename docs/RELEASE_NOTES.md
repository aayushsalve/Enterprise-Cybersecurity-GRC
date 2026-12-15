# Release Notes â€” 1.0.0-rc.1

## Overview

Release candidate for the complete twelve-phase educational GRC framework and local Streamlit dashboard.

## Major Features

- Governance, assets, risk, ISO, NIST, India regulatory, policy, audit, TPRM, incident, continuity and DR datasets.
- 17-module local GRC dashboard.
- Dynamic metrics, risk heatmaps, incident timelines, evidence/CAPA views and multi-format reports.
- Consolidated validation, security checks, statistics, release manifest and CI definitions.
- Portfolio, installation, architecture, maintenance and handover documentation.

## Validation

- 57 core GRC datasets; 0 missing; 0 blocking centralized validation errors.
- 184 tests passed in the Phase 12 full run.
- Ruff passed.
- All 17 pages rendered by AppTest; local endpoint returned HTTP 200.
- PDF/XLSX/CSV/JSON/Markdown generated.
- pip-audit: 0 known vulnerabilities after pytest update.

## Security

Bandit identified low fixed-command subprocess patterns, manually reviewed. No confirmed High/Medium issue, real secret, or injected command path was identified.

## Known Issues

See `quality_assurance/known_issues_register.csv` and `docs/PROJECT_LIMITATIONS.md`. In particular, Git/remote state and GitHub Actions were unavailable locally, and production auth/RBAC is out of scope.

## Recommendation

**Release Candidate â€” Non-Blocking Limitations**.

