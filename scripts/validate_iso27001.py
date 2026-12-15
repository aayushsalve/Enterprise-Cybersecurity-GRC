"""Validate ISO/IEC 27001:2022 Annex A and traceability data."""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONTROL_REGISTER = PROJECT_ROOT / "compliance" / "iso27001" / "annex_a_control_register.csv"
DEFAULT_RISK_REGISTER = PROJECT_ROOT / "risk_management" / "risk_register.csv"
DEFAULT_ASSET_INVENTORY = PROJECT_ROOT / "asset_management" / "asset_inventory.csv"
DEFAULT_EVIDENCE_REGISTER = PROJECT_ROOT / "compliance" / "iso27001" / "isms_evidence_register.csv"
DEFAULT_TRACEABILITY = PROJECT_ROOT / "compliance" / "iso27001" / "risk_control_traceability.csv"

CONTROL_FIELDS = (
    "Control ID",
    "Official Control Name",
    "Control Category",
    "Control Objective",
    "Applicability",
    "Applicability Justification",
    "Related Risk IDs",
    "Related Asset IDs",
    "Existing Documentation",
    "Implementation Status",
    "Evidence Required",
    "Control Owner",
    "Gap Description",
    "Recommended Action",
)
MANDATORY_CONTROL_FIELDS = (
    "Control ID",
    "Official Control Name",
    "Control Category",
    "Control Objective",
    "Applicability",
    "Applicability Justification",
    "Implementation Status",
    "Evidence Required",
    "Control Owner",
    "Recommended Action",
)
TRACEABILITY_FIELDS = (
    "Risk ID",
    "Risk Description",
    "Related Asset ID",
    "Annex A Control ID",
    "Control Name",
    "Treatment Action",
    "Control Owner",
    "Evidence Reference",
    "Treatment Status",
)
EVIDENCE_STATUSES = {"Not Collected", "Pending Review", "Verified", "Rejected"}
IMPLEMENTATION_STATUSES = {
    "Not Implemented",
    "Partially Implemented",
    "Implemented",
    "Not Assessed",
}
APPLICABILITY_VALUES = {"Applicable", "Not Applicable"}
CATEGORY_DISTRIBUTION = {
    "Organizational Controls": 37,
    "People Controls": 8,
    "Physical Controls": 14,
    "Technological Controls": 34,
}


def load_csv(
    path: Path, expected_fields: tuple[str, ...] | None = None
) -> tuple[list[dict[str, str]], list[str]]:
    """Read a CSV and report structural failures without silently accepting data."""
    if not path.is_file():
        return [], [f"{path}: file does not exist"]
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            fields = reader.fieldnames or []
            if expected_fields is not None and fields != list(expected_fields):
                return [], [
                    (
                        f"{path.name}: invalid header; expected {list(expected_fields)!r}, "
                        f"received {fields!r}"
                    )
                ]
            rows = list(reader)
    except (OSError, csv.Error) as exc:
        return [], [f"{path.name}: unable to read CSV: {exc}"]

    errors = []
    for line_number, row in enumerate(rows, start=2):
        if None in row:
            errors.append(f"{path.name}:{line_number}: row has extra fields")
        if any(value is None for value in row.values()):
            errors.append(f"{path.name}:{line_number}: row has missing fields")
    return rows, errors


def split_references(value: str) -> set[str]:
    """Split semicolon-delimited record references."""
    return {item.strip() for item in value.split(";") if item.strip()}


def load_control_register(path: Path = DEFAULT_CONTROL_REGISTER) -> list[dict[str, str]]:
    """Load a structurally valid Annex A control register."""
    rows, errors = load_csv(path, CONTROL_FIELDS)
    if errors:
        raise ValueError("; ".join(errors))
    return rows


