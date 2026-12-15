"""Validate Phase 3 asset-management CSV data."""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from datetime import date
from pathlib import Path

DEFAULT_ASSET_INVENTORY = (
    Path(__file__).resolve().parents[1] / "asset_management" / "asset_inventory.csv"
)
DEFAULT_OWNERSHIP_MATRIX = (
    Path(__file__).resolve().parents[1] / "asset_management" / "asset_ownership_matrix.csv"
)

INVENTORY_FIELDS = (
    "Asset ID",
    "Asset Name",
    "Asset Category",
    "Asset Description",
    "Department",
    "Asset Owner",
    "Asset Custodian",
    "Location",
    "Deployment Type",
    "Operating System",
    "Data Classification",
    "Business Criticality",
    "Confidentiality",
    "Integrity",
    "Availability",
    "Internet Facing",
    "Contains Personal Data",
    "Vendor",
    "Lifecycle Status",
    "Last Review Date",
    "Next Review Date",
    "Security Requirements",
)
OWNERSHIP_FIELDS = (
    "Asset ID",
    "Asset Name",
    "Business Owner",
    "Technical Custodian",
    "Department",
    "Security Responsibility",
    "Access Approval Authority",
    "Review Frequency",
)

CLASSIFICATIONS = {"Public", "Internal", "Confidential", "Restricted"}
CRITICALITY = {"Low", "Medium", "High", "Critical"}
CIA_RATINGS = {"Low", "Medium", "High"}
YES_NO = {"Yes", "No"}


def load_csv(
    path: Path, expected_fields: tuple[str, ...]
) -> tuple[list[dict[str, str]], list[str]]:
    """Read a CSV and report structural errors without silently accepting bad data."""
    errors: list[str] = []
    if not path.is_file():
        return [], [f"{path}: file does not exist"]

    try:
        with path.open("r", encoding="utf-8-sig", newline="") as csv_file:
            reader = csv.DictReader(csv_file)
            if reader.fieldnames != list(expected_fields):
                errors.append(
                    f"{path.name}: invalid header; expected {list(expected_fields)!r}, "
                    f"received {reader.fieldnames!r}"
                )
            rows = list(reader)
    except (OSError, csv.Error) as exc:
        return [], [f"{path.name}: unable to read CSV: {exc}"]

    for line_number, row in enumerate(rows, start=2):
        if None in row:
            errors.append(f"{path.name}:{line_number}: row has extra CSV fields")
        if any(value is None for value in row.values()):
            errors.append(f"{path.name}:{line_number}: row has missing CSV fields")

    return rows, errors


def validate_inventory(rows: list[dict[str, str]]) -> list[str]:
    """Validate required inventory fields and controlled values."""
    errors: list[str] = []
    asset_ids = Counter(row.get("Asset ID", "").strip() for row in rows)

    for asset_id, count in asset_ids.items():
        if not asset_id:
            errors.append("asset_inventory.csv: an asset has a missing Asset ID")
        elif count > 1:
            errors.append(f"asset_inventory.csv: duplicate Asset ID {asset_id}")

    for line_number, row in enumerate(rows, start=2):
        asset_id = row.get("Asset ID", "").strip() or f"line {line_number}"
        missing = [field for field in INVENTORY_FIELDS if not (row.get(field) or "").strip()]
        if missing:
            errors.append(
                f"asset_inventory.csv:{asset_id}: missing mandatory fields: {', '.join(missing)}"
            )

        if (row.get("Data Classification") or "").strip() not in CLASSIFICATIONS:
            errors.append(
                f"asset_inventory.csv:{asset_id}: invalid Data Classification "
                f"{row.get('Data Classification')!r}"
            )
        if (row.get("Business Criticality") or "").strip() not in CRITICALITY:
            errors.append(
                f"asset_inventory.csv:{asset_id}: invalid Business Criticality "
                f"{row.get('Business Criticality')!r}"
            )
        for field in ("Confidentiality", "Integrity", "Availability"):
            if (row.get(field) or "").strip() not in CIA_RATINGS:
                errors.append(f"asset_inventory.csv:{asset_id}: invalid {field} {row.get(field)!r}")
        for field in ("Internet Facing", "Contains Personal Data"):
            if (row.get(field) or "").strip() not in YES_NO:
                errors.append(f"asset_inventory.csv:{asset_id}: invalid {field} {row.get(field)!r}")

        try:
            last_review = date.fromisoformat(row.get("Last Review Date", ""))
            next_review = date.fromisoformat(row.get("Next Review Date", ""))
            if last_review >= next_review:
                errors.append(
                    f"asset_inventory.csv:{asset_id}: Last Review Date must be "
                    "before Next Review Date"
                )
        except ValueError:
            errors.append(f"asset_inventory.csv:{asset_id}: review dates must use YYYY-MM-DD")

        if not (row.get("Asset Owner") or "").strip():
            errors.append(f"asset_inventory.csv:{asset_id}: missing asset owner")
        if not (row.get("Asset Custodian") or "").strip():
            errors.append(f"asset_inventory.csv:{asset_id}: missing asset custodian")

    return errors


