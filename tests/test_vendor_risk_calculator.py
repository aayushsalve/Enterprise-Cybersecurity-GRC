from __future__ import annotations

import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))
from vendor_risk_calculator import (
    build_summary,
    calculate_risk,
    evidence_verification_rate,
    questionnaire_score,
)


@pytest.mark.parametrize(
    ("likelihood", "impact", "expected"),
    [
        (1, 1, (1, "Low")),
        (2, 2, (4, "Low")),
        (1, 5, (5, "Medium")),
        (3, 3, (9, "Medium")),
        (2, 5, (10, "High")),
        (4, 4, (16, "High")),
        (4, 5, (20, "Critical")),
        (5, 5, (25, "Critical")),
    ],
)
def test_risk_boundaries(likelihood, impact, expected):
    assert calculate_risk(likelihood, impact) == expected


@pytest.mark.parametrize("value", [0, 6, -1, "bad", 2.5])
def test_invalid_risk_values(value):
    with pytest.raises(ValueError):
        calculate_risk(value, 3)


def test_weighted_questionnaire_scoring():
    questions = [
        {"Question_ID": "Q1", "Question_Weight": "3"},
        {"Question_ID": "Q2", "Question_Weight": "1"},
        {"Question_ID": "Q3", "Question_Weight": "2"},
    ]
    responses = [
        {"Question_ID": "Q1", "Vendor_Response": "Yes"},
        {"Question_ID": "Q2", "Vendor_Response": "Partially"},
        {"Question_ID": "Q3", "Vendor_Response": "No"},
    ]
    result = questionnaire_score(responses, questions)
    assert result["score"] == 58.33
    assert result["coverage_percentage"] == 100.0


def test_not_applicable_excluded_and_not_assessed_reported():
    questions = [
        {"Question_ID": "Q1", "Question_Weight": "4"},
        {"Question_ID": "Q2", "Question_Weight": "2"},
        {"Question_ID": "Q3", "Question_Weight": "5"},
    ]
    responses = [
        {"Question_ID": "Q1", "Vendor_Response": "Yes"},
        {"Question_ID": "Q2", "Vendor_Response": "Not Applicable"},
        {"Question_ID": "Q3", "Vendor_Response": "Not Assessed"},
    ]
    result = questionnaire_score(responses, questions)
    assert result["score"] == 100.0
    assert result["coverage_percentage"] == 50.0
    assert result["unassessed"] == 1


def test_empty_questionnaire_handles_zero_denominator():
    assert questionnaire_score([], []) == {
        "score": 0.0,
        "coverage_percentage": 0.0,
        "assessed": 0,
        "unassessed": 0,
        "applicable": 0,
    }


def test_evidence_verification_rate_empty_and_values():
    assert evidence_verification_rate([]) == 0.0
    rows = [
        {"Verification_Status": "Verified"},
        {"Verification_Status": "Not Requested"},
        {"Verification_Status": "Verified"},
        {"Verification_Status": "Pending Verification"},
    ]
    assert evidence_verification_rate(rows) == 50.0


def test_build_summary_handles_overdue_assessment_and_expired_contract(tmp_path):
    import csv
    import shutil

    target = tmp_path / "vendor_management"
    shutil.copytree(PROJECT_ROOT / "vendor_management", target)
    path = target / "vendor_inventory.csv"
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        rows = list(reader)
    rows[0]["Next_Assessment_Date"] = "2026-01-01"
    rows[1]["Contract_End_Date"] = "2026-01-01"
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    summary = build_summary(target, __import__("datetime").date(2026, 12, 15))
    assert "VND-001" in summary["overdue_assessments"]
    assert "VND-002" in summary["expired_contracts"]


def test_build_summary_detects_sla_breach(tmp_path):
    import csv
    import shutil

    target = tmp_path / "vendor_management"
    shutil.copytree(PROJECT_ROOT / "vendor_management", target)
    path = target / "vendor_sla_register.csv"
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        rows = list(reader)
    rows[0]["SLA_Status"] = "Breached"
    rows[0]["Actual_Value"] = "99.0"
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    summary = build_summary(target, __import__("datetime").date(2026, 12, 15))
    assert summary["sla_breaches"] == ["SLA-001"]
