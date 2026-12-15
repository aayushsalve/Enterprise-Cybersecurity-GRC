# Contributing

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Development Rules

- Preserve the simulated nature of all XYZ Technologies data.
- Use Python 3.12+ and Ruff formatting/lint rules.
- Do not modify source CSV/YAML records to hide validation failures.
- Add focused tests for behavior changed or introduced.
- Keep new data identifiers unique and cross-references valid.
- Never commit credentials, secrets, confidential evidence, or personal information.

## Validation

```powershell
python scripts/validate_all_datasets.py
python -m ruff check dashboard scripts tests
python -m pytest -v
python scripts/run_security_checks.py
```

## Branch and Pull Request Guidance

Use a focused branch, keep changes scoped, update directly related documentation, and include validation/test results in the pull request. Do not force-push shared branches or rewrite history without explicit authorization.