def validate_ownership_matrix(
    rows: list[dict[str, str]], inventory_rows: list[dict[str, str]]
) -> list[str]:
    """Validate ownership fields and references to inventory assets."""
    errors: list[str] = []
    inventory = {
        row.get("Asset ID", "").strip(): row
        for row in inventory_rows
        if row.get("Asset ID", "").strip()
    }
    matrix_ids = Counter(row.get("Asset ID", "").strip() for row in rows)

    for asset_id, count in matrix_ids.items():
        if not asset_id:
            errors.append("asset_ownership_matrix.csv: missing Asset ID")
        elif asset_id not in inventory:
            errors.append(
                f"asset_ownership_matrix.csv: Asset ID {asset_id} does not exist in the inventory"
            )
        elif count > 1:
            errors.append(f"asset_ownership_matrix.csv: duplicate Asset ID {asset_id}")

    for line_number, row in enumerate(rows, start=2):
        asset_id = row.get("Asset ID", "").strip() or f"line {line_number}"
        missing = [field for field in OWNERSHIP_FIELDS if not (row.get(field) or "").strip()]
        if missing:
            errors.append(
                f"asset_ownership_matrix.csv:{asset_id}: missing mandatory fields: "
                f"{', '.join(missing)}"
            )

        inventory_row = inventory.get(row.get("Asset ID", "").strip())
        if not inventory_row:
            continue
        comparisons = (
            ("Asset Name", "Asset Name"),
            ("Business Owner", "Asset Owner"),
            ("Technical Custodian", "Asset Custodian"),
            ("Department", "Department"),
        )
        for matrix_field, inventory_field in comparisons:
            if (row.get(matrix_field) or "").strip() != (
                inventory_row.get(inventory_field) or ""
            ).strip():
                errors.append(
                    f"asset_ownership_matrix.csv:{asset_id}: {matrix_field} does "
                    f"not match inventory {inventory_field}"
                )

    return errors


def validate_assets(
    inventory_path: Path = DEFAULT_ASSET_INVENTORY,
    ownership_path: Path = DEFAULT_OWNERSHIP_MATRIX,
) -> tuple[list[str], int, int]:
    """Return critical errors and record counts for both Phase 3 CSV files."""
    inventory_rows, inventory_errors = load_csv(inventory_path, INVENTORY_FIELDS)
    ownership_rows, ownership_errors = load_csv(ownership_path, OWNERSHIP_FIELDS)
    errors = inventory_errors + ownership_errors
    errors.extend(validate_inventory(inventory_rows))
    errors.extend(validate_ownership_matrix(ownership_rows, inventory_rows))
    return errors, len(inventory_rows), len(ownership_rows)


def main(argv: list[str] | None = None) -> int:
    """Print a concise validation report and exit non-zero for errors."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--inventory",
        type=Path,
        default=DEFAULT_ASSET_INVENTORY,
        help="Path to asset_inventory.csv",
    )
    parser.add_argument(
        "--ownership-matrix",
        type=Path,
        default=DEFAULT_OWNERSHIP_MATRIX,
        help="Path to asset_ownership_matrix.csv",
    )
    args = parser.parse_args(argv)

    errors, inventory_count, ownership_count = validate_assets(
        args.inventory, args.ownership_matrix
    )
    print("Asset Management Validation Report")
    print(f"- Inventory records: {inventory_count}")
    print(f"- Ownership records: {ownership_count}")
    if errors:
        print(f"- Status: FAILED ({len(errors)} critical error(s))")
        for error in errors:
            print(f"  ERROR: {error}")
        return 1

    print("- Status: PASSED")
    print("- Duplicate IDs: none")
    print("- Missing required fields: none")
    print("- Invalid classifications or ratings: none")
    print("- Invalid ownership references: none")
    return 0


if __name__ == "__main__":
    sys.exit(main())
