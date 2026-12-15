"""Schema, identifier, reference, status, and date validation."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

import pandas as pd

from dashboard.core.data_registry import SPECS


@dataclass
class ValidationIssue:
    dataset: str
    record_id: str
    field: str
    rule: str
    description: str
    severity: str
    correction: str

    def as_dict(self) -> dict[str, str]:
        return asdict(self)


ALLOWED_STATUSES = {
    "policies": ("Policy Status", {"Draft", "Under Review", "Approved", "Retired"}),
    "incidents": (
        "Incident_Status",
        {
            "Reported",
            "Under Triage",
            "Under Investigation",
            "Contained",
            "Eradicated",
            "Recovering",
            "Pending Review",
            "Closed",
            "False Positive",
        },
    ),
    "audit_checks": (
        "Assessment_Status",
        {"Not Assessed", "Conforming", "Nonconforming", "Partially Conforming", "Not Applicable"},
    ),
    "iso_controls": (
        "Implementation Status",
        {"Not Implemented", "Partially Implemented", "Implemented", "Not Assessed"},
    ),
    "regulations": (
        "Assessment Status",
        {
            "Not Assessed",
            "Not Implemented",
            "Partially Implemented",
            "Implemented",
            "Not Applicable",
        },
    ),
    "vendor_evidence": (
        "Verification_Status",
        {
            "Not Requested",
            "Requested",
            "Received",
            "Pending Verification",
            "Verified",
            "Rejected",
            "Expired",
        },
    ),
    "vendor_sla": ("SLA_Status", {"Met", "Breached", "Not Measured", "Not Applicable"}),
    "dr_tests": (
        "Test_Result",
        {"Not Conducted", "Passed", "Failed", "Partially Passed", "Cancelled"},
    ),
}


def validate_records(
    records: dict[str, pd.DataFrame | dict[str, Any]],
) -> list[ValidationIssue]:
    issues: list[ValidationIssue] = []
    for name, spec in SPECS.items():
        value = records.get(name)
        if value is None:
            issues.append(
                ValidationIssue(
                    name,
                    "",
                    "dataset",
                    "exists",
                    "Dataset is missing",
                    "error",
                    "Restore the source dataset or document the exception.",
                )
            )
            continue
        if isinstance(value, dict):
            continue
        missing = [c for c in spec.required_columns if c not in value.columns]
        for column in missing:
            issues.append(
                ValidationIssue(
                    name,
                    "",
                    column,
                    "required column",
                    "Required column is missing",
                    "error",
                    f"Add {column} to the source schema.",
                )
            )
        if missing:
            continue
        status_rule = ALLOWED_STATUSES.get(name)
        if status_rule:
            field, allowed = status_rule
            if field in value.columns:
                for status in value.loc[~value[field].isin(allowed), field].astype(str).unique():
                    if status:
                        issues.append(
                            ValidationIssue(
                                name,
                                "",
                                field,
                                "allowed status",
                                f"Unsupported status: {status}",
                                "error",
                                f"Use one of {sorted(allowed)}.",
                            )
                        )
        if spec.primary_key:
            duplicated = value[value[spec.primary_key].duplicated(keep=False)][spec.primary_key]
            for identifier in duplicated.unique():
                issues.append(
                    ValidationIssue(
                        name,
                        str(identifier),
                        spec.primary_key,
                        "unique identifier",
                        "Duplicate primary identifier",
                        "error",
                        "Assign one unique identifier to each source row.",
                    )
                )
            blank = value[spec.primary_key].astype(str).str.strip().eq("")
            for index in value.index[blank][:20]:
                issues.append(
                    ValidationIssue(
                        name,
                        str(index + 2),
                        spec.primary_key,
                        "required value",
                        "Primary identifier is blank",
                        "error",
                        "Populate the primary identifier.",
                    )
                )
        for foreign, target_name, target_key in spec.foreign_keys:
            if target_name not in records or not isinstance(records[target_name], pd.DataFrame):
                continue
            target = records[target_name]
            if foreign not in value.columns or target_key not in target.columns:
                continue
            allowed = set(target[target_key].astype(str))
            for identifier in value.loc[
                value[foreign].astype(str).ne("") & ~value[foreign].astype(str).isin(allowed),
                foreign,
            ].unique()[:20]:
                issues.append(
                    ValidationIssue(
                        name,
                        str(identifier),
                        foreign,
                        "foreign key",
                        f"Reference not found in {target_name}",
                        "error",
                        f"Use a valid {target_key} from {target_name}.",
                    )
                )
        for column in value.columns:
            if "Date" in column:
                invalid = pd.to_datetime(value[column], errors="coerce", utc=True).isna() & value[
                    column
                ].astype(str).ne("")
                for idx in value.index[invalid][:20]:
                    issues.append(
                        ValidationIssue(
                            name,
                            str(value.loc[idx, spec.primary_key])
                            if spec.primary_key
                            else str(idx + 2),
                            column,
                            "date format",
                            "Date cannot be parsed",
                            "error",
                            "Use an ISO 8601 date or timestamp.",
                        )
                    )
        if name == "risks":
            inherent = pd.to_numeric(value["Inherent Likelihood"], errors="coerce") * pd.to_numeric(
                value["Inherent Impact"], errors="coerce"
            )
            residual = pd.to_numeric(value["Residual Likelihood"], errors="coerce") * pd.to_numeric(
                value["Residual Impact"], errors="coerce"
            )
            bad_inherent = pd.to_numeric(value["Inherent Risk Score"], errors="coerce").ne(inherent)
            bad_residual = pd.to_numeric(value["Residual Risk Score"], errors="coerce").ne(residual)
            for index in value.index[bad_inherent | bad_residual][:20]:
                issues.append(
                    ValidationIssue(
                        name,
                        str(value.loc[index, "Risk ID"]),
                        "Risk Score",
                        "risk calculation",
                        "Likelihood x Impact does not match the stored score",
                        "error",
                        "Recalculate the score and preserve independent residual justification.",
                    )
                )
    return issues


def validation_summary(issues: list[ValidationIssue]) -> dict[str, int]:
    return {
        "errors": sum(issue.severity == "error" for issue in issues),
        "warnings": sum(issue.severity == "warning" for issue in issues),
        "issues": len(issues),
    }
