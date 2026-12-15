"""Local health check for configuration, data, imports, and report generation."""

from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from dashboard.core.configuration import load_config
from dashboard.core.data_loader import load_all
from dashboard.core.data_validator import validate_records
from dashboard.core.reporting_engine import generate_report


def main() -> int:
    checks = {}
    checks["configuration"] = bool(load_config())
    records, missing = load_all()
    checks["datasets"] = len(records)
    checks["missing_datasets"] = missing
    issues = validate_records(records)
    checks["validation_issues"] = len(issues)
    checks["dashboard_import"] = bool(importlib.import_module("dashboard.app"))
    checks["json_report"] = generate_report("executive", "json").is_file()
    print(json.dumps(checks, indent=2))
    return 0 if checks["configuration"] and not missing and checks["dashboard_import"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
