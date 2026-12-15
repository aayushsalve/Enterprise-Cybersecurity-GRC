"""Central release-readiness validation for Phases 1-12."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from generate_project_statistics import collect

from dashboard.core.configuration import load_config
from dashboard.core.data_loader import load_all

REQUIRED_PATHS = [
    "README.md",
    "PROJECT_ROADMAP.md",
    "LICENSE",
    "VERSION",
    "pyproject.toml",
    "dashboard/app.py",
    "config/dashboard_config.yaml",
    ".github/workflows/ci.yml",
    ".github/workflows/security.yml",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "docs/FINAL_PROJECT_REPORT.md",
    "quality_assurance/final_acceptance_report.md",
    "portfolio/PROJECT_CASE_STUDY.md",
]


def command(name: str, args: list[str]) -> dict:
    result = subprocess.run(args, cwd=ROOT, capture_output=True, text=True, check=False)
    return {
        "name": name,
        "command": " ".join(args),
        "return_code": result.returncode,
        "status": "Passed" if result.returncode == 0 else "Failed",
        "stdout_tail": result.stdout[-4000:],
        "stderr_tail": result.stderr[-4000:],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path, default=ROOT / "reports/generated/final_validation.json"
    )
    args = parser.parse_args(argv)
    missing = [path for path in REQUIRED_PATHS if not (ROOT / path).is_file()]
    records, missing_datasets = load_all()
    checks = [
        command("consolidated_datasets", [sys.executable, "scripts/validate_all_datasets.py"]),
        command("ruff", [sys.executable, "-m", "ruff", "check", "dashboard", "scripts", "tests"]),
        command("pytest", [sys.executable, "-m", "pytest", "-q"]),
        command("integration", [sys.executable, "scripts/run_integration_tests.py"]),
        command("security_checks", [sys.executable, "scripts/run_security_checks.py"]),
    ]
    blocking = list(missing) + list(missing_datasets)
    for check in checks:
        if check["return_code"]:
            blocking.append(check["name"])
    warnings = []
    security = ROOT / "reports/generated/security_assessment.json"
    if not security.exists():
        warnings.append("Security assessment report was not generated.")
    if not (ROOT / ".git").exists():
        warnings.append(
            "Git repository metadata is unavailable; remote publishing was not executed."
        )
    report = {
        "configuration_loaded": bool(load_config()),
        "datasets_loaded": len(records),
        "missing_required_paths": missing,
        "missing_datasets": missing_datasets,
        "checks": checks,
        "project_statistics": collect(),
        "blocking_errors": blocking,
        "warnings": warnings,
        "release_recommendation": "Release Candidate - Non-Blocking Limitations"
        if not blocking
        else "Release Candidate - Blocking Issues",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 1 if blocking else 0


if __name__ == "__main__":
    raise SystemExit(main())
