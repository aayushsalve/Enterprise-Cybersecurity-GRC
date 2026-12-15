"""Tests for the Phase 5 ISO/IEC 27001 validation utility."""

from __future__ import annotations

import sys
from collections import Counter
from copy import deepcopy
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

from validate_iso27001 import (
    CATEGORY_DISTRIBUTION,
    load_control_register,
    validate_control_register,
)


@pytest.fixture
def controls() -> list[dict[str, str]]:
    return load_control_register()


def test_annex_a_control_count(controls: list[dict[str, str]]) -> None:
    assert len(controls) == 93


def test_unique_control_ids(controls: list[dict[str, str]]) -> None:
    ids = [row["Control ID"] for row in controls]
    assert len(ids) == len(set(ids))


def test_correct_category_distribution(controls: list[dict[str, str]]) -> None:
    distribution = Counter(row["Control Category"] for row in controls)
    assert distribution == CATEGORY_DISTRIBUTION


def test_duplicate_control_id_is_detected(
    controls: list[dict[str, str]],
) -> None:
    changed = deepcopy(controls)
    changed[1]["Control ID"] = changed[0]["Control ID"]

    errors = validate_control_register(changed)

    assert any("Duplicate Control ID" in error for error in errors)


def test_invalid_implementation_status_is_detected(
    controls: list[dict[str, str]],
) -> None:
    changed = deepcopy(controls)
    changed[0]["Implementation Status"] = "Fully Compliant"

    errors = validate_control_register(changed)

    assert any("invalid implementation status" in error for error in errors)


def test_invalid_applicability_value_is_detected(
    controls: list[dict[str, str]],
) -> None:
    changed = deepcopy(controls)
    changed[0]["Applicability"] = "Maybe"

    errors = validate_control_register(changed)

    assert any("invalid applicability" in error for error in errors)


def test_missing_control_owner_is_detected(
    controls: list[dict[str, str]],
) -> None:
    changed = deepcopy(controls)
    changed[0]["Control Owner"] = ""

    errors = validate_control_register(changed)

    assert any("Control Owner" in error for error in errors)


def test_missing_exclusion_justification_is_detected(
    controls: list[dict[str, str]],
) -> None:
    changed = deepcopy(controls)
    excluded = next(row for row in changed if row["Applicability"] == "Not Applicable")
    excluded["Applicability Justification"] = ""

    errors = validate_control_register(changed)

    assert any("non-applicable control has no justification" in error for error in errors)


def test_invalid_risk_reference_is_detected(
    controls: list[dict[str, str]],
) -> None:
    changed = deepcopy(controls)
    changed[0]["Related Risk IDs"] = "R-NOT-REAL"

    errors = validate_control_register(changed, {"R-001"})

    assert any("unknown Risk ID R-NOT-REAL" in error for error in errors)


def test_invalid_asset_reference_is_detected(
    controls: list[dict[str, str]],
) -> None:
    changed = deepcopy(controls)
    changed[0]["Related Asset IDs"] = "XYZ-NOT-REAL"

    errors = validate_control_register(changed, valid_asset_ids={"XYZ-HW-001"})

    assert any("unknown Asset ID XYZ-NOT-REAL" in error for error in errors)


@pytest.mark.parametrize(
    "field",
    ["Official Control Name", "Control Objective", "Applicability", "Evidence Required"],
)
def test_missing_mandatory_fields_are_detected(controls: list[dict[str, str]], field: str) -> None:
    changed = deepcopy(controls)
    changed[0][field] = ""

    errors = validate_control_register(changed)

    assert any("missing mandatory field" in error for error in errors)
