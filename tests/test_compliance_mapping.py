"""Tests for Phase 6 compliance mapping validation."""

from __future__ import annotations

import sys
from copy import deepcopy
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

from validate_compliance_mapping import (
    CURRENT_FIELDS,
    OBLIGATION_FIELDS,
    load_csv,
    validate_obligations,
    validate_profile,
)


@pytest.fixture
def profiles() -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    current, current_errors = load_csv(
        PROJECT_ROOT / "compliance" / "nist_csf" / "nist_current_profile.csv",
        CURRENT_FIELDS,
    )
    target, target_errors = load_csv(
        PROJECT_ROOT / "compliance" / "nist_csf" / "nist_target_profile.csv"
    )
    assert current_errors == []
    assert target_errors == []
    return current, target


@pytest.fixture
def obligations() -> list[dict[str, str]]:
    rows, errors = load_csv(
        PROJECT_ROOT / "compliance" / "india_regulatory" / "regulatory_obligation_register.csv",
        OBLIGATION_FIELDS,
    )
    assert errors == []
    return rows


def test_csv_structure_profiles_are_consistent(
    profiles: tuple[list[dict[str, str]], list[dict[str, str]]],
) -> None:
    assert validate_profile(*profiles) == []


def test_required_columns_are_enforced(tmp_path: Path) -> None:
    path = tmp_path / "bad.csv"
    path.write_text("Function,Category ID\\nGovern,GV.OC\\n", encoding="utf-8")
    _, errors = load_csv(path, CURRENT_FIELDS)
    assert any("invalid header" in error for error in errors)


def test_duplicate_obligation_ids_are_detected(
    obligations: list[dict[str, str]],
) -> None:
    changed = deepcopy(obligations)
    changed[1]["Obligation ID"] = changed[0]["Obligation ID"]
    errors = validate_obligations(changed, set(), set(), set())
    assert any("duplicate Obligation ID" in error for error in errors)


def test_invalid_assessment_status_is_detected(
    obligations: list[dict[str, str]],
) -> None:
    changed = deepcopy(obligations)
    changed[0]["Assessment Status"] = "Compliant"
    errors = validate_obligations(changed, set(), set(), set())
    assert any("invalid Assessment Status" in error for error in errors)


def test_invalid_legal_status_is_detected(
    obligations: list[dict[str, str]],
) -> None:
    changed = deepcopy(obligations)
    changed[0]["Legal Status"] = "Effective"
    errors = validate_obligations(changed, set(), set(), set())
    assert any("invalid Legal Status" in error for error in errors)


def test_invalid_risk_reference_is_detected(
    obligations: list[dict[str, str]],
) -> None:
    changed = deepcopy(obligations)
    changed[0]["Related Risk IDs"] = "R-NOT-REAL"
    errors = validate_obligations(changed, {"R-001"}, set(), set())
    assert any("unknown Risk ID" in error for error in errors)


def test_invalid_asset_reference_is_detected(
    obligations: list[dict[str, str]],
) -> None:
    changed = deepcopy(obligations)
    changed[0]["Related Asset IDs"] = "XYZ-NOT-REAL"
    errors = validate_obligations(changed, set(), {"XYZ-HW-001"}, set())
    assert any("unknown Asset ID" in error for error in errors)


def test_invalid_iso_control_reference_is_detected(
    obligations: list[dict[str, str]],
) -> None:
    changed = deepcopy(obligations)
    changed[0]["Related ISO Controls"] = "A.9.99"
    errors = validate_obligations(changed, set(), set(), {"A.5.1"})
    assert any("unknown ISO Control" in error for error in errors)


def test_missing_source_reference_is_detected(
    obligations: list[dict[str, str]],
) -> None:
    changed = deepcopy(obligations)
    changed[0]["Official Source URL"] = ""
    errors = validate_obligations(changed, set(), set(), set())
    assert any("Official Source URL" in error or "official source URL" in error for error in errors)


def test_missing_applicability_justification_is_detected(
    obligations: list[dict[str, str]],
) -> None:
    changed = deepcopy(obligations)
    changed[0]["Applicability Justification"] = ""
    errors = validate_obligations(changed, set(), set(), set())
    assert any("applicability justification" in error.lower() for error in errors)


def test_profile_duplicate_subcategory_is_detected(
    profiles: tuple[list[dict[str, str]], list[dict[str, str]]],
) -> None:
    current, target = deepcopy(profiles)
    target[1]["Subcategory ID"] = target[0]["Subcategory ID"]
    errors = validate_profile(current, target)
    assert any("duplicate Subcategory ID" in error for error in errors)


def test_profile_invalid_current_status_is_detected(
    profiles: tuple[list[dict[str, str]], list[dict[str, str]]],
) -> None:
    current, target = deepcopy(profiles)
    current[0]["Current Implementation Status"] = "Mature"
    errors = validate_profile(current, target)
    assert any("invalid status" in error for error in errors)
