"""Validate Phase 8 internal audit registers and generate audit summary data."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from datetime import date
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
AUDIT_DIR = PROJECT_ROOT / "audit"

CHECK_FIELDS = (
    "Audit_Check_ID",
    "Audit_Area",
    "Framework",
    "Control_ID",
    "Audit_Question",
    "Expected_Evidence",
    "Assessment_Method",
    "Control_Owner",
    "Risk_ID",
    "Policy_ID",
    "Evidence_ID",
    "Assessment_Status",
    "Auditor_Remarks",
    "Finding_ID",
)
EVIDENCE_FIELDS = (
    "Evidence_ID",
    "Audit_Check_ID",
    "Evidence_Name",
    "Evidence_Description",
    "Evidence_Type",
    "Evidence_Owner",
    "Collection_Date",
    "Collection_Method",
    "Storage_Location",
    "SHA256_Hash",
    "Confidentiality_Level",
    "Verification_Status",
    "Verified_By",
    "Retention_Requirement",
    "Simulation_Flag",
    "Remarks",
)
FINDING_FIELDS = (
    "Finding_ID",
    "Audit_Check_ID",
    "Finding_Title",
    "Audit_Area",
    "Framework",
    "Control_ID",
    "Asset_ID",
    "Risk_ID",
    "Policy_ID",
    "Evidence_ID",
    "Audit_Criteria",
    "Observed_Condition",
    "Root_Cause",
    "Potential_Impact",
    "Finding_Classification",
    "Severity",
    "Recommendation",
    "Responsible_Owner",
    "Target_Closure_Date",
    "Finding_Status",
    "Simulation_Flag",
)
CAPA_FIELDS = (
    "CAPA_ID",
    "Finding_ID",
    "Root_Cause",
    "Immediate_Correction",
    "Corrective_Action",
    "Preventive_Action",
    "Action_Owner",
    "Priority",
    "Start_Date",
    "Target_Date",
    "Completion_Date",
    "Required_Resources",
    "Success_Criteria",
    "Verification_Evidence_ID",
    "Effectiveness_Review_Date",
    "Action_Status",
    "Closure_Approval_Status",
    "Remarks",
)
INDEPENDENCE_FIELDS = (
    "Declaration_ID",
    "Auditor_ID",
    "Auditor_Role",
    "Assigned_Audit_Area",
    "Conflict_of_Interest",
    "Independence_Status",
    "Mitigation_Required",
    "Review_Status",
    "Declaration_Date",
    "Remarks",
)

ASSESSMENT_STATUSES = {
    "Not Assessed",
    "Conforming",
    "Nonconforming",
    "Partially Conforming",
    "Not Applicable",
}
FINDING_CLASSES = {
    "Major Nonconformity",
    "Minor Nonconformity",
    "Observation",
    "Opportunity for Improvement",
}
SEVERITIES = {"Critical", "High", "Medium", "Low"}
FINDING_STATUSES = {
    "Open",
    "In Progress",
    "Pending Verification",
    "Closed",
    "Risk Accepted",
}
EVIDENCE_STATUSES = {"Not Collected", "Pending Review", "Verified", "Rejected"}
CAPA_STATUSES = {
    "Planned - Simulated",
    "In Progress",
    "Pending Verification",
    "Completed",
    "Cancelled",
}
CLOSURE_STATUSES = {"Not Submitted", "Pending Approval", "Approved", "Rejected"}

ISO_CLAUSES = {
    "4.1",
    "4.2",
    "4.3",
    "4.4",
    "5.1",
    "5.2",
    "5.3",
    "6.1.1",
    "6.1.2",
    "6.1.3",
    "6.2",
    "6.3",
    "7.1",
    "7.2",
    "7.3",
    "7.4",
    "7.5.1",
    "7.5.2",
    "7.5.3",
    "8.1",
    "8.2",
    "8.3",
    "9.1",
    "9.2.1",
    "9.2.2",
    "9.3.1",
    "9.3.2",
    "9.3.3",
    "10.1",
    "10.2",
}
CIS_IDS = {
    "1.1",
    "1.2",
    "2.1",
    "2.2",
    "4.1",
    "5.1",
    "6.1",
    "7.1",
    "8.1",
    "11.1",
    "13.1",
    "15.1",
    "17.1",
}
INTERNAL_IDS = {"RM-1", "RM-2", "AM-1", "AM-2", "TP-1", "IR-1", "BC-1", "IMP-1"}


def load_csv(
    path: Path, expected_fields: tuple[str, ...] | None = None
) -> tuple[list[dict[str, str]], list[str]]:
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


def parse_date(value: str) -> date:
    return date.fromisoformat(value.strip())


def split_references(value: str) -> set[str]:
    return {item.strip() for item in value.split(";") if item.strip()}


def validate_unique_ids(rows: list[dict[str, str]], field: str, label: str) -> list[str]:
    errors = []
    counts = Counter(row.get(field, "").strip() for row in rows)
    for identifier, count in counts.items():
        if not identifier:
            errors.append(f"{label}: missing {field}")
        elif count > 1:
            errors.append(f"{label}: duplicate {field} {identifier}")
    return errors


def validate_dates(rows: list[dict[str, str]], fields: tuple[str, ...], label: str) -> list[str]:
    errors = []
    for row in rows:
        identifier = next(
            (
                row.get(name, "").strip()
                for name in (
                    "Audit_Check_ID",
                    "Evidence_ID",
                    "Finding_ID",
                    "CAPA_ID",
                    "Declaration_ID",
                )
                if row.get(name, "").strip()
            ),
            "UNKNOWN",
        )
        for field in fields:
            value = row.get(field, "").strip()
            if not value:
                continue
            try:
                parse_date(value)
            except ValueError:
                errors.append(
                    f"{label} {identifier}: invalid {field} {value!r}; expected YYYY-MM-DD"
                )
    return errors


def validate_checklist(
    checks: list[dict[str, str]],
    risk_ids: set[str],
    policy_ids: set[str],
    evidence_ids: set[str],
    iso_control_ids: set[str],
    nist_subcategory_ids: set[str],
    obligation_ids: set[str],
) -> list[str]:
    errors = validate_unique_ids(checks, "Audit_Check_ID", "Checklist")
    for row in checks:
        check_id = row.get("Audit_Check_ID", "").strip() or "UNKNOWN"
        for field in (
            "Audit_Area",
            "Framework",
            "Control_ID",
            "Audit_Question",
            "Expected_Evidence",
            "Assessment_Method",
            "Control_Owner",
        ):
            if not row.get(field, "").strip():
                errors.append(f"{check_id}: missing {field}")
        status = row.get("Assessment_Status", "").strip()
        if status not in ASSESSMENT_STATUSES:
            errors.append(f"{check_id}: invalid Assessment_Status {status!r}")
        risk_id = row.get("Risk_ID", "").strip()
        if risk_id and risk_id not in risk_ids:
            errors.append(f"{check_id}: unknown Risk_ID {risk_id}")
        policy_id = row.get("Policy_ID", "").strip()
        if policy_id and policy_id not in policy_ids:
            errors.append(f"{check_id}: unknown Policy_ID {policy_id}")
        evidence_id = row.get("Evidence_ID", "").strip()
        if evidence_id and evidence_id not in evidence_ids:
            errors.append(f"{check_id}: unknown Evidence_ID {evidence_id}")

        framework = row.get("Framework", "")
        control_id = row.get("Control_ID", "").strip()
        if framework == "ISO/IEC 27001:2022 Annex A" and control_id not in iso_control_ids:
            errors.append(f"{check_id}: unknown ISO Annex A Control_ID {control_id}")
        elif framework == "ISO/IEC 27001:2022 Clause" and control_id not in ISO_CLAUSES:
            errors.append(f"{check_id}: unknown ISO Clause Control_ID {control_id}")
        elif framework == "NIST CSF 2.0" and control_id not in nist_subcategory_ids:
            errors.append(f"{check_id}: unknown NIST Subcategory Control_ID {control_id}")
        elif framework == "CIS Controls v8.1" and control_id not in CIS_IDS:
            errors.append(f"{check_id}: unknown CIS Control_ID {control_id}")
        elif (
            framework in {"CERT-In Directions 2022", "DPDP Act 2023 / Rules 2025"}
            and control_id not in obligation_ids
        ):
            errors.append(f"{check_id}: unknown regulatory Control_ID {control_id}")
        elif framework == "Internal Security Policy":
            if control_id not in policy_ids:
                errors.append(f"{check_id}: unknown policy Control_ID {control_id}")
        elif framework.startswith("Internal ") and control_id not in INTERNAL_IDS:
            errors.append(f"{check_id}: unknown internal Control_ID {control_id}")
    return errors


def validate_evidence(evidence: list[dict[str, str]], check_ids: set[str]) -> list[str]:
    errors = validate_unique_ids(evidence, "Evidence_ID", "Evidence register")
    errors.extend(validate_dates(evidence, ("Collection_Date",), "Evidence"))
    for row in evidence:
        evidence_id = row.get("Evidence_ID", "").strip() or "UNKNOWN"
        for field in (
            "Evidence_Name",
            "Evidence_Description",
            "Evidence_Type",
            "Evidence_Owner",
            "Storage_Location",
            "Confidentiality_Level",
            "Verification_Status",
            "Simulation_Flag",
        ):
            if not row.get(field, "").strip():
                errors.append(f"{evidence_id}: missing {field}")
        status = row.get("Verification_Status", "").strip()
        if status not in EVIDENCE_STATUSES:
            errors.append(f"{evidence_id}: invalid Verification_Status {status!r}")
        check_id = row.get("Audit_Check_ID", "").strip()
        if check_id and check_id not in check_ids:
            errors.append(f"{evidence_id}: unknown Audit_Check_ID {check_id}")
        if status == "Verified" and not row.get("Verified_By", "").strip():
            errors.append(f"{evidence_id}: Verified evidence lacks Verified_By")
        digest = row.get("SHA256_Hash", "").strip()
        if digest and (
            len(digest) != 64 or any(ch not in "0123456789abcdef" for ch in digest.lower())
        ):
            errors.append(f"{evidence_id}: SHA256_Hash is not a 64-character digest")
        if row.get("Simulation_Flag", "").strip() != "Simulated":
            errors.append(f"{evidence_id}: Simulation_Flag must be Simulated")
    return errors


def validate_findings(
    findings: list[dict[str, str]],
    check_rows: list[dict[str, str]],
    risk_ids: set[str],
    asset_ids: set[str],
    policy_ids: set[str],
    evidence_ids: set[str],
    valid_control_refs: set[tuple[str, str]],
) -> list[str]:
    errors = validate_unique_ids(findings, "Finding_ID", "Findings register")
    errors.extend(validate_dates(findings, ("Target_Closure_Date",), "Finding"))
    checks = {row.get("Audit_Check_ID", ""): row for row in check_rows}
    for row in findings:
        finding_id = row.get("Finding_ID", "").strip() or "UNKNOWN"
        for field in (
            "Finding_Title",
            "Audit_Area",
            "Framework",
            "Control_ID",
            "Audit_Criteria",
            "Observed_Condition",
            "Root_Cause",
            "Potential_Impact",
            "Finding_Classification",
            "Severity",
            "Recommendation",
            "Responsible_Owner",
            "Target_Closure_Date",
            "Finding_Status",
            "Simulation_Flag",
        ):
            if not row.get(field, "").strip():
                errors.append(f"{finding_id}: missing {field}")
        if row.get("Finding_Classification", "") not in FINDING_CLASSES:
            errors.append(
                f"{finding_id}: invalid Finding_Classification "
                f"{row.get('Finding_Classification')!r}"
            )
        if row.get("Severity", "") not in SEVERITIES:
            errors.append(f"{finding_id}: invalid Severity {row.get('Severity')!r}")
        if row.get("Finding_Status", "") not in FINDING_STATUSES:
            errors.append(f"{finding_id}: invalid Finding_Status {row.get('Finding_Status')!r}")
        if row.get("Simulation_Flag", "") != "Simulated":
            errors.append(f"{finding_id}: Simulation_Flag must be Simulated")
        check_id = row.get("Audit_Check_ID", "").strip()
        if check_id not in checks:
            errors.append(f"{finding_id}: unknown Audit_Check_ID {check_id}")
        elif checks[check_id].get("Finding_ID", "").strip() != row.get("Finding_ID", "").strip():
            errors.append(f"{finding_id}: checklist does not reference this Finding_ID")
        risk_id = row.get("Risk_ID", "").strip()
        if risk_id not in risk_ids:
            errors.append(f"{finding_id}: unknown Risk_ID {risk_id!r}")
        asset_id = row.get("Asset_ID", "").strip()
        if asset_id and asset_id not in asset_ids:
            errors.append(f"{finding_id}: unknown Asset_ID {asset_id}")
        policy_id = row.get("Policy_ID", "").strip()
        if policy_id and policy_id not in policy_ids:
            errors.append(f"{finding_id}: unknown Policy_ID {policy_id}")
        evidence_id = row.get("Evidence_ID", "").strip()
        if evidence_id not in evidence_ids:
            errors.append(f"{finding_id}: unknown Evidence_ID {evidence_id!r}")
        control_ref = (row.get("Framework", "").strip(), row.get("Control_ID", "").strip())
        if control_ref not in valid_control_refs:
            errors.append(f"{finding_id}: unknown control reference {control_ref!r}")
    return errors


def validate_capa(
    capa: list[dict[str, str]],
    findings: list[dict[str, str]],
    evidence_ids: set[str],
    as_of: date,
) -> tuple[list[str], list[dict[str, str]]]:
    errors = validate_unique_ids(capa, "CAPA_ID", "CAPA register")
    errors.extend(
        validate_dates(
            capa,
            ("Start_Date", "Target_Date", "Completion_Date", "Effectiveness_Review_Date"),
            "CAPA",
        )
    )
    finding_map = {row.get("Finding_ID", ""): row for row in findings}
    capa_by_finding: dict[str, list[dict[str, str]]] = {}
    overdue = []
    for row in capa:
        capa_id = row.get("CAPA_ID", "").strip() or "UNKNOWN"
        for field in (
            "Finding_ID",
            "Root_Cause",
            "Immediate_Correction",
            "Corrective_Action",
            "Preventive_Action",
            "Action_Owner",
            "Priority",
            "Start_Date",
            "Target_Date",
            "Required_Resources",
            "Success_Criteria",
            "Verification_Evidence_ID",
            "Effectiveness_Review_Date",
            "Action_Status",
            "Closure_Approval_Status",
        ):
            if not row.get(field, "").strip():
                errors.append(f"{capa_id}: missing {field}")
        finding_id = row.get("Finding_ID", "").strip()
        if finding_id not in finding_map:
            errors.append(f"{capa_id}: unknown Finding_ID {finding_id}")
        capa_by_finding.setdefault(finding_id, []).append(row)
        if row.get("Priority", "") not in SEVERITIES:
            errors.append(f"{capa_id}: invalid Priority {row.get('Priority')!r}")
        if row.get("Action_Status", "") not in CAPA_STATUSES:
            errors.append(f"{capa_id}: invalid Action_Status {row.get('Action_Status')!r}")
        if row.get("Closure_Approval_Status", "") not in CLOSURE_STATUSES:
            errors.append(
                f"{capa_id}: invalid Closure_Approval_Status {row.get('Closure_Approval_Status')!r}"
            )
        evidence_id = row.get("Verification_Evidence_ID", "").strip()
        if evidence_id not in evidence_ids:
            errors.append(f"{capa_id}: unknown Verification_Evidence_ID {evidence_id}")
        try:
            target = parse_date(row.get("Target_Date", ""))
            if target < as_of and row.get("Action_Status") not in {"Completed", "Cancelled"}:
                overdue.append(row)
            start = parse_date(row.get("Start_Date", ""))
            if target < start:
                errors.append(f"{capa_id}: Target_Date is before Start_Date")
            completion = row.get("Completion_Date", "").strip()
            if completion and parse_date(completion) < start:
                errors.append(f"{capa_id}: Completion_Date is before Start_Date")
        except ValueError:
            pass

    for finding in findings:
        finding_id = finding.get("Finding_ID", "")
        if finding.get("Finding_Classification") in {
            "Major Nonconformity",
            "Minor Nonconformity",
        } and not capa_by_finding.get(finding_id):
            errors.append(f"{finding_id}: nonconformity has no corrective action")
        if finding.get("Finding_Status") == "Closed":
            actions = capa_by_finding.get(finding_id, [])
            if not actions:
                errors.append(f"{finding_id}: closed finding has no CAPA")
            elif not any(
                action.get("Action_Status") == "Completed"
                and action.get("Closure_Approval_Status") == "Approved"
                and action.get("Completion_Date", "").strip()
                for action in actions
            ):
                errors.append(
                    f"{finding_id}: closed finding lacks approved completed CAPA evidence"
                )
    return errors, overdue


def calculate_audit_statistics(
    checks: list[dict[str, str]],
    evidence: list[dict[str, str]],
    findings: list[dict[str, str]],
    capa: list[dict[str, str]],
    as_of: date,
) -> dict[str, Any]:
    """Calculate dashboard-ready metrics with safe zero-denominator handling."""
    total_checks = len(checks)
    assessed = sum(1 for row in checks if row.get("Assessment_Status") != "Not Assessed")
    unassessed = total_checks - assessed
    conforming = sum(1 for row in checks if row.get("Assessment_Status") == "Conforming")
    nonconforming = sum(
        1
        for row in checks
        if row.get("Assessment_Status") in {"Nonconforming", "Partially Conforming"}
    )
    closed = sum(1 for row in findings if row.get("Finding_Status") == "Closed")
    verified = sum(1 for row in evidence if row.get("Verification_Status") == "Verified")
    overdue = 0
    for row in capa:
        try:
            target = parse_date(row.get("Target_Date", ""))
        except ValueError:
            continue
        if target < as_of and row.get("Action_Status") not in {"Completed", "Cancelled"}:
            overdue += 1
    return {
        "generated_as_of": as_of.isoformat(),
        "total_audit_checks": total_checks,
        "assessed_controls": assessed,
        "unassessed_controls": unassessed,
        "conforming_controls": conforming,
        "nonconforming_controls": nonconforming,
        "assessment_coverage_percentage": round(100.0 * assessed / total_checks, 2)
        if total_checks
        else 0.0,
        "total_findings": len(findings),
        "open_findings": sum(1 for row in findings if row.get("Finding_Status") != "Closed"),
        "findings_by_severity": dict(
            sorted(Counter(row.get("Severity", "") for row in findings).items())
        ),
        "findings_by_classification": dict(
            sorted(Counter(row.get("Finding_Classification", "") for row in findings).items())
        ),
        "findings_by_status": dict(
            sorted(Counter(row.get("Finding_Status", "") for row in findings).items())
        ),
        "overdue_corrective_actions": overdue,
        "finding_closure_rate": round(100.0 * closed / len(findings), 2) if findings else 0.0,
        "total_evidence_requirements": len(evidence),
        "verified_evidence": verified,
        "evidence_verification_rate": round(100.0 * verified / len(evidence), 2)
        if evidence
        else 0.0,
        "total_corrective_actions": len(capa),
    }


def validate_project(
    audit_dir: Path = AUDIT_DIR, as_of: date | None = None
) -> tuple[list[str], dict[str, Any]]:
    as_of = as_of or date.today()
    checks, check_errors = load_csv(audit_dir / "audit_checklist.csv", CHECK_FIELDS)
    evidence, evidence_errors = load_csv(audit_dir / "audit_evidence_register.csv", EVIDENCE_FIELDS)
    findings, finding_errors = load_csv(audit_dir / "audit_findings_register.csv", FINDING_FIELDS)
    capa, capa_errors = load_csv(audit_dir / "corrective_action_plan.csv", CAPA_FIELDS)
    independence, independence_errors = load_csv(
        audit_dir / "auditor_independence_register.csv", INDEPENDENCE_FIELDS
    )
    risks, risk_errors = load_csv(PROJECT_ROOT / "risk_management" / "risk_register.csv")
    assets, asset_errors = load_csv(PROJECT_ROOT / "asset_management" / "asset_inventory.csv")
    policies, policy_errors = load_csv(PROJECT_ROOT / "policies" / "policy_register.csv")
    iso_controls, iso_errors = load_csv(
        PROJECT_ROOT / "compliance" / "iso27001" / "annex_a_control_register.csv"
    )
    nist, nist_errors = load_csv(
        PROJECT_ROOT / "compliance" / "nist_csf" / "nist_target_profile.csv"
    )
    obligations, obligation_errors = load_csv(
        PROJECT_ROOT / "compliance" / "india_regulatory" / "regulatory_obligation_register.csv"
    )
    errors = (
        check_errors
        + evidence_errors
        + finding_errors
        + capa_errors
        + independence_errors
        + risk_errors
        + asset_errors
        + policy_errors
        + iso_errors
        + nist_errors
        + obligation_errors
    )
    metrics = calculate_audit_statistics(checks, evidence, findings, capa, as_of)
    if errors:
        return errors, metrics

    risk_ids = {row.get("Risk ID", "").strip() for row in risks}
    asset_ids = {row.get("Asset ID", "").strip() for row in assets}
    policy_ids = {row.get("Policy ID", "").strip() for row in policies}
    evidence_ids = {row.get("Evidence_ID", "").strip() for row in evidence}
    iso_ids = {row.get("Control ID", "").strip() for row in iso_controls}
    nist_ids = {row.get("Subcategory ID", "").strip() for row in nist}
    obligation_ids = {row.get("Obligation ID", "").strip() for row in obligations}
    check_ids = {row.get("Audit_Check_ID", "").strip() for row in checks}

    errors.extend(
        validate_checklist(
            checks, risk_ids, policy_ids, evidence_ids, iso_ids, nist_ids, obligation_ids
        )
    )
    errors.extend(validate_evidence(evidence, check_ids))
    valid_control_refs = {
        (row.get("Framework", "").strip(), row.get("Control_ID", "").strip()) for row in checks
    }
    errors.extend(
        validate_findings(
            findings,
            checks,
            risk_ids,
            asset_ids,
            policy_ids,
            evidence_ids,
            valid_control_refs,
        )
    )
    capa_errors, _ = validate_capa(capa, findings, evidence_ids, as_of)
    errors.extend(capa_errors)
    errors.extend(validate_unique_ids(independence, "Declaration_ID", "Independence register"))
    errors.extend(validate_dates(independence, ("Declaration_Date",), "Independence"))
    return errors, metrics


def write_summary(path: Path, metrics: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit-dir", type=Path, default=AUDIT_DIR)
    parser.add_argument("--as-of", type=str, help="Assessment date YYYY-MM-DD")
    parser.add_argument(
        "--summary",
        type=Path,
        default=AUDIT_DIR / "audit_summary.json",
        help="Machine-readable output path",
    )
    args = parser.parse_args(argv)
    try:
        as_of = date.fromisoformat(args.as_of) if args.as_of else date.today()
    except ValueError:
        print("Error: --as-of must use YYYY-MM-DD", file=sys.stderr)
        return 1
    errors, metrics = validate_project(args.audit_dir, as_of)
    write_summary(args.summary, metrics)
    print("Internal Audit Validation Report")
    for key in (
        "total_audit_checks",
        "assessed_controls",
        "unassessed_controls",
        "conforming_controls",
        "nonconforming_controls",
        "total_findings",
        "open_findings",
        "overdue_corrective_actions",
        "finding_closure_rate",
        "total_evidence_requirements",
        "evidence_verification_rate",
        "assessment_coverage_percentage",
    ):
        print(f"- {key}: {metrics[key]}")
    print(f"- Findings by severity: {metrics['findings_by_severity']}")
    if errors:
        print(f"- Status: FAILED ({len(errors)} critical error(s))")
        for error in errors:
            print(f"  ERROR: {error}")
        return 1
    print("- Status: PASSED")
    print(f"- Machine-readable summary: {args.summary}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
