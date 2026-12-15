"""Tests for the Phase 3 asset validation script."""

from __future__ import annotations

import csv
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

from validate_assets import (
    INVENTORY_FIELDS,
    OWNERSHIP_FIELDS,
    main,
    validate_assets,
)


def write_csv(path: Path, fields: tuple[str, ...], rows: list[dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


@pytest.fixture
def valid_inventory_row() -> dict[str, str]:
    return {
        "Asset ID": "XYZ-TEST-001",
        "Asset Name": "Simulated Test Asset",
        "Asset Category": "Virtual Machine",
        "Asset Description": "Fictional validation fixture",
        "Department": "IT Operations",
        "Asset Owner": "IT Manager Role",
        "Asset Custodian": "Cloud Operations Team",
        "Location": "India Cloud Region",
        "Deployment Type": "Public Cloud",
        "Operating System": "Linux",
        "Data Classification": "Internal",
        "Business Criticality": "Medium",
        "Confidentiality": "Medium",
        "Integrity": "High",
        "Availability": "Medium",
        "Internet Facing": "No",
        "Contains Personal Data": "No",
        "Vendor": "Simulated Cloud Provider",
        "Lifecycle Status": "Active",
        "Last Review Date": "2026-01-01",
        "Next Review Date": "2026-07-01",
        "Security Requirements": "Encryption and access control",
    }


@pytest.fixture
def valid_ownership_row() -> dict[str, str]:
    return {
        "Asset ID": "XYZ-TEST-001",
        "Asset Name": "Simulated Test Asset",
        "Business Owner": "IT Manager Role",
        "Technical Custodian": "Cloud Operations Team",
        "Department": "IT Operations",
        "Security Responsibility": "Operate approved safeguards",
        "Access Approval Authority": "IT Manager Role",
        "Review Frequency": "Semiannually",
    }


def test_repository_asset_data_passes_validation() -> None:
    errors, inventory_count, ownership_count = validate_assets()

    assert errors == []
    assert inventory_count >= 35
    assert ownership_count >= 25


def test_duplicate_id_and_invalid_values_are_detected(
    tmp_path: Path,
    valid_inventory_row: dict[str, str],
    valid_ownership_row: dict[str, str],
) -> None:
    duplicate = valid_inventory_row | {
        "Asset Name": "Duplicate Asset",
        "Data Classification": "Secret",
        "Business Criticality": "Extreme",
    }
    inventory_path = tmp_path / "asset_inventory.csv"
    ownership_path = tmp_path / "asset_ownership_matrix.csv"
    write_csv(inventory_path, INVENTORY_FIELDS, [valid_inventory_row, duplicate])
    write_csv(ownership_path, OWNERSHIP_FIELDS, [valid_ownership_row])

    errors, _, _ = validate_assets(inventory_path, ownership_path)

    assert any("duplicate Asset ID" in error for error in errors)
    assert any("invalid Data Classification" in error for error in errors)
    assert any("invalid Business Criticality" in error for error in errors)


def test_unknown_ownership_reference_is_detected(
    tmp_path: Path,
    valid_inventory_row: dict[str, str],
    valid_ownership_row: dict[str, str],
) -> None:
    inventory_path = tmp_path / "asset_inventory.csv"
    ownership_path = tmp_path / "asset_ownership_matrix.csv"
    write_csv(inventory_path, INVENTORY_FIELDS, [valid_inventory_row])
    unknown = valid_ownership_row | {"Asset ID": "XYZ-TEST-999"}
    write_csv(ownership_path, OWNERSHIP_FIELDS, [unknown])

    errors, _, _ = validate_assets(inventory_path, ownership_path)

    assert any("does not exist in the inventory" in error for error in errors)


def test_missing_owner_and_reversed_dates_are_detected(
    tmp_path: Path,
    valid_inventory_row: dict[str, str],
    valid_ownership_row: dict[str, str],
) -> None:
    inventory_path = tmp_path / "asset_inventory.csv"
    ownership_path = tmp_path / "asset_ownership_matrix.csv"
    invalid = valid_inventory_row | {
        "Asset Owner": "",
        "Last Review Date": "2026-08-01",
        "Next Review Date": "2026-07-01",
    }
    write_csv(inventory_path, INVENTORY_FIELDS, [invalid])
    write_csv(ownership_path, OWNERSHIP_FIELDS, [valid_ownership_row])

    errors, _, _ = validate_assets(inventory_path, ownership_path)

    assert any("missing asset owner" in error for error in errors)
    assert any("Last Review Date must be before" in error for error in errors)


def test_cli_returns_nonzero_when_validation_fails(tmp_path: Path) -> None:
    inventory_path = tmp_path / "asset_inventory.csv"
    inventory_path.write_text("wrong,header\nvalue,row\n", encoding="utf-8")

    result = main(
        [
            "--inventory",
            str(inventory_path),
            "--ownership-matrix",
            str(tmp_path / "missing.csv"),
        ]
    )

    assert result == 1
