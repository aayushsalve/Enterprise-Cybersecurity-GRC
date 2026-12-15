"""Run selected end-to-end Phase 1-11 integration tests and report actual status."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

WORKFLOWS = {
    "enterprise_risk": "tests/test_risk_calculator.py tests/test_dashboard_risk_engine.py",
    "compliance": "tests/test_iso27001_validation.py tests/test_compliance_mapping.py tests/test_dashboard_compliance.py",
    "internal_audit": "tests/test_audit_validation.py tests/test_dashboard_app.py",
    "vendor_risk": "tests/test_vendor_risk_calculator.py tests/test_vendor_management.py",
    "incident_response": "tests/test_incident_metrics.py tests/test_incident_response.py",
    "business_continuity": "tests/test_business_continuity.py",
    "disaster_recovery": "tests/test_disaster_recovery.py",
    "executive_reporting": "tests/test_dashboard_reporting.py tests/test_dashboard_metrics.py",
}


def main() -> int:
    output = ROOT / "reports/generated/integration_test_results.json"
    results = []
    for name, test_paths in WORKFLOWS.items():
        command = [sys.executable, "-m", "pytest", "-q", *test_paths.split()]
        result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=False)
        results.append(
            {
                "workflow": name,
                "command": " ".join(command),
                "return_code": result.returncode,
                "status": "Passed" if result.returncode == 0 else "Failed",
                "output_tail": (result.stdout + result.stderr)[-3000:],
            }
        )
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(json.dumps(results, indent=2))
    return 1 if any(item["return_code"] for item in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())
