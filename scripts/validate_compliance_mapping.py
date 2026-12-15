"""Validate Phase 6 NIST CSF and Indian regulatory mapping datasets."""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CURRENT_PATH = PROJECT_ROOT / "compliance" / "nist_csf" / "nist_current_profile.csv"
TARGET_PATH = PROJECT_ROOT / "compliance" / "nist_csf" / "nist_target_profile.csv"
ISO_MAP_PATH = PROJECT_ROOT / "compliance" / "nist_csf" / "nist_iso27001_mapping.csv"
OBLIGATION_PATH = (
    PROJECT_ROOT / "compliance" / "india_regulatory" / "regulatory_obligation_register.csv"
)
TRACE_PATH = PROJECT_ROOT / "compliance" / "india_regulatory" / "regulatory_traceability.csv"
RISK_PATH = PROJECT_ROOT / "risk_management" / "risk_register.csv"
ASSET_PATH = PROJECT_ROOT / "asset_management" / "asset_inventory.csv"
ISO_CONTROL_PATH = PROJECT_ROOT / "compliance" / "iso27001" / "annex_a_control_register.csv"
EVIDENCE_PATH = PROJECT_ROOT / "compliance" / "iso27001" / "isms_evidence_register.csv"

CURRENT_FIELDS = (
    "Function",
    "Category ID",
    "Category Name",
    "Subcategory ID",
    "Subcategory Name",
    "Current Organizational Practice",
    "Existing Documentation",
    "Related Risk IDs",
    "Related Asset IDs",
    "Current Implementation Status",
    "Evidence Required",
    "Identified Gap",
    "Assessment Notes",
)
TARGET_FIELDS = (
    "Function",
    "Category ID",
    "Category Name",
    "Subcategory ID",
    "Subcategory Name",
    "Target Organizational Practice",
    "Desired Implementation Status",
    "Required Security Controls",
    "Related Risk IDs",
    "Responsible Role",
    "Priority",
    "Target Completion Date",
    "Success Criteria",
)
ISO_MAP_FIELDS = (
    "NIST Function",
    "NIST Category ID",
    "NIST Category Name",
    "NIST Subcategory ID",
    "NIST Subcategory Name",
    "ISO Clause Reference",
    "ISO Annex A Control ID",
    "ISO Control Name",
    "Mapping Explanation",
    "Related Risk IDs",
)
OBLIGATION_FIELDS = (
    "Obligation ID",
    "Regulation Name",
    "Legal Reference",
    "Requirement Name",
    "Requirement Summary",
    "Applicability to Organization",
    "Applicability Justification",
    "Legal Status",
    "Effective Date",
    "Compliance Activity",
    "Responsible Role",
    "Related Asset IDs",
    "Related Risk IDs",
    "Related ISO Controls",
    "Required Evidence",
    "Assessment Status",
    "Identified Gap",
    "Recommended Action",
    "Official Source URL",
    "Last Verified Date",
)
TRACE_FIELDS = (
    "Obligation ID",
    "Regulation",
    "Legal Reference",
    "Requirement",
    "Related Risk ID",
    "Related Asset ID",
    "Related ISO Annex A Control ID",
    "Related NIST CSF Category",
    "Related Security Policy",
    "Evidence Reference",
    "Responsible Role",
    "Assessment Status",
)

CURRENT_STATUSES = {
    "Not Implemented",
    "Partially Implemented",
    "Implemented",
    "Not Assessed",
}
TARGET_STATUSES = {"Not Implemented", "Partially Implemented", "Implemented", "Not Assessed"}
ASSESSMENT_STATUSES = {
    "Not Assessed",
    "Not Implemented",
    "Partially Implemented",
    "Implemented",
    "Not Applicable",
}
LEGAL_STATUSES = {
    "In Force",
    "Not Yet In Force",
    "Partially Commenced",
    "Conditional",
    "Guidance / Recommendation",
    "Applicability Undetermined",
}
FUNCTIONS = {"Govern", "Identify", "Protect", "Detect", "Respond", "Recover"}


def load_csv(
    path: Path, expected_fields: tuple[str, ...] | None = None
) -> tuple[list[dict[str, str]], list[str]]:
    """Load a CSV and report header or row-shape errors."""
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
    """Split semicolon-delimited references."""
    return {item.strip() for item in value.split(";") if item.strip()}


def ids_from_rows(rows: list[dict[str, str]], field: str) -> set[str]:
    return {row.get(field, "").strip() for row in rows if row.get(field, "").strip()}