def validate_control_register(
    rows: list[dict[str, str]],
    valid_risk_ids: set[str] | None = None,
    valid_asset_ids: set[str] | None = None,
) -> list[str]:
    """Validate count, uniqueness, mandatory values, and controlled values."""
    errors: list[str] = []
    if len(rows) != 93:
        errors.append(f"Annex A register contains {len(rows)} controls; expected 93")

    counts = Counter(row.get("Control ID", "").strip() for row in rows)
    for control_id, count in counts.items():
        if not control_id:
            errors.append("Annex A register contains a missing Control ID")
        elif count > 1:
            errors.append(f"Duplicate Control ID {control_id}")

    categories = Counter(row.get("Control Category", "").strip() for row in rows)
    for category, expected in CATEGORY_DISTRIBUTION.items():
        actual = categories.get(category, 0)
        if actual != expected:
            errors.append(f"Category {category!r} has {actual} controls; expected {expected}")
    unknown_categories = set(categories) - set(CATEGORY_DISTRIBUTION)
    for category in sorted(unknown_categories):
        errors.append(f"Unknown Control Category {category!r}")

    for line_number, row in enumerate(rows, start=2):
        control_id = row.get("Control ID", "").strip() or f"line {line_number}"
        missing = [
            field for field in MANDATORY_CONTROL_FIELDS if not (row.get(field) or "").strip()
        ]
        if missing:
            errors.append(f"{control_id}: missing mandatory field(s): {', '.join(missing)}")

        status = (row.get("Implementation Status") or "").strip()
        if status not in IMPLEMENTATION_STATUSES:
            errors.append(f"{control_id}: invalid implementation status {status!r}")

        applicability = (row.get("Applicability") or "").strip()
        if applicability not in APPLICABILITY_VALUES:
            errors.append(f"{control_id}: invalid applicability {applicability!r}")
        if (
            applicability == "Not Applicable"
            and not (row.get("Applicability Justification") or "").strip()
        ):
            errors.append(f"{control_id}: non-applicable control has no justification")

        if not (row.get("Control Owner") or "").strip():
            errors.append(f"{control_id}: missing Control Owner")

        if valid_risk_ids is not None:
            for risk_id in split_references(row.get("Related Risk IDs", "")):
                if risk_id not in valid_risk_ids:
                    errors.append(f"{control_id}: unknown Risk ID {risk_id}")
        if valid_asset_ids is not None:
            for asset_id in split_references(row.get("Related Asset IDs", "")):
                if asset_id not in valid_asset_ids:
                    errors.append(f"{control_id}: unknown Asset ID {asset_id}")

        if status == "Implemented":
            docs = (row.get("Existing Documentation") or "").strip()
            evidence = (row.get("Evidence Required") or "").strip()
            if not docs or not evidence:
                errors.append(
                    f"{control_id}: Implemented status requires supporting documentation "
                    "and evidence definition"
                )

    return errors


def validate_evidence_register(rows: list[dict[str, str]], control_ids: set[str]) -> list[str]:
    """Validate evidence status, control references, and required identity fields."""
    errors: list[str] = []
    evidence_ids = Counter()
    for line_number, row in enumerate(rows, start=2):
        evidence_id = row.get("Evidence ID", "").strip() or f"line {line_number}"
        evidence_ids[evidence_id] += 1
        if not row.get("Evidence Name", "").strip():
            errors.append(f"{evidence_id}: missing Evidence Name")
        if not row.get("Evidence Owner", "").strip():
            errors.append(f"{evidence_id}: missing Evidence Owner")
        status = row.get("Evidence Status", "").strip()
        if status not in EVIDENCE_STATUSES:
            errors.append(f"{evidence_id}: invalid Evidence Status {status!r}")
        for control_id in split_references(
            (row.get("Related Annex A Control") or "").replace("A.", "A.")
        ):
            if control_id not in control_ids:
                errors.append(f"{evidence_id}: unknown Annex A Control {control_id}")
    for evidence_id, count in evidence_ids.items():
        if count > 1:
            errors.append(f"Duplicate Evidence ID {evidence_id}")
    return errors


def validate_traceability(
    rows: list[dict[str, str]],
    control_ids: set[str],
    risk_rows: list[dict[str, str]],
    valid_asset_ids: set[str],
    evidence_ids: set[str],
) -> list[str]:
    """Validate risk, asset, control, and evidence references in traceability."""
    errors: list[str] = []
    risks = {row.get("Risk ID", "").strip(): row for row in risk_rows}
    for line_number, row in enumerate(rows, start=2):
        risk_id = row.get("Risk ID", "").strip()
        if risk_id not in risks:
            errors.append(f"traceability line {line_number}: unknown Risk ID {risk_id!r}")
            continue
        if (
            row.get("Risk Description", "").strip()
            != risks[risk_id].get("Risk Description", "").strip()
        ):
            errors.append(f"{risk_id}: risk description does not match source register")
        if row.get("Related Asset ID", "").strip() not in valid_asset_ids:
            errors.append(f"{risk_id}: unknown Asset ID {row.get('Related Asset ID')!r}")
        if (
            row.get("Related Asset ID", "").strip()
            != risks[risk_id].get("Related Asset ID", "").strip()
        ):
            errors.append(f"{risk_id}: asset reference differs from risk register")
        for control_id in split_references(row.get("Annex A Control ID", "")):
            if control_id not in control_ids:
                errors.append(f"{risk_id}: unknown Annex A Control {control_id}")
        for evidence_id in split_references(row.get("Evidence Reference", "")):
            if evidence_id not in evidence_ids:
                errors.append(f"{risk_id}: unknown Evidence Reference {evidence_id}")
        for field in TRACEABILITY_FIELDS:
            if not row.get(field, "").strip():
                errors.append(f"{risk_id}: missing mandatory field {field}")
    return errors


