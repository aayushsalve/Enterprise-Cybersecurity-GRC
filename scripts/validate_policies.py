"""Validate Phase 7 policy registers, documents, dates, and control mappings."""

from __future__ import annotations

import argparse
import csv
import re
import sys
from datetime import date
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_POLICY_DIR = PROJECT_ROOT / "policies"
DEFAULT_RISK_PATH = PROJECT_ROOT / "risk_management" / "risk_register.csv"
DEFAULT_ISO_PATH = PROJECT_ROOT / "compliance" / "iso27001" / "annex_a_control_register.csv"
DEFAULT_NIST_PATH = PROJECT_ROOT / "compliance" / "nist_csf" / "nist_target_profile.csv"

REGISTER_FIELDS = (
    "Policy ID",
    "Policy Name",
    "Policy Category",
    "Policy Owner",
    "Approval Authority",
    "Version",
    "Creation Date",
    "Last Review Date",
    "Next Review Date",
    "Review Frequency",
    "Classification",
    "Policy Status",
    "Related ISO Controls",
    "Related Risk IDs",
    "Related NIST CSF Categories",
)
MAPPING_FIELDS = (
    "Policy ID",
    "Policy Name",
    "ISO Annex A Control ID",
    "ISO Control Name",
    "NIST Function",
    "NIST Category ID",
    "Related Risk ID",
    "Mapping Explanation",
)
POLICY_STATUSES = {"Draft", "Under Review", "Approved", "Retired"}
POLICY_DOCUMENTS = {
    "XYZ-POL-001": "information_security_policy.md",
    "XYZ-POL-002": "access_control_policy.md",
    "XYZ-POL-003": "password_authentication_policy.md",
    "XYZ-POL-004": "data_protection_privacy_policy.md",
    "XYZ-POL-005": "acceptable_use_policy.md",
    "XYZ-POL-006": "incident_response_policy.md",
    "XYZ-POL-007": "backup_recovery_policy.md",
    "XYZ-POL-008": "vendor_management_policy.md",
    "XYZ-POL-009": "asset_management_policy.md",
    "XYZ-POL-010": "security_awareness_policy.md",
    "XYZ-POL-011": "vulnerability_management_policy.md",
    "XYZ-POL-012": "logging_monitoring_policy.md",
}
REQUIRED_SECTIONS = {
    "XYZ-POL-001": {
        "Purpose",
        "Scope",
        "Policy Objectives",
        "Information Security Principles",
        "Management Commitment",
        "Security Governance Structure",
        "Roles and Responsibilities",
        "Information Security Requirements",
        "Risk Management",
        "Access Management",
        "Data Protection",
        "Incident Reporting",
        "Security Awareness",
        "Third-Party Security",
        "Monitoring and Enforcement",
        "Policy Exceptions",
        "Violations and Disciplinary Action",
        "Approval Authority",
        "Review Frequency",
    },
    "XYZ-POL-002": {
        "Purpose",
        "Scope",
        "Access Control Principles",
        "Least Privilege and Need-to-Know",
        "Role-Based Access Control",
        "Account Lifecycle",
        "Privileged Access Management",
        "Remote Access",
        "Third-Party Access",
        "Service Accounts",
        "Periodic Access Reviews",
        "Segregation of Duties",
        "Access Logging",
        "Emergency Access",
        "Access Violations",
        "Approval Responsibilities",
        "Exceptions",
    },
    "XYZ-POL-003": {
        "Purpose",
        "Scope",
        "Password Requirements",
        "Multi-Factor Authentication",
        "Authentication Mechanisms",
        "Account Lockout and Risk Controls",
        "Password Reset",
        "Credential Storage",
        "Privileged Authentication",
        "Service Account Credentials",
        "Password Manager Usage",
        "Authentication Logging",
        "Phishing-Resistant Authentication",
        "Compromised Credential Response",
        "Exceptions",
    },
    "XYZ-POL-004": {
        "Purpose",
        "Scope",
        "Data Classification",
        "Personal Data Processing",
        "Data Minimization",
        "Access Restrictions",
        "Encryption",
        "Data Sharing and Transfer",
        "Data Retention",
        "Secure Disposal",
        "Data Subject or Data Principal Requests",
        "Data Breach Escalation",
        "Vendor and Processor Responsibilities",
        "Privacy Responsibilities",
        "Legal Applicability and Commencement",
        "Review and Exceptions",
    },
    "XYZ-POL-005": {
        "Purpose and Scope",
        "Company Devices",
        "Internet Usage",
        "Email and Communication",
        "Software Installation",
        "Removable Media",
        "Personal Devices",
        "Cloud Service Usage",
        "Social Media",
        "Remote Working",
        "Prohibited Activities",
        "Monitoring and Privacy Notice",
        "Violation Reporting",
        "Disciplinary Process",
        "Exceptions",
    },
    "XYZ-POL-006": {
        "Objectives",
        "Scope",
        "Incident Classification",
        "Severity Levels",
        "Identification and Reporting",
        "Initial Triage",
        "Containment",
        "Eradication",
        "Recovery",
        "Evidence Preservation",
        "Communication and Escalation",
        "Management Notification",
        "Regulatory Reporting",
        "Lessons Learned",
        "Closure",
        "Incident Review",
    },
    "XYZ-POL-007": {
        "Backup Objectives",
        "Scope",
        "Service Categories and Targets",
        "Backup Frequency",
        "Backup Classification and Encryption",
        "Access Restrictions",
        "Immutable or Offline Copies",
        "Retention",
        "Monitoring",
        "Recovery Testing",
        "Restoration Approval",
        "Backup Failure Escalation",
        "Responsibilities",
        "Recovery Documentation",
        "Exceptions",
    },
    "XYZ-POL-008": {
        "Purpose",
        "Supplier Identification",
        "Onboarding and Due Diligence",
        "Risk Classification",
        "Security Questionnaires and Evidence",
        "Contractual Requirements",
        "Data Processing",
        "Access Restrictions",
        "Security Monitoring",
        "Incident Notification",
        "Vendor Reassessment",
        "Termination",
        "Risk Acceptance and Exceptions",
        "Responsibilities",
    },
    "XYZ-POL-009": {
        "Asset Ownership",
        "Asset Inventory",
        "Asset Registration",
        "Asset Classification",
        "Acceptable Handling",
        "Asset Transfer",
        "Maintenance",
        "Monitoring",
        "Software Asset Management",
        "Cloud Asset Management",
        "Lost or Stolen Asset Reporting",
        "Decommissioning",
        "Secure Disposal",
        "Inventory Reconciliation",
        "Review and Exceptions",
    },
    "XYZ-POL-010": {
        "Objectives",
        "Scope",
        "Induction Training",
        "Annual Security Training",
        "Phishing Awareness",
        "Password and Authentication Security",
        "Social Engineering",
        "Data Protection",
        "Incident Reporting",
        "Role-Based Training",
        "Training Records",
        "Effectiveness Measurement",
        "Non-Compliance",
        "Responsibilities",
        "Review and Exceptions",
    },
    "XYZ-POL-011": {
        "Purpose",
        "Scope",
        "Vulnerability Identification",
        "Scanning",
        "Coverage",
        "Classification and CVSS",
        "Remediation Targets",
        "Patch Assessment",
        "Patch Testing",
        "Deployment",
        "Emergency Patching",
        "Exception Management",
        "Remediation Verification",
        "Reporting and Escalation",
        "Responsibilities",
    },
    "XYZ-POL-012": {
        "Objectives",
        "Systems Requiring Logs",
        "Log Requirements",
        "Access and Integrity",
        "Time Synchronization",
        "Monitoring",
        "Alert Escalation",
        "Retention",
        "Evidence Preservation",
        "Review Responsibilities",
        "Quality Review",
        "Exceptions",
    },
}


