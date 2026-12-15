# Security Test Results

## Actual Results

- Bandit: tool executed over `dashboard` and `scripts`; no High or Medium findings. 14 Low B404/B603 subprocess-pattern findings were detected in fixed local automation commands.
- pip-audit: after upgrading pytest to 9.2.0, **no known vulnerabilities found** in the installed requirement set.
- detect-secrets: scanned 143 final source files individually because Git is unavailable; 0 findings and 0 scan failures.
- Ruff: all checks passed.
- Security pytest: 12 passed.
- Path traversal, unsafe filename, formula injection, safe YAML and workspace containment tests passed.

## Manual Review

Subprocess calls use fixed internal command lists, `shell=False`, the project root as working directory, and no user-provided command text. The low-severity findings remain in the security register as accepted limitations.

Machine-readable output: `reports/generated/security_assessment.json`.
