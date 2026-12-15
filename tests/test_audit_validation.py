"""Tests for the Phase 8 internal audit validation utility."""

from __future__ import annotations

import sys
from copy import deepcopy
from datetime import date
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

from validate_audit import (
    CHECK_FIELDS,
    calculate_audit_statistics,
    load_csv,
    validate_capa,
    validate_checklist,
    validate_dates,
    validate_evidence,
    validate_findings,
    validate_unique_ids,
)

AUDIT_DIR = PROJECT_ROOT / "audit"


def read(path: Path, fields: tuple[str, ...] | None = None):
    rows, errors = load_csv(path, fields)
    assert errors == []
    return rows


@pytest.fixture
def checks():
    return read(AUDIT_DIR / "audit_checklist.csv", CHECK_FIELDS)


@pytest.fixture
def evidence():
    return read(AUDIT_DIR / "audit_evidence_register.csv")


@pytest.fixture
def findings():
    return read(AUDIT_DIR / "audit_findings_register.csv")


@pytest.fixture
def capa():
    return read(AUDIT_DIR / "corrective_action_plan.csv")


@pytest.fixture
def ids():
    risks = {row["Risk ID"] for row in read(PROJECT_ROOT / "risk_management" / "risk_register.csv")}
    assets = {
        row["Asset ID"] for row in read(PROJECT_ROOT / "asset_management" / "asset_inventory.csv")
    }
    policies = {row["Policy ID"] for row in read(PROJECT_ROOT / "policies" / "policy_register.csv")}
    controls = {
        row["Control ID"]
        for row in read(PROJECT_ROOT / "compliance" / "iso27001" / "annex_a_control_register.csv")
    }
    nist = {
        row["Subcategory ID"]
        for row in read(PROJECT_ROOT / "compliance" / "nist_csf" / "nist_target_profile.csv")
    }
    obligations = {
        row["Obligation ID"]
        for row in read(
            PROJECT_ROOT / "compliance" / "india_regulatory" / "regulatory_obligation_register.csv"
        )
    }
    evidence_ids = {row["Evidence_ID"] for row in read(AUDIT_DIR / "audit_evidence_register.csv")}
    return risks, assets, policies, controls, nist, obligations, evidence_ids


def test_duplicate_identifiers_are_detected(checks):
    changed = deepcopy(checks)
    changed[1]["Audit_Check_ID"] = changed[0]["Audit_Check_ID"]
    errors = validate_unique_ids(changed, "Audit_Check_ID", "Checklist")
    assert any("duplicate Audit_Check_ID" in error for error in errors)


def test_invalid_assessment_status_is_detected(checks, ids):
    risks, _assets, policies, controls, nist, obligations, evidence_ids = ids
    changed = deepcopy(checks)
    changed[0]["Assessment_Status"] = "Effective"
    errors = validate_checklist(changed, risks, policies, evidence_ids, controls, nist, obligations)
    assert any("invalid Assessment_Status" in error for error in errors)


def test_invalid_severity_is_detected(findings, checks, ids):
    risks, assets, policies, _controls, _nist, _obligations, evidence_ids = ids
    changed = deepcopy(findings)
    changed[0]["Severity"] = "Extreme"
    control_refs = {(row["Framework"], row["Control_ID"]) for row in checks}
    errors = validate_findings(changed, checks, risks, assets, policies, evidence_ids, control_refs)
    assert any("invalid Severity" in error for error in errors)


def test_missing_evidence_reference_is_detected(checks, ids):
    risks, _assets, policies, controls, nist, obligations, _evidence_ids = ids
    changed = deepcopy(checks)
    changed[0]["Evidence_ID"] = "EV-AUD-999"
    errors = validate_checklist(changed, risks, policies, set(), controls, nist, obligations)
    assert any("unknown Evidence_ID" in error for error in errors)


def test_invalid_control_reference_is_detected(checks, ids):
    risks, _assets, policies, controls, nist, obligations, evidence_ids = ids
    changed = deepcopy(checks)
    changed[0]["Framework"] = "ISO/IEC 27001:2022 Annex A"
    changed[0]["Control_ID"] = "A.9.99"
    errors = validate_checklist(changed, risks, policies, evidence_ids, controls, nist, obligations)
    assert any("unknown ISO Annex A Control_ID" in error for error in errors)


