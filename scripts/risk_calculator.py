"""Calculate and classify cybersecurity risk scores from values or CSV records."""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path
from typing import Any

REQUIRED_CSV_FIELDS = (
    "Risk ID",
    "Inherent Likelihood",
    "Inherent Impact",
    "Residual Likelihood",
    "Residual Impact",
)
CALCULATED_FIELDS = (
    "Inherent Risk Score",
    "Inherent Risk Level",
    "Residual Risk Score",
    "Residual Risk Level",
)


class RiskInputError(ValueError):
    """Raised when a likelihood, impact, or CSV record is invalid."""


def validate_score_value(value: Any, field_name: str) -> int:
    """Return an integer score from 1 through 5 or raise a clear error."""
    if isinstance(value, bool):
        raise RiskInputError(f"{field_name} must be an integer from 1 to 5")
    try:
        score = int(str(value).strip())
    except (TypeError, ValueError) as exc:
        raise RiskInputError(f"{field_name} must be an integer from 1 to 5") from exc
    if str(value).strip() != str(score):
        raise RiskInputError(f"{field_name} must be an integer from 1 to 5")
    if score < 1 or score > 5:
        raise RiskInputError(f"{field_name} must be from 1 to 5; received {value!r}")
    return score


def calculate_risk_score(likelihood: Any, impact: Any) -> tuple[int, str]:
    """Calculate a score and classify it in the approved 5 by 5 model."""
    score = validate_score_value(likelihood, "Likelihood") * validate_score_value(impact, "Impact")
    if score <= 4:
        return score, "Low"
    if score <= 9:
        return score, "Medium"
    if score <= 16:
        return score, "High"
    return score, "Critical"


def determine_risk_level(score: Any) -> str:
    """Classify a validated score from 1 through 25."""
    try:
        numeric_score = int(score)
    except (TypeError, ValueError) as exc:
        raise RiskInputError(
            f"Risk score must be an integer from 1 to 25; received {score!r}"
        ) from exc
    if str(score).strip() != str(numeric_score) or numeric_score < 1 or numeric_score > 25:
        raise RiskInputError(f"Risk score must be an integer from 1 to 25; received {score!r}")
    if numeric_score <= 4:
        return "Low"
    if numeric_score <= 9:
        return "Medium"
    if numeric_score <= 16:
        return "High"
    return "Critical"


def calculate_inherent_risk(likelihood: Any, impact: Any) -> tuple[int, str]:
    """Calculate inherent risk using the likelihood and impact before existing controls."""
    return calculate_risk_score(likelihood, impact)


def calculate_residual_risk(likelihood: Any, impact: Any) -> tuple[int, str]:
    """Calculate residual risk using the post-existing-control likelihood and impact."""
    return calculate_risk_score(likelihood, impact)


def calculate_record(record: dict[str, str]) -> dict[str, str]:
    """Validate and enrich one CSV risk record with recalculated results."""
    missing = [field for field in REQUIRED_CSV_FIELDS if not str(record.get(field, "")).strip()]
    if missing:
        risk_id = str(record.get("Risk ID", "UNKNOWN")).strip() or "UNKNOWN"
        raise RiskInputError(f"{risk_id}: missing required field(s): {', '.join(missing)}")

    try:
        inherent_score, inherent_level = calculate_inherent_risk(
            record["Inherent Likelihood"], record["Inherent Impact"]
        )
        residual_score, residual_level = calculate_residual_risk(
            record["Residual Likelihood"], record["Residual Impact"]
        )
    except RiskInputError as exc:
        risk_id = str(record["Risk ID"]).strip()
        raise RiskInputError(f"{risk_id}: {exc}") from exc

    result = dict(record)
    result["Inherent Risk Score"] = str(inherent_score)
    result["Inherent Risk Level"] = inherent_level
    result["Residual Risk Score"] = str(residual_score)
    result["Residual Risk Level"] = residual_level
    return result


def load_and_calculate_csv(input_path: Path) -> tuple[list[dict[str, str]], list[str]]:
    """Load multiple risk records and return recalculated rows plus the union header."""
    if not input_path.is_file():
        raise RiskInputError(f"Input CSV does not exist: {input_path}")

    try:
        with input_path.open("r", encoding="utf-8-sig", newline="") as csv_file:
            reader = csv.DictReader(csv_file)
            fieldnames = reader.fieldnames or []
            missing_headers = [field for field in REQUIRED_CSV_FIELDS if field not in fieldnames]
            if missing_headers:
                raise RiskInputError(
                    f"Input CSV is missing required header(s): {', '.join(missing_headers)}"
                )
            rows = list(reader)
    except csv.Error as exc:
        raise RiskInputError(f"Unable to parse CSV {input_path}: {exc}") from exc

    calculated_rows = []
    for line_number, row in enumerate(rows, start=2):
        if None in row:
            raise RiskInputError(f"CSV line {line_number} has extra fields")
        if any(value is None for value in row.values()):
            raise RiskInputError(f"CSV line {line_number} has missing fields")
        calculated_rows.append(calculate_record(row))

    output_fields = list(fieldnames)
    for field in CALCULATED_FIELDS:
        if field not in output_fields:
            output_fields.append(field)
    return calculated_rows, output_fields


def export_results(records: list[dict[str, str]], output_path: Path, fieldnames: list[str]) -> None:
    """Write calculated risk records to a CSV file."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with output_path.open("w", encoding="utf-8", newline="") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=fieldnames, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(records)
    except OSError as exc:
        raise RiskInputError(f"Unable to write output CSV {output_path}: {exc}") from exc


def build_parser() -> argparse.ArgumentParser:
    """Create the command-line parser."""
    parser = argparse.ArgumentParser(
        description="Calculate inherent and residual cybersecurity risks."
    )
    parser.add_argument("--likelihood", type=int, help="Direct likelihood value from 1 to 5")
    parser.add_argument("--impact", type=int, help="Direct impact value from 1 to 5")
    parser.add_argument("--input", type=Path, help="Input risk records CSV")
    parser.add_argument("--output", type=Path, help="Output path for calculated CSV records")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run direct-value or batch CSV risk calculation."""
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.input:
            if args.likelihood is not None or args.impact is not None:
                raise RiskInputError("--input cannot be combined with --likelihood or --impact")
            if args.output is None:
                raise RiskInputError("--output is required when --input is used")
            records, fields = load_and_calculate_csv(args.input)
            export_results(records, args.output, fields)
            print(f"Processed {len(records)} risk record(s).")
            print(f"Calculated results exported to: {args.output}")
            return 0

        if args.output is not None:
            raise RiskInputError("--output requires --input")
        if args.likelihood is None or args.impact is None:
            raise RiskInputError(
                "Provide both --likelihood and --impact, or provide --input and --output"
            )
        inherent_score, inherent_level = calculate_inherent_risk(args.likelihood, args.impact)
        residual_score, residual_level = calculate_residual_risk(args.likelihood, args.impact)
        print(f"Likelihood: {args.likelihood}")
        print(f"Impact: {args.impact}")
        print(f"Inherent Risk Score: {inherent_score}")
        print(f"Inherent Risk Level: {inherent_level}")
        print(f"Residual Risk Score: {residual_score}")
        print(f"Residual Risk Level: {residual_level}")
        return 0
    except (RiskInputError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