def validate_profile(current: list[dict[str, str]], target: list[dict[str, str]]) -> list[str]:
    """Validate NIST profile statuses, uniqueness, functions, and parity."""
    errors: list[str] = []
    current_ids = [row.get("Subcategory ID", "").strip() for row in current]
    target_ids = [row.get("Subcategory ID", "").strip() for row in target]
    for label, values in (("Current Profile", current_ids), ("Target Profile", target_ids)):
        counts = Counter(values)
        for sub_id, count in counts.items():
            if not sub_id:
                errors.append(f"{label}: missing Subcategory ID")
            elif count > 1:
                errors.append(f"{label}: duplicate Subcategory ID {sub_id}")

    if set(current_ids) != set(target_ids):
        errors.append("Current Profile and Target Profile Subcategory IDs do not match")
    if {row.get("Function", "") for row in current} != FUNCTIONS:
        errors.append("Current Profile does not cover all six CSF functions")
    if {row.get("Function", "") for row in target} != FUNCTIONS:
        errors.append("Target Profile does not cover all six CSF functions")

    target_by_id = {row.get("Subcategory ID", ""): row for row in target}
    required_current = {
        "Function",
        "Category ID",
        "Category Name",
        "Subcategory ID",
        "Subcategory Name",
        "Current Organizational Practice",
        "Evidence Required",
        "Identified Gap",
        "Assessment Notes",
    }
    for row in current:
        sub_id = row.get("Subcategory ID", "").strip() or "UNKNOWN"
        for field in sorted(required_current):
            if not row.get(field, "").strip():
                errors.append(f"Current Profile {sub_id}: missing {field}")
        status = row.get("Current Implementation Status", "").strip()
        if status not in CURRENT_STATUSES:
            errors.append(f"Current Profile {sub_id}: invalid status {status!r}")
        target_row = target_by_id.get(sub_id)
        if not target_row:
            continue
        for field in ("Function", "Category ID", "Category Name", "Subcategory Name"):
            if row.get(field, "") != target_row.get(field, ""):
                errors.append(f"{sub_id}: Current/Target {field} mismatch")

    for row in target:
        sub_id = row.get("Subcategory ID", "").strip() or "UNKNOWN"
        for field in TARGET_FIELDS:
            if not row.get(field, "").strip():
                errors.append(f"Target Profile {sub_id}: missing {field}")
        if row.get("Desired Implementation Status", "") not in TARGET_STATUSES:
            errors.append(
                f"Target Profile {sub_id}: invalid desired implementation status "
                f"{row.get('Desired Implementation Status')!r}"
            )
    return errors


def validate_references(
    rows: list[dict[str, str]],
    risk_field: str,
    asset_field: str,
    risk_ids: set[str],
    asset_ids: set[str],
    row_id_field: str,
) -> list[str]:
    """Validate semicolon-delimited risk and asset references."""
    errors = []
    for row in rows:
        row_id = row.get(row_id_field, "").strip() or "UNKNOWN"
        for risk_id in split_references(row.get(risk_field, "")):
            if risk_id not in risk_ids:
                errors.append(f"{row_id}: unknown Risk ID {risk_id}")
        for asset_id in split_references(row.get(asset_field, "")):
            if asset_id not in asset_ids:
                errors.append(f"{row_id}: unknown Asset ID {asset_id}")
    return errors


def validate_obligations(
    rows: list[dict[str, str]],
    risk_ids: set[str],
    asset_ids: set[str],
    control_ids: set[str],
) -> list[str]:
    """Validate regulatory IDs, legal statuses, applicability, and references."""
    errors: list[str] = []
    counts = Counter(row.get("Obligation ID", "").strip() for row in rows)
    for obligation_id, count in counts.items():
        if not obligation_id:
            errors.append("Obligation register: missing Obligation ID")
        elif count > 1:
            errors.append(f"Obligation register: duplicate Obligation ID {obligation_id}")

    for row in rows:
        obligation_id = row.get("Obligation ID", "").strip() or "UNKNOWN"
        for field in OBLIGATION_FIELDS:
            if field in {"Related Asset IDs", "Related Risk IDs"}:
                continue
            if not row.get(field, "").strip():
                errors.append(f"{obligation_id}: missing mandatory field {field}")
        legal_status = row.get("Legal Status", "").strip()
        if legal_status not in LEGAL_STATUSES:
            errors.append(f"{obligation_id}: invalid Legal Status {legal_status!r}")
        assessment_status = row.get("Assessment Status", "").strip()
        if assessment_status not in ASSESSMENT_STATUSES:
            errors.append(f"{obligation_id}: invalid Assessment Status {assessment_status!r}")
        if not row.get("Applicability Justification", "").strip():
            errors.append(f"{obligation_id}: missing applicability justification")
        source = row.get("Official Source URL", "").strip()
        if not source.lower().startswith(
            (
                "https://www.cert-in.org.in/",
                "https://www.meity.gov.in/",
                "https://www.indiacode.nic.in/",
            )
        ):
            errors.append(f"{obligation_id}: missing official source URL")
        for risk_id in split_references(row.get("Related Risk IDs", "")):
            if risk_id not in risk_ids:
                errors.append(f"{obligation_id}: unknown Risk ID {risk_id}")
        for asset_id in split_references(row.get("Related Asset IDs", "")):
            if asset_id not in asset_ids:
                errors.append(f"{obligation_id}: unknown Asset ID {asset_id}")
        for control_id in split_references(row.get("Related ISO Controls", "")):
            if control_id not in control_ids:
                errors.append(f"{obligation_id}: unknown ISO Control {control_id}")
    return errors


