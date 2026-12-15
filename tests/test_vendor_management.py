from __future__ import annotations

import shutil
import sys
from datetime import date
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))
from validate_vendor_management import validate_vendor_project


def copy_vendor_dir(tmp_path: Path) -> Path:
    target = tmp_path / "vendor_management"
    shutil.copytree(PROJECT_ROOT / "vendor_management", target)
    return target


def write_rows(path: Path, rows):
    import csv

    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def read_rows(path: Path):
    import csv

    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def mutate(tmp_path, name, mutator):
    target = copy_vendor_dir(tmp_path)
    path = target / name
    rows = read_rows(path)
    mutator(rows)
    write_rows(path, rows)
    return target


def test_repository_vendor_management_valid():
    errors, metrics = validate_vendor_project(as_of=date(2026, 12, 15))
    assert errors == []
    assert metrics["vendors"] >= 20
    assert metrics["questions"] >= 100


def test_duplicate_vendor_identifier(tmp_path):
    target = mutate(
        tmp_path,
        "vendor_inventory.csv",
        lambda rows: rows[1].update(Vendor_ID=rows[0]["Vendor_ID"]),
    )
    errors, _ = validate_vendor_project(target, date(2026, 12, 15))
    assert any("duplicate Vendor_ID" in e for e in errors)


def test_duplicate_vendor_risk_identifier(tmp_path):
    target = mutate(
        tmp_path,
        "vendor_risk_register.csv",
        lambda rows: rows[1].update(Vendor_Risk_ID=rows[0]["Vendor_Risk_ID"]),
    )
    errors, _ = validate_vendor_project(target, date(2026, 12, 15))
    assert any("duplicate Vendor_Risk_ID" in e for e in errors)


def test_invalid_date_format(tmp_path):
    target = mutate(
        tmp_path,
        "vendor_inventory.csv",
        lambda rows: rows[0].update(Contract_End_Date="31-01-2027"),
    )
    errors, _ = validate_vendor_project(target, date(2026, 12, 15))
    assert any("invalid date" in e for e in errors)


def test_missing_reassessment_date(tmp_path):
    target = mutate(
        tmp_path, "vendor_inventory.csv", lambda rows: rows[0].update(Next_Assessment_Date="")
    )
    errors, _ = validate_vendor_project(target, date(2026, 12, 15))
    assert any("missing reassessment date" in e for e in errors)


def test_invalid_risk_calculation(tmp_path):
    target = mutate(
        tmp_path, "vendor_risk_register.csv", lambda rows: rows[0].update(Inherent_Risk_Score="1")
    )
    errors, _ = validate_vendor_project(target, date(2026, 12, 15))
    assert any("incorrect inherent calculation" in e for e in errors)


def test_invalid_questionnaire_response(tmp_path):
    target = mutate(
        tmp_path,
        "vendor_questionnaire_responses.csv",
        lambda rows: rows[0].update(Vendor_Response="Fully Compliant"),
    )
    errors, _ = validate_vendor_project(target, date(2026, 12, 15))
    assert any("invalid Vendor_Response" in e for e in errors)


def test_unsupported_vendor_approval(tmp_path):
    target = mutate(
        tmp_path,
        "vendor_onboarding_checklist.csv",
        lambda rows: rows[0].update(Approval_Status="Approved"),
    )
    errors, _ = validate_vendor_project(target, date(2026, 12, 15))
    assert any("unsupported approval" in e for e in errors)


def test_unsupported_evidence_verification(tmp_path):
    target = mutate(
        tmp_path,
        "vendor_evidence_register.csv",
        lambda rows: rows[0].update(Verification_Status="Verified"),
    )
    errors, _ = validate_vendor_project(target, date(2026, 12, 15))
    assert any("unsupported verification" in e for e in errors)


def test_unsupported_capa_closure(tmp_path):
    target = mutate(
        tmp_path,
        "vendor_corrective_action_plan.csv",
        lambda rows: rows[0].update(Closure_Status="Closed", Completion_Date=""),
    )
    errors, _ = validate_vendor_project(target, date(2026, 12, 15))
    assert any("unsupported closure" in e for e in errors)


def test_invalid_enterprise_cross_reference(tmp_path):
    target = mutate(
        tmp_path,
        "vendor_risk_register.csv",
        lambda rows: rows[0].update(Enterprise_Risk_ID="R-999"),
    )
    errors, _ = validate_vendor_project(target, date(2026, 12, 15))
    assert any("unknown Enterprise_Risk_ID" in e for e in errors)


def test_invalid_policy_reference(tmp_path):
    target = mutate(
        tmp_path, "vendor_control_mapping.csv", lambda rows: rows[0].update(Policy_ID="XYZ-POL-999")
    )
    errors, _ = validate_vendor_project(target, date(2026, 12, 15))
    assert any("invalid Policy_ID" in e for e in errors)


def test_invalid_vendor_evidence_reference(tmp_path):
    target = mutate(
        tmp_path, "vendor_risk_register.csv", lambda rows: rows[0].update(Evidence_ID="VEV-999")
    )
    errors, _ = validate_vendor_project(target, date(2026, 12, 15))
    assert any("unknown Evidence_ID" in e for e in errors)


def test_invalid_control_reference(tmp_path):
    target = mutate(
        tmp_path, "vendor_control_mapping.csv", lambda rows: rows[0].update(Control_ID="A.9.99")
    )
    errors, _ = validate_vendor_project(target, date(2026, 12, 15))
    assert any("invalid ISO control" in e for e in errors)


def test_invalid_vendor_identifier_in_response(tmp_path):
    target = mutate(
        tmp_path,
        "vendor_questionnaire_responses.csv",
        lambda rows: rows[0].update(Vendor_ID="VND-999"),
    )
    errors, _ = validate_vendor_project(target, date(2026, 12, 15))
    assert any("unknown Vendor_ID" in e for e in errors)
