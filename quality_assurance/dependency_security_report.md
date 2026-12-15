# Dependency Security Report

## Environment

- Python: 3.12.10.
- Direct dependencies: PyYAML, Streamlit, Pandas, NumPy, Plotly, OpenPyXL, ReportLab, pytest, pytest-cov, Ruff, Bandit, pip-audit and detect-secrets.

## Actual Findings

The initial `pip-audit` result identified `PYSEC-2026-1845` in pytest 8.4.2. The supported version constraint was updated and pytest was upgraded to 9.2.0. The rerun reported **no known vulnerabilities found**.

No other direct dependency vulnerability was reported at assessment time. Dependency scanning is point-in-time and requires rerun against the current database.

## Reproducibility and Licensing

Requirements are version-ranged and `pyproject.toml` requires Python 3.12+. A lock file is not generated because this project uses a local educational environment; CI installs the declared direct requirements. Production use should pin hashes or a reviewed lock artifact.

Evidence: `reports/generated/pip-audit.json`.