def validate_iso_mapping(
    rows: list[dict[str, str]],
    current_ids: set[str],
    risk_ids: set[str],
    control_rows: list[dict[str, str]],
) -> list[str]:
    """Validate NIST-to-ISO mapping references and official control names."""
    errors: list[str] = []
    controls = {
        row.get("Control ID", ""): row.get("Official Control Name", "") for row in control_rows
    }
    counts = Counter(row.get("NIST Subcategory ID", "").strip() for row in rows)
    for sub_id, count in counts.items():
        if not sub_id:
            errors.append("NIST-to-ISO mapping: missing NIST Subcategory ID")
        elif count > 1:
            errors.append(f"NIST-to-ISO mapping: duplicate Subcategory ID {sub_id}")
        if sub_id and sub_id not in current_ids:
            errors.append(f"NIST-to-ISO mapping: {sub_id} is not in Current Profile")
    if set(counts) != current_ids:
        errors.append("NIST-to-ISO mapping does not cover the Current Profile")
    for row in rows:
        sub_id = row.get("NIST Subcategory ID", "").strip() or "UNKNOWN"
        control_id = row.get("ISO Annex A Control ID", "").strip()
        if control_id not in controls:
            errors.append(f"{sub_id}: unknown ISO Control {control_id!r}")
        elif row.get("ISO Control Name", "").strip() != controls[control_id]:
            errors.append(f"{sub_id}: ISO Control Name does not match Phase 5")
        for risk_id in split_references(row.get("Related Risk IDs", "")):
            if risk_id not in risk_ids:
                errors.append(f"{sub_id}: unknown Risk ID {risk_id}")
        if not row.get("Mapping Explanation", "").strip():
            errors.append(f"{sub_id}: missing Mapping Explanation")
    return errors


def validate_traceability(
    rows: list[dict[str, str]],
    obligation_rows: list[dict[str, str]],
    risk_ids: set[str],
    asset_ids: set[str],
    control_ids: set[str],
    evidence_ids: set[str],
) -> list[str]:
    """Validate regulatory traceability against Phase 3-5 records."""
    errors: list[str] = []
    obligations = {row.get("Obligation ID", ""): row for row in obligation_rows}
    for row in rows:
        obligation_id = row.get("Obligation ID", "").strip()
        if obligation_id not in obligations:
            errors.append(f"Traceability: unknown Obligation ID {obligation_id!r}")
            continue
        source = obligations[obligation_id]
        for field in TRACE_FIELDS:
            if field in {"Related Risk ID", "Related Asset ID"}:
                continue
            if not row.get(field, "").strip():
                errors.append(f"{obligation_id}: missing {field}")
        if row.get("Regulation", "") != source.get("Regulation Name", ""):
            errors.append(f"{obligation_id}: regulation differs from obligation register")
        for risk_id in split_references(row.get("Related Risk ID", "")):
            if risk_id not in risk_ids:
                errors.append(f"{obligation_id}: unknown Risk ID {risk_id}")
        for asset_id in split_references(row.get("Related Asset ID", "")):
            if asset_id not in asset_ids:
                errors.append(f"{obligation_id}: unknown Asset ID {asset_id}")
        for control_id in split_references(row.get("Related ISO Annex A Control ID", "")):
            if control_id not in control_ids:
                errors.append(f"{obligation_id}: unknown ISO Control {control_id}")
        for evidence_id in split_references(row.get("Evidence Reference", "")):
            if evidence_id not in evidence_ids:
                errors.append(f"{obligation_id}: unknown Evidence Reference {evidence_id}")
    if set(obligations) != {row.get("Obligation ID", "") for row in rows}:
        errors.append("Regulatory traceability does not cover every obligation")
    return errors


