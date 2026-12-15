"""Run centralized dashboard and Phase 1-10 validation."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from dashboard.core.data_loader import load_all
from dashboard.core.data_validator import validate_records, validation_summary

VALIDATORS = [
    "validate_assets.py",
    "validate_iso27001.py",
    "validate_compliance_mapping.py",
    "validate_policies.py",
    "validate_audit.py",
    "validate_vendor_management.py",
    "validate_incident_response.py",
    "validate_business_continuity.py",
    "validate_disaster_recovery.py",
]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path, default=ROOT / "reports/generated/dataset_validation.json"
    )
    args = parser.parse_args(argv)
    records, missing = load_all()
    issues = validate_records(records)
    validators = []
    errors = validation_summary(issues)["errors"]
    for script in VALIDATORS:
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / script)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        validators.append(
            {
                "script": script,
                "return_code": result.returncode,
                "stdout": result.stdout[-4000:],
                "stderr": result.stderr[-4000:],
            }
        )
        errors += int(result.returncode != 0)
    report = {
        "datasets_loaded": len(records),
        "missing_datasets": missing,
        "validation_summary": validation_summary(issues),
        "issues": [issue.as_dict() for issue in issues],
        "validators": validators,
        "blocking_errors": errors,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(
        json.dumps(
            {
                "datasets_loaded": len(records),
                "missing_datasets": missing,
                "blocking_errors": errors,
            },
            indent=2,
        )
    )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