def ids_from_csv(path: Path, field: str) -> tuple[set[str], list[str]]:
    """Read a key column from a CSV."""
    rows, errors = load_csv(path)
    if errors:
        return set(), errors
    values = {row.get(field, "").strip() for row in rows if row.get(field, "").strip()}
    return values, []


def validate_project(
    control_path: Path = DEFAULT_CONTROL_REGISTER,
    risk_path: Path = DEFAULT_RISK_REGISTER,
    asset_path: Path = DEFAULT_ASSET_INVENTORY,
    evidence_path: Path = DEFAULT_EVIDENCE_REGISTER,
    traceability_path: Path = DEFAULT_TRACEABILITY,
) -> tuple[list[str], dict[str, int | dict[str, int]]]:
    """Validate the complete Phase 5 control data package."""
    controls, control_errors = load_csv(control_path, CONTROL_FIELDS)
    risks, risk_errors = load_csv(risk_path)
    assets, asset_errors = load_csv(asset_path)
    evidence, evidence_errors = load_csv(evidence_path)
    traceability, traceability_errors = load_csv(traceability_path, TRACEABILITY_FIELDS)
    errors = control_errors + risk_errors + asset_errors + evidence_errors + traceability_errors
    if any((control_errors, risk_errors, asset_errors, evidence_errors, traceability_errors)):
        return errors, {"controls": len(controls), "traceability": len(traceability)}

    risk_ids = {row.get("Risk ID", "").strip() for row in risks}
    asset_ids = {row.get("Asset ID", "").strip() for row in assets}
    control_ids = {row.get("Control ID", "").strip() for row in controls}
    evidence_ids = {row.get("Evidence ID", "").strip() for row in evidence}
    errors.extend(validate_control_register(controls, risk_ids, asset_ids))
    errors.extend(validate_evidence_register(evidence, control_ids))
    errors.extend(validate_traceability(traceability, control_ids, risks, asset_ids, evidence_ids))

    category_distribution = dict(Counter(row.get("Control Category", "") for row in controls))
    metrics: dict[str, int | dict[str, int]] = {
        "controls": len(controls),
        "traceability": len(traceability),
        "evidence": len(evidence),
        "categories": category_distribution,
    }
    return errors, metrics


def main(argv: list[str] | None = None) -> int:
    """Print a readable Phase 5 validation report."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--controls", type=Path, default=DEFAULT_CONTROL_REGISTER)
    parser.add_argument("--risks", type=Path, default=DEFAULT_RISK_REGISTER)
    parser.add_argument("--assets", type=Path, default=DEFAULT_ASSET_INVENTORY)
    parser.add_argument("--evidence", type=Path, default=DEFAULT_EVIDENCE_REGISTER)
    parser.add_argument("--traceability", type=Path, default=DEFAULT_TRACEABILITY)
    args = parser.parse_args(argv)

    errors, metrics = validate_project(
        args.controls, args.risks, args.assets, args.evidence, args.traceability
    )
    print("ISO/IEC 27001:2022 Validation Report")
    print(f"- Annex A controls: {metrics.get('controls', 0)}")
    if "categories" in metrics:
        for category, count in metrics["categories"].items():
            print(f"- {category}: {count}")
    print(f"- Evidence requirements: {metrics.get('evidence', 0)}")
    print(f"- Traceability records: {metrics.get('traceability', 0)}")
    if errors:
        print(f"- Status: FAILED ({len(errors)} critical error(s))")
        for error in errors:
            print(f"  ERROR: {error}")
        return 1
    print("- Status: PASSED")
    print("- Duplicate controls: none")
    print("- Invalid statuses, applicability, or references: none")
    return 0


if __name__ == "__main__":
    sys.exit(main())