def validate_project(
    current_path: Path = CURRENT_PATH,
    target_path: Path = TARGET_PATH,
    iso_map_path: Path = ISO_MAP_PATH,
    obligation_path: Path = OBLIGATION_PATH,
    trace_path: Path = TRACE_PATH,
    risk_path: Path = RISK_PATH,
    asset_path: Path = ASSET_PATH,
    iso_control_path: Path = ISO_CONTROL_PATH,
    evidence_path: Path = EVIDENCE_PATH,
) -> tuple[list[str], dict[str, int]]:
    """Validate all Phase 6 mapping inputs and return errors and counts."""
    loaded = {
        "current": load_csv(current_path, CURRENT_FIELDS),
        "target": load_csv(target_path, TARGET_FIELDS),
        "mapping": load_csv(iso_map_path, ISO_MAP_FIELDS),
        "obligations": load_csv(obligation_path, OBLIGATION_FIELDS),
        "trace": load_csv(trace_path, TRACE_FIELDS),
        "risks": load_csv(risk_path),
        "assets": load_csv(asset_path),
        "controls": load_csv(iso_control_path),
        "evidence": load_csv(evidence_path),
    }
    errors = [error for _, source_errors in loaded.values() for error in source_errors]
    metrics = {
        "current": len(loaded["current"][0]),
        "target": len(loaded["target"][0]),
        "mapping": len(loaded["mapping"][0]),
        "obligations": len(loaded["obligations"][0]),
        "trace": len(loaded["trace"][0]),
    }
    if errors:
        return errors, metrics

    current = loaded["current"][0]
    target = loaded["target"][0]
    mapping = loaded["mapping"][0]
    obligations = loaded["obligations"][0]
    trace = loaded["trace"][0]
    risks = loaded["risks"][0]
    assets = loaded["assets"][0]
    controls = loaded["controls"][0]
    evidence = loaded["evidence"][0]
    risk_ids = ids_from_rows(risks, "Risk ID")
    asset_ids = ids_from_rows(assets, "Asset ID")
    control_ids = ids_from_rows(controls, "Control ID")
    evidence_ids = ids_from_rows(evidence, "Evidence ID")
    errors.extend(validate_profile(current, target))
    errors.extend(
        validate_references(
            current, "Related Risk IDs", "Related Asset IDs", risk_ids, asset_ids, "Subcategory ID"
        )
    )
    errors.extend(
        validate_references(
            target, "Related Risk IDs", "Related Asset IDs", risk_ids, asset_ids, "Subcategory ID"
        )
    )
    errors.extend(validate_obligations(obligations, risk_ids, asset_ids, control_ids))
    errors.extend(
        validate_iso_mapping(mapping, ids_from_rows(current, "Subcategory ID"), risk_ids, controls)
    )
    errors.extend(
        validate_traceability(trace, obligations, risk_ids, asset_ids, control_ids, evidence_ids)
    )
    return errors, metrics


def main(argv: list[str] | None = None) -> int:
    """Run all Phase 6 validations and print a readable report."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--current", type=Path, default=CURRENT_PATH)
    parser.add_argument("--target", type=Path, default=TARGET_PATH)
    parser.add_argument("--iso-map", type=Path, default=ISO_MAP_PATH)
    parser.add_argument("--obligations", type=Path, default=OBLIGATION_PATH)
    parser.add_argument("--traceability", type=Path, default=TRACE_PATH)
    args = parser.parse_args(argv)
    errors, metrics = validate_project(
        args.current,
        args.target,
        args.iso_map,
        args.obligations,
        args.traceability,
    )
    print("Compliance Mapping Validation Report")
    print(f"- Current Profile outcomes: {metrics['current']}")
    print(f"- Target Profile outcomes: {metrics['target']}")
    print(f"- NIST-to-ISO mappings: {metrics['mapping']}")
    print(f"- Regulatory obligations: {metrics['obligations']}")
    print(f"- Regulatory traceability rows: {metrics['trace']}")
    if errors:
        print(f"- Status: FAILED ({len(errors)} critical error(s))")
        for error in errors:
            print(f"  ERROR: {error}")
        return 1
    print("- Status: PASSED")
    print("- Profile parity, official URLs, and Phase 3-5 references: valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
