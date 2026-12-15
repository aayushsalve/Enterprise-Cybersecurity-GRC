# Maintenance Guide

## Source Updates

- Assets/risks/policies/audit/vendors/incidents/resilience: edit the applicable CSV with stable unique IDs and valid foreign keys.
- Configuration: edit YAML and validate with `scripts/validate_all_datasets.py`.
- Never repair a failed record merely to make a chart or test green; preserve the issue and correct its root cause.

## Workflow

1. Record source identifier and affected relationships.
2. Update the smallest source record.
3. Run the specific phase validator and consolidated validator.
4. Run focused tests, then full pytest.
5. Run Ruff and security checks.
6. Refresh the dashboard and verify the affected module.
7. Regenerate reports and inspect limitations.

## Adding a Dashboard Module

1. Register required datasets.
2. Add/extend an engine.
3. Create `dashboard/views/<module>.py`.
4. Register the page in `dashboard/app.py`.
5. Add AppTest and calculation/security tests.
6. Update user, architecture, data and metric documentation.

## Dependencies

Update one constraint at a time, rerun `pip-audit`, all tests and report generation, and record compatibility decisions.
