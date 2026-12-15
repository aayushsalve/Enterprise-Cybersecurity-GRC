"""Calculate project statistics without hardcoded totals."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {".git", ".venv", "__pycache__", ".pytest_cache", ".ruff_cache", "htmlcov", "generated"}


def files() -> list[Path]:
    return [
        path
        for path in ROOT.rglob("*")
        if path.is_file()
        and not any(part in EXCLUDED for part in path.parts)
        and not path.name.endswith(".pyc")
    ]


def csv_count(path: Path) -> int:
    if not path.is_file():
        return 0
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return max(0, sum(1 for _ in csv.DictReader(stream)))


def collect() -> dict:
    project_files = files()
    csvs = [path for path in project_files if path.suffix.lower() == ".csv"]
    python = [path for path in project_files if path.suffix.lower() == ".py"]
    markdown = [path for path in project_files if path.suffix.lower() == ".md"]
    tests = [
        path for path in python if path.parent.name == "tests" and path.name.startswith("test_")
    ]
    return {
        "project_files": len(project_files),
        "markdown_documents": len(markdown),
        "python_modules": len(python),
        "csv_datasets": len(csvs),
        "yaml_configuration_files": len(
            [p for p in project_files if p.suffix in {".yaml", ".yml"}]
        ),
        "dashboard_modules": len(
            [
                p
                for p in (ROOT / "dashboard" / "views").glob("*.py")
                if p.name not in {"__init__.py", "_common.py"}
            ]
        ),
        "automated_test_files": len(tests),
        "assets": csv_count(ROOT / "asset_management/asset_inventory.csv"),
        "enterprise_risks": csv_count(ROOT / "risk_management/risk_register.csv"),
        "iso_annex_a_controls": csv_count(
            ROOT / "compliance/iso27001/annex_a_control_register.csv"
        ),
        "nist_csf_current_records": csv_count(
            ROOT / "compliance/nist_csf/nist_current_profile.csv"
        ),
        "regulatory_obligations": csv_count(
            ROOT / "compliance/india_regulatory/regulatory_obligation_register.csv"
        ),
        "security_policies": csv_count(ROOT / "policies/policy_register.csv"),
        "audit_questions": csv_count(ROOT / "audit/audit_checklist.csv"),
        "audit_findings": csv_count(ROOT / "audit/audit_findings_register.csv"),
        "vendors": csv_count(ROOT / "vendor_management/vendor_inventory.csv"),
        "vendor_risks": csv_count(ROOT / "vendor_management/vendor_risk_register.csv"),
        "vendor_questions": csv_count(ROOT / "vendor_management/vendor_security_questionnaire.csv"),
        "incidents": csv_count(ROOT / "incident_response/incident_register.csv"),
        "incident_playbooks": len(list((ROOT / "incident_response/playbooks").glob("*.md"))),
        "evidence_requirements": csv_count(ROOT / "incident_response/digital_evidence_register.csv")
        + csv_count(ROOT / "audit/audit_evidence_register.csv")
        + csv_count(ROOT / "vendor_management/vendor_evidence_register.csv"),
        "corrective_actions": csv_count(ROOT / "audit/corrective_action_plan.csv")
        + csv_count(ROOT / "vendor_management/vendor_corrective_action_plan.csv")
        + csv_count(ROOT / "incident_response/incident_corrective_action_register.csv"),
        "business_processes": csv_count(ROOT / "business_continuity/business_impact_register.csv"),
        "recovery_objectives": csv_count(
            ROOT / "disaster_recovery/recovery_objectives_register.csv"
        ),
        "dr_test_scenarios": csv_count(
            ROOT / "disaster_recovery/disaster_recovery_test_register.csv"
        ),
        "tabletop_exercises": len(list((ROOT / "exercises").glob("*tabletop_exercise.md")))
        + len(list((ROOT / "exercises").glob("*investigation_exercise.md"))),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path)
    parser.add_argument("--markdown", type=Path)
    args = parser.parse_args(argv)
    stats = collect()
    text = json.dumps(stats, indent=2)
    print(text)
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(text + "\n", encoding="utf-8")
    if args.markdown:
        args.markdown.parent.mkdir(parents=True, exist_ok=True)
        args.markdown.write_text(
            "# Project Statistics\n\n"
            + "\n".join(
                f"- **{key.replace('_', ' ').title()}**: {value}" for key, value in stats.items()
            )
            + "\n",
            encoding="utf-8",
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
