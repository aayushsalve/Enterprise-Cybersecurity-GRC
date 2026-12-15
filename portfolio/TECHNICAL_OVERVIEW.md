# Technical Overview

## Architecture

```mermaid
flowchart LR
    A[CSV YAML Markdown Sources] --> B[Registry and Safe Loader]
    B --> C[Normalization and Validation]
    C --> D[Domain Engines]
    D --> E[17 Streamlit Views]
    D --> F[Report Engine]
    F --> G[PDF XLSX CSV JSON Markdown]
```

## Stack

Python 3.12, Streamlit, Pandas, NumPy, Plotly, PyYAML, OpenPyXL, ReportLab, Pytest, Ruff, Bandit, pip-audit and detect-secrets.

## Data Model

The registry discovers 57 core GRC datasets and records primary IDs and key relationships. The loader caches by file modification/size, normalizes dates/numbers for display, and validates original-source strings before use.

## Engines

- Reuses Phase 4 risk calculation and 5x5 methodology.
- Integrates Phase 5/6 compliance and Phase 8 audit data.
- Reuses Phase 9 vendor scoring/assessment and Phase 10 incident/continuity metrics.
- Produces executive metrics, attention records, heatmaps, incident timing, recovery coverage and exports.

## Security

Workspace path containment, `yaml.safe_load`, filename validation, spreadsheet formula escaping, controlled report directory, no user-controlled shell commands, no `eval`/`exec`, read-only source access and rotating local logs.

## Testing

184 tests cover data loading, risk/compliance/audit/vendor/incident/continuity calculations, reporting, security helpers, release workflow, integration and AppTest startup. All 17 pages were rendered in AppTest and the local app returned HTTP 200.