def load_csv(
    path: Path, expected_fields: tuple[str, ...] | None = None
) -> tuple[list[dict[str, str]], list[str]]:
    """Load a CSV and report structural errors."""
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
    return {item.strip() for item in value.split(";") if item.strip()}


def parse_date(value: str, label: str) -> tuple[date | None, str | None]:
    try:
        return date.fromisoformat(value.strip()), None
    except (AttributeError, ValueError):
        return None, f"{label}: invalid date {value!r}; expected YYYY-MM-DD"


def validate_register(rows: list[dict[str, str]], as_of: date | None = None) -> list[str]:
    """Validate policy identity, status, required ownership, and review dates."""
    errors: list[str] = []
    as_of = as_of or date.today()
    seen: dict[str, int] = {}
    for row in rows:
        policy_id = row.get("Policy ID", "").strip()
        seen[policy_id] = seen.get(policy_id, 0) + 1
        for field in (
            "Policy ID",
            "Policy Name",
            "Policy Category",
            "Policy Owner",
            "Approval Authority",
            "Version",
            "Creation Date",
            "Last Review Date",
            "Next Review Date",
            "Review Frequency",
            "Classification",
            "Policy Status",
        ):
            if not row.get(field, "").strip():
                errors.append(f"{policy_id or 'UNKNOWN'}: missing {field}")
        status = row.get("Policy Status", "").strip()
        if status not in POLICY_STATUSES:
            errors.append(f"{policy_id or 'UNKNOWN'}: invalid Policy Status {status!r}")
        creation, creation_error = parse_date(
            row.get("Creation Date", ""), f"{policy_id}: Creation Date"
        )
        last_review, last_error = parse_date(
            row.get("Last Review Date", ""), f"{policy_id}: Last Review Date"
        )
        next_review, next_error = parse_date(
            row.get("Next Review Date", ""), f"{policy_id}: Next Review Date"
        )
        errors.extend(error for error in (creation_error, last_error, next_error) if error)
        if creation and last_review and creation > last_review:
            errors.append(f"{policy_id}: Creation Date is after Last Review Date")
        if last_review and next_review and next_review <= last_review:
            errors.append(f"{policy_id}: Next Review Date must be after Last Review Date")
        if next_review and next_review < as_of:
            errors.append(f"{policy_id}: policy review is expired as of {as_of.isoformat()}")
        if not row.get("Policy Owner", "").strip():
            errors.append(f"{policy_id or 'UNKNOWN'}: missing policy owner")
        if not row.get("Approval Authority", "").strip():
            errors.append(f"{policy_id or 'UNKNOWN'}: missing approval authority")

    for policy_id, count in seen.items():
        if not policy_id:
            errors.append("Policy register contains a missing Policy ID")
        elif count > 1:
            errors.append(f"Duplicate Policy ID {policy_id}")
    expected = set(POLICY_DOCUMENTS)
    actual = {row.get("Policy ID", "").strip() for row in rows}
    for policy_id in sorted(expected - actual):
        errors.append(f"Policy register is missing {policy_id}")
    for policy_id in sorted(actual - expected):
        errors.append(f"Policy register contains unexpected Policy ID {policy_id}")
    return errors


