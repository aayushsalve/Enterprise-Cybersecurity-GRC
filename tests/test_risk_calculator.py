"""Tests for the Phase 4 risk calculator."""

from __future__ import annotations

import csv
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

from risk_calculator import (
    REQUIRED_CSV_FIELDS,
    RiskInputError,
    calculate_inherent_risk,
    calculate_record,
    calculate_residual_risk,
    calculate_risk_score,
    determine_risk_level,
    load_and_calculate_csv,
)


def write_csv(path: Path, fields: tuple[str, ...] | list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def risk_row(**overrides: str) -> dict[str, str]:
    row = {
        "Risk ID": "R-TEST-001",
        "Inherent Likelihood": "4",
        "Inherent Impact": "5",
        "Residual Likelihood": "2",
        "Residual Impact": "4",
    }
    row.update(overrides)
    return row


def test_minimum_risk_score() -> None:
    assert calculate_risk_score(1, 1) == (1, "Low")


def test_maximum_risk_score() -> None:
    assert calculate_risk_score(5, 5) == (25, "Critical")


@pytest.mark.parametrize(
    ("score", "level"),
    [
        (1, "Low"),
        (4, "Low"),
        (5, "Medium"),
        (9, "Medium"),
        (10, "High"),
        (16, "High"),
        (17, "Critical"),
        (25, "Critical"),
    ],
)
def test_risk_classification_boundaries(score: int, level: str) -> None:
    assert determine_risk_level(score) == level


@pytest.mark.parametrize("value", [0, 6, -1, 2.5, "invalid", ""])
def test_invalid_likelihood_values(value: object) -> None:
    with pytest.raises(RiskInputError, match="Likelihood"):
        calculate_risk_score(value, 3)


@pytest.mark.parametrize("value", [0, 6, -1, 2.5, "invalid", ""])
def test_invalid_impact_values(value: object) -> None:
    with pytest.raises(RiskInputError, match="Impact"):
        calculate_risk_score(3, value)


def test_inherent_risk_calculation() -> None:
    assert calculate_inherent_risk(4, 5) == (20, "Critical")


def test_residual_risk_calculation() -> None:
    assert calculate_residual_risk(2, 4) == (8, "Medium")


def test_calculate_record_adds_separate_results() -> None:
    result = calculate_record(risk_row())

    assert result["Inherent Risk Score"] == "20"
    assert result["Inherent Risk Level"] == "Critical"
    assert result["Residual Risk Score"] == "8"
    assert result["Residual Risk Level"] == "Medium"


def test_csv_processing_exports_calculated_results(tmp_path: Path) -> None:
    input_path = tmp_path / "risks.csv"
    write_csv(
        input_path,
        REQUIRED_CSV_FIELDS,
        [risk_row(), risk_row(**{"Risk ID": "R-TEST-002", "Residual Likelihood": "5"})],
    )

    rows, fields = load_and_calculate_csv(input_path)

    assert len(rows) == 2
    assert rows[0]["Inherent Risk Score"] == "20"
    assert rows[1]["Residual Risk Score"] == "20"
    assert "Residual Risk Level" in fields


def test_incorrect_csv_headers_are_rejected(tmp_path: Path) -> None:
    input_path = tmp_path / "bad.csv"
    write_csv(
        input_path,
        ("Risk ID", "Likelihood", "Impact"),
        [{"Risk ID": "R-1", "Likelihood": "2", "Impact": "3"}],
    )

    with pytest.raises(RiskInputError, match="missing required header"):
        load_and_calculate_csv(input_path)


def test_missing_csv_value_is_rejected(tmp_path: Path) -> None:
    input_path = tmp_path / "missing.csv"
    write_csv(input_path, REQUIRED_CSV_FIELDS, [risk_row(**{"Residual Impact": ""})])

    with pytest.raises(RiskInputError, match="missing required field"):
        load_and_calculate_csv(input_path)
