"""Tests for the Phase 7 policy validation utility."""

from __future__ import annotations

import shutil
import sys
from copy import deepcopy
from datetime import date
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

from validate_policies import (
    POLICY_DOCUMENTS,
    REGISTER_FIELDS,
    load_csv,
    validate_mapping,
    validate_policy_documents,
    validate_register,
)


@pytest.fixture
def register() -> list[dict[str, str]]:
    rows, errors = load_csv(PROJECT_ROOT / "policies" / "policy_register.csv", REGISTER_FIELDS)
    assert errors == []
    return rows


def source_rows(path: Path) -> list[dict[str, str]]:
    rows, errors = load_csv(path)
    assert errors == []
    return rows


def test_policy_register_structure(register: list[dict[str, str]]) -> None:
    assert len(register) == 12
    assert {row["Policy ID"] for row in register} == set(POLICY_DOCUMENTS)
    assert {row["Policy Status"] for row in register} == {"Draft"}


def test_duplicate_policy_ids_are_detected(
    register: list[dict[str, str]],
) -> None:
    changed = deepcopy(register)
    changed[1]["Policy ID"] = changed[0]["Policy ID"]
    errors = validate_register(changed, as_of=date(2026, 12, 15))
    assert any("Duplicate Policy ID" in error for error in errors)


def test_missing_policy_document_is_detected(
    register: list[dict[str, str]], tmp_path: Path
) -> None:
    for filename in POLICY_DOCUMENTS.values():
        shutil.copy2(PROJECT_ROOT / "policies" / filename, tmp_path / filename)
    (tmp_path / POLICY_DOCUMENTS["XYZ-POL-001"]).unlink()

    errors = validate_policy_documents(tmp_path, register)

    assert any("missing policy document" in error for error in errors)


def test_invalid_policy_status_is_detected(
    register: list[dict[str, str]],
) -> None:
    changed = deepcopy(register)
    changed[0]["Policy Status"] = "Effective"
    errors = validate_register(changed, as_of=date(2026, 12, 15))
    assert any("invalid Policy Status" in error for error in errors)


def test_missing_policy_owner_is_detected(
    register: list[dict[str, str]],
) -> None:
    changed = deepcopy(register)
    changed[0]["Policy Owner"] = ""
    errors = validate_register(changed, as_of=date(2026, 12, 15))
    assert any(
        "missing Policy Owner" in error or "missing policy owner" in error for error in errors
    )


def test_missing_approval_authority_is_detected(
    register: list[dict[str, str]],
) -> None:
    changed = deepcopy(register)
    changed[0]["Approval Authority"] = ""
    errors = validate_register(changed, as_of=date(2026, 12, 15))
    assert any(
        "missing Approval Authority" in error or "missing approval authority" in error
        for error in errors
    )


def test_invalid_review_date_is_detected(
    register: list[dict[str, str]],
) -> None:
    changed = deepcopy(register)
    changed[0]["Next Review Date"] = "31-12-2027"
    errors = validate_register(changed, as_of=date(2026, 12, 15))
    assert any("invalid date" in error for error in errors)


def test_expired_review_date_is_detected(
    register: list[dict[str, str]],
) -> None:
    changed = deepcopy(register)
    changed[0]["Last Review Date"] = "2026-01-01"
    changed[0]["Next Review Date"] = "2026-02-01"
    errors = validate_register(changed, as_of=date(2026, 12, 15))
    assert any("review is expired" in error for error in errors)


def test_invalid_iso_control_reference_is_detected(
    register: list[dict[str, str]],
) -> None:
    mapping = source_rows(PROJECT_ROOT / "policies" / "policy_control_mapping.csv")
    mapping = deepcopy(mapping)
    mapping[0]["ISO Annex A Control ID"] = "A.9.99"
    controls = source_rows(
        PROJECT_ROOT / "compliance" / "iso27001" / "annex_a_control_register.csv"
    )
    nist = source_rows(PROJECT_ROOT / "compliance" / "nist_csf" / "nist_target_profile.csv")
    errors = validate_mapping(mapping, register, {"R-001"}, controls, nist)
    assert any("unknown ISO Control ID" in error for error in errors)


def test_invalid_risk_reference_is_detected(
    register: list[dict[str, str]],
) -> None:
    mapping = source_rows(PROJECT_ROOT / "policies" / "policy_control_mapping.csv")
    mapping = deepcopy(mapping)
    mapping[0]["Related Risk ID"] = "R-NOT-REAL"
    controls = source_rows(
        PROJECT_ROOT / "compliance" / "iso27001" / "annex_a_control_register.csv"
    )
    nist = source_rows(PROJECT_ROOT / "compliance" / "nist_csf" / "nist_target_profile.csv")
    errors = validate_mapping(mapping, register, {"R-001"}, controls, nist)
    assert any("unknown Risk ID" in error for error in errors)


def test_missing_mandatory_policy_section_is_detected(
    register: list[dict[str, str]], tmp_path: Path
) -> None:
    for filename in POLICY_DOCUMENTS.values():
        shutil.copy2(PROJECT_ROOT / "policies" / filename, tmp_path / filename)
    target = tmp_path / POLICY_DOCUMENTS["XYZ-POL-002"]
    target.write_text(
        target.read_text(encoding="utf-8").replace(
            "## Emergency Access", "## Emergency Assistance"
        ),
        encoding="utf-8",
    )

    errors = validate_policy_documents(tmp_path, register)

    assert any("missing mandatory section 'Emergency Access'" in error for error in errors)