def markdown_headings(text: str) -> set[str]:
    """Return normalized Markdown heading names."""
    headings = set()
    for match in re.finditer(r"^#{2,6}\s+(.+?)\s*$", text, flags=re.MULTILINE):
        headings.add(match.group(1).strip())
    return headings


def validate_policy_documents(
    policy_dir: Path,
    rows: list[dict[str, str]],
    required_sections: dict[str, set[str]] | None = None,
) -> list[str]:
    """Verify required files, Draft metadata, and mandatory policy sections."""
    errors = []
    required_sections = required_sections or REQUIRED_SECTIONS
    for row in rows:
        policy_id = row.get("Policy ID", "").strip()
        filename = POLICY_DOCUMENTS.get(policy_id)
        if not filename:
            continue
        path = policy_dir / filename
        if not path.is_file():
            errors.append(f"{policy_id}: missing policy document {filename}")
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            errors.append(f"{policy_id}: unable to read {filename}: {exc}")
            continue
        if "| Status | Draft |" not in text:
            errors.append(f"{policy_id}: document does not identify Status as Draft")
        headings = markdown_headings(text)
        for heading in sorted(required_sections.get(policy_id, set()) - headings):
            errors.append(f"{policy_id}: missing mandatory section {heading!r}")
        if (
            "Draft simulation notice" not in text
            and "Draft and legal simulation notice" not in text
        ):
            errors.append(f"{policy_id}: missing draft simulation notice")
    for policy_id, filename in POLICY_DOCUMENTS.items():
        if not (policy_dir / filename).is_file() and not any(
            row.get("Policy ID", "").strip() == policy_id for row in rows
        ):
            continue
    return errors


