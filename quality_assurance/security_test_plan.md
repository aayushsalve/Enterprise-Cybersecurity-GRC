# Application Security Test Plan

## Scope

Authorized local testing of the Streamlit dashboard, Python source, project datasets, generated reports and dependency set. External systems and production services are excluded.

## Test Areas

- Path traversal and arbitrary file access.
- Unsafe YAML, command injection and dynamic execution.
- Unsafe HTML, report injection and spreadsheet formulas.
- Sensitive output, secret leakage and hardcoded credentials.
- File/record size and exception handling.
- Dependency vulnerabilities and source quality.
- Local binding, output directory containment and logging.

## Tools

- Bandit 1.9.4.
- pip-audit 2.10.1.
- detect-secrets 1.5.0.
- Ruff 0.17.7.
- Pytest security and end-to-end tests.

## Rules

No external scanning, malware, live exploit, destructive test, credential use or third-party submission is performed.