def test_invalid_risk_and_asset_references_are_detected(findings, checks, ids):
    _risks, assets, policies, _controls, _nist, _obligations, evidence_ids = ids
    changed = deepcopy(findings)
    changed[0]["Risk_ID"] = "R-NOT-REAL"
    changed[1]["Asset_ID"] = "XYZ-NOT-REAL"
    control_refs = {(row["Framework"], row["Control_ID"]) for row in checks}
    errors = validate_findings(changed, checks, set(), assets, policies, evidence_ids, control_refs)
    assert any("unknown Risk_ID" in error for error in errors)
    assert any("unknown Asset_ID" in error for error in errors)


def test_missing_corrective_action_is_detected(capa, findings, evidence):
    changed = deepcopy(capa)
    changed = [row for row in changed if row["Finding_ID"] != findings[0]["Finding_ID"]]
    evidence_ids = {row["Evidence_ID"] for row in evidence}
    errors, _ = validate_capa(changed, findings, evidence_ids, date(2026, 12, 15))
    assert any("nonconformity has no corrective action" in error for error in errors)


def test_overdue_remediation_is_detected(capa, findings, evidence):
    changed = deepcopy(capa)
    changed[0]["Target_Date"] = "2026-01-01"
    changed[0]["Start_Date"] = "2025-12-01"
    evidence_ids = {row["Evidence_ID"] for row in evidence}
    errors, overdue = validate_capa(changed, findings, evidence_ids, date(2026, 12, 15))
    assert len(overdue) == 1
    assert errors == []


def test_unsupported_finding_closure_is_detected(capa, findings, evidence):
    changed_findings = deepcopy(findings)
    changed_findings[0]["Finding_Status"] = "Closed"
    evidence_ids = {row["Evidence_ID"] for row in evidence}
    errors, _ = validate_capa(capa, changed_findings, evidence_ids, date(2026, 12, 15))
    assert any("closed finding lacks approved completed CAPA" in error for error in errors)


def test_audit_metric_calculations_are_correct():
    checks = [
        {"Assessment_Status": "Conforming"},
        {"Assessment_Status": "Not Assessed"},
        {"Assessment_Status": "Nonconforming"},
        {"Assessment_Status": "Partially Conforming"},
    ]
    evidence = [
        {"Verification_Status": "Verified"},
        {"Verification_Status": "Not Collected"},
    ]
    findings = [
        {
            "Finding_Status": "Closed",
            "Severity": "High",
            "Finding_Classification": "Minor Nonconformity",
        },
        {
            "Finding_Status": "Open",
            "Severity": "Critical",
            "Finding_Classification": "Major Nonconformity",
        },
    ]
    capa = [
        {"Target_Date": "2026-01-01", "Action_Status": "Planned - Simulated"},
        {"Target_Date": "2027-01-01", "Action_Status": "In Progress"},
    ]
    metrics = calculate_audit_statistics(checks, evidence, findings, capa, date(2026, 12, 15))
    assert metrics["assessment_coverage_percentage"] == 75.0
    assert metrics["conforming_controls"] == 1
    assert metrics["nonconforming_controls"] == 2
    assert metrics["open_findings"] == 1
    assert metrics["finding_closure_rate"] == 50.0
    assert metrics["overdue_corrective_actions"] == 1
    assert metrics["evidence_verification_rate"] == 50.0


def test_empty_dataset_metrics_are_safe():
    metrics = calculate_audit_statistics([], [], [], [], date(2026, 12, 15))
    assert metrics["assessment_coverage_percentage"] == 0.0
    assert metrics["finding_closure_rate"] == 0.0
    assert metrics["evidence_verification_rate"] == 0.0
    assert metrics["findings_by_severity"] == {}


def test_invalid_date_format_is_detected(capa):
    changed = deepcopy(capa)
    changed[0]["Target_Date"] = "31-01-2027"
    errors = validate_dates(changed, ("Target_Date",), "CAPA")
    assert any("invalid Target_Date" in error for error in errors)


def test_verified_evidence_requires_verifier(evidence):
    changed = deepcopy(evidence)
    changed[0]["Verification_Status"] = "Verified"
    changed[0]["Verified_By"] = ""
    check_ids = {row["Audit_Check_ID"] for row in read(AUDIT_DIR / "audit_checklist.csv")}
    errors = validate_evidence(changed, check_ids)
    assert any("lacks Verified_By" in error for error in errors)