def validate_mapping(
    rows: list[dict[str, str]],
    register_rows: list[dict[str, str]],
    risk_ids: set[str],
    control_rows: list[dict[str, str]],
    nist_rows: list[dict[str, str]],
) -> list[str]:
    """Validate policy, ISO, risk, and NIST references in control mappings."""
    errors: list[str] = []
    policies = {
        row.get("Policy ID", "").strip(): row.get("Policy Name", "").strip()
        for row in register_rows
    }
    controls = {
        row.get("Control ID", "").strip(): row.get("Official Control Name", "").strip()
        for row in control_rows
    }
    nist_categories = {
        (row.get("Function", "").strip(), row.get("Category ID", "").strip()) for row in nist_rows
    }
    mapped = set()
    for line_number, row in enumerate(rows, start=2):
        policy_id = row.get("Policy ID", "").strip()
        mapped.add(policy_id)
        if policy_id not in policies:
            errors.append(f"Mapping line {line_number}: unknown Policy ID {policy_id!r}")
        elif row.get("Policy Name", "").strip() != policies[policy_id]:
            errors.append(f"{policy_id}: Policy Name differs from register")
        control_id = row.get("ISO Annex A Control ID", "").strip()
        if control_id not in controls:
            errors.append(f"{policy_id}: unknown ISO Control ID {control_id!r}")
        elif row.get("ISO Control Name", "").strip() != controls[control_id]:
            errors.append(f"{policy_id}: ISO Control Name differs from Phase 5")
        for risk_id in split_references(row.get("Related Risk ID", "")):
            if risk_id not in risk_ids:
                errors.append(f"{policy_id}: unknown Risk ID {risk_id}")
        nist_key = (
            row.get("NIST Function", "").strip(),
            row.get("NIST Category ID", "").strip(),
        )
        if nist_key not in nist_categories:
            errors.append(f"{policy_id}: unknown NIST Function/Category {nist_key!r}")
        for field in MAPPING_FIELDS:
            if not row.get(field, "").strip():
                errors.append(f"{policy_id}: mapping missing {field}")
    for policy_id in sorted(set(policies) - mapped):
        errors.append(f"{policy_id}: no policy control mapping rows")
    return errors


def validate_project(
    policy_dir: Path = DEFAULT_POLICY_DIR,
    risk_path: Path = DEFAULT_RISK_PATH,
    iso_path: Path = DEFAULT_ISO_PATH,
    nist_path: Path = DEFAULT_NIST_PATH,
    as_of: date | None = None,
) -> tuple[list[str], dict[str, int]]:
    """Validate the complete Phase 7 policy dataset."""
    register, register_errors = load_csv(policy_dir / "policy_register.csv", REGISTER_FIELDS)
    mapping, mapping_errors = load_csv(policy_dir / "policy_control_mapping.csv", MAPPING_FIELDS)
    risks, risk_errors = load_csv(risk_path)
    controls, control_errors = load_csv(iso_path)
    nist, nist_errors = load_csv(nist_path)
    errors = register_errors + mapping_errors + risk_errors + control_errors + nist_errors
    metrics = {"policies": len(register), "mappings": len(mapping)}
    if errors:
        return errors, metrics
    errors.extend(validate_register(register, as_of=as_of))
    errors.extend(validate_policy_documents(policy_dir, register))
    risk_ids = {row.get("Risk ID", "").strip() for row in risks}
    errors.extend(validate_mapping(mapping, register, risk_ids, controls, nist))
    return errors, metrics


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--policy-dir", type=Path, default=DEFAULT_POLICY_DIR)
    parser.add_argument("--risks", type=Path, default=DEFAULT_RISK_PATH)
    parser.add_argument("--iso-controls", type=Path, default=DEFAULT_ISO_PATH)
    parser.add_argument("--nist-target", type=Path, default=DEFAULT_NIST_PATH)
    args = parser.parse_args(argv)
    errors, metrics = validate_project(
        args.policy_dir, args.risks, args.iso_controls, args.nist_target
    )
    print("Policy Framework Validation Report")
    print(f"- Policies: {metrics['policies']}")
    print(f"- Policy-to-control mappings: {metrics['mappings']}")
    if errors:
        print(f"- Status: FAILED ({len(errors)} critical error(s))")
        for error in errors:
            print(f"  ERROR: {error}")
        return 1
    print("- Status: PASSED")
    print("- Documents, draft status, dates, ownership, ISO/NIST/risk references: valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
