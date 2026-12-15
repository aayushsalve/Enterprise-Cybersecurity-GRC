"""Validate Phase 9 vendor management data and cross-references."""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VENDOR_DIR = ROOT / "vendor_management"

EXPECTED_HEADERS = {
    "vendor_inventory.csv": (
        "Vendor_ID",
        "Vendor_Name",
        "Service_Category",
        "Service_Description",
        "Business_Owner",
        "Vendor_Manager",
        "Service_Criticality",
        "Vendor_Tier",
        "Data_Access_Level",
        "Personal_Data_Processing",
        "Privileged_Access",
        "Network_Access",
        "Data_Hosting_Location",
        "Contract_Start_Date",
        "Contract_End_Date",
        "Last_Assessment_Date",
        "Next_Assessment_Date",
        "Onboarding_Status",
        "Vendor_Status",
        "Simulation_Flag",
        "Remarks",
    ),
    "vendor_risk_register.csv": (
        "Vendor_Risk_ID",
        "Vendor_ID",
        "Risk_Category",
        "Risk_Title",
        "Risk_Description",
        "Threat",
        "Vulnerability",
        "Potential_Impact",
        "Inherent_Likelihood",
        "Inherent_Impact",
        "Inherent_Risk_Score",
        "Inherent_Risk_Level",
        "Existing_Controls",
        "Control_Effectiveness",
        "Evidence_ID",
        "Residual_Likelihood",
        "Residual_Impact",
        "Residual_Risk_Score",
        "Residual_Risk_Level",
        "Residual_Risk_Justification",
        "Risk_Treatment",
        "Risk_Owner",
        "Target_Date",
        "Risk_Status",
        "Enterprise_Risk_ID",
        "Simulation_Flag",
    ),
    "vendor_security_questionnaire.csv": (
        "Question_ID",
        "Security_Domain",
        "Security_Question",
        "Framework",
        "Control_ID",
        "Expected_Evidence",
        "Question_Weight",
        "Mandatory_Requirement",
        "Applicability_Criteria",
    ),
    "vendor_questionnaire_responses.csv": (
        "Response_ID",
        "Vendor_ID",
        "Question_ID",
        "Vendor_Response",
        "Response_Score",
        "Evidence_ID",
        "Verification_Status",
        "Assessor_Remarks",
        "Simulation_Flag",
    ),
    "vendor_evidence_register.csv": (
        "Evidence_ID",
        "Vendor_ID",
        "Evidence_Type",
        "Evidence_Description",
        "Requested_Date",
        "Received_Date",
        "Expiry_Date",
        "Evidence_Owner",
        "Storage_Location",
        "SHA256_Hash",
        "Verification_Status",
        "Verified_By",
        "Confidentiality_Level",
        "Simulation_Flag",
        "Remarks",
    ),
    "vendor_onboarding_checklist.csv": (
        "Onboarding_Check_ID",
        "Vendor_ID",
        "Requirement",
        "Responsible_Role",
        "Required_Evidence",
        "Evidence_ID",
        "Mandatory",
        "Assessment_Status",
        "Approval_Status",
        "Remarks",
    ),
    "vendor_contract_security_checklist.csv": (
        "Contract_Check_ID",
        "Vendor_ID",
        "Security_Requirement",
        "Applicability",
        "Mandatory",
        "Contract_Reference",
        "Evidence_ID",
        "Review_Status",
        "Responsible_Owner",
        "Identified_Gap",
        "Remarks",
    ),
    "vendor_sla_register.csv": (
        "SLA_ID",
        "Vendor_ID",
        "SLA_Category",
        "SLA_Metric",
        "Measurement_Unit",
        "Target_Value",
        "Comparison_Operator",
        "Actual_Value",
        "Measurement_Period",
        "Evidence_ID",
        "SLA_Status",
        "Business_Impact",
        "Escalation_Required",
        "Simulation_Flag",
    ),
    "vendor_monitoring_register.csv": (
        "Monitoring_ID",
        "Vendor_ID",
        "Monitoring_Category",
        "Monitoring_Requirement",
        "Monitoring_Frequency",
        "Last_Review_Date",
        "Next_Review_Date",
        "Monitoring_Status",
        "Identified_Issue",
        "Evidence_ID",
        "Responsible_Owner",
        "Escalation_Status",
        "Remarks",
    ),
    "vendor_corrective_action_plan.csv": (
        "Vendor_CAPA_ID",
        "Vendor_ID",
        "Vendor_Risk_ID",
        "Identified_Gap",
        "Root_Cause",
        "Corrective_Action",
        "Action_Owner",
        "Priority",
        "Start_Date",
        "Target_Date",
        "Completion_Date",
        "Success_Criteria",
        "Verification_Evidence_ID",
        "Action_Status",
        "Closure_Status",
        "Remarks",
    ),
    "fourth_party_risk_register.csv": (
        "Fourth_Party_Risk_ID",
        "Primary_Vendor_ID",
        "Subcontractor_Name",
        "Service_Provided",
        "Data_Access",
        "Hosting_Location",
        "Business_Dependency",
        "Risk_Description",
        "Likelihood",
        "Impact",
        "Risk_Score",
        "Risk_Level",
        "Mitigation_Requirements",
        "Monitoring_Requirements",
        "Risk_Owner",
        "Simulation_Flag",
    ),
    "vendor_offboarding_checklist.csv": (
        "Offboarding_Check_ID",
        "Vendor_ID",
        "Offboarding_Requirement",
        "Responsible_Owner",
        "Required_Evidence",
        "Evidence_ID",
        "Target_Date",
        "Completion_Date",
        "Completion_Status",
        "Verification_Status",
        "Remarks",
    ),
    "vendor_control_mapping.csv": (
        "Mapping_ID",
        "Vendor_Requirement_ID",
        "Framework",
        "Control_ID",
        "Control_Name",
        "Mapping_Rationale",
        "Mapping_Strength",
        "Policy_ID",
        "Risk_ID",
        "Source_Reference",
    ),
}

RESPONSE_VALUES = {"Yes", "Partially", "No", "Not Applicable", "Not Assessed"}
EVIDENCE_STATUSES = {
    "Not Requested",
    "Requested",
    "Received",
    "Pending Verification",
    "Verified",
    "Rejected",
    "Expired",
}
SLA_STATUSES = {"Met", "Breached", "Not Measured", "Not Applicable"}
TIERS = {"Tier 1", "Tier 2", "Tier 3", "Tier 4"}
CRITICALITIES = {"Critical", "High", "Medium", "Low"}
LEVELS = {"Low", "Medium", "High", "Critical"}


def read(path: Path, expected=None):
    if not path.is_file():
        return [], [f"{path}: file does not exist"]
    try:
        with path.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            fields = reader.fieldnames or []
            if expected and tuple(fields) != tuple(expected):
                return [], [f"{path.name}: invalid header"]
            rows = list(reader)
    except (OSError, csv.Error) as e:
        return [], [f"{path.name}: unable to read: {e}"]
    errors = []
    for n, row in enumerate(rows, 2):
        if None in row or any(v is None for v in row.values()):
            errors.append(f"{path.name}:{n}: malformed CSV row")
    return rows, errors


def risk_level(score):
    return (
        "Low" if score <= 4 else "Medium" if score <= 9 else "High" if score <= 16 else "Critical"
    )


def check_date(value, label, errors):
    if not value:
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        errors.append(f"{label}: invalid date {value!r}")
        return None


def unique(rows, field, label, errors):
    counts = Counter(r.get(field, "").strip() for r in rows)
    for value, count in counts.items():
        if not value:
            errors.append(f"{label}: missing {field}")
        elif count > 1:
            errors.append(f"{label}: duplicate {field} {value}")


def validate_vendor_project(vendor_dir=VENDOR_DIR, as_of=None):
    as_of = as_of or date.today()
    data = {}
    errors = []
    for name, header in EXPECTED_HEADERS.items():
        rows, e = read(vendor_dir / name, header)
        data[name] = rows
        errors += e
    if errors:
        return errors, {}
    inv = data["vendor_inventory.csv"]
    risks = data["vendor_risk_register.csv"]
    qs = data["vendor_security_questionnaire.csv"]
    responses = data["vendor_questionnaire_responses.csv"]
    ev = data["vendor_evidence_register.csv"]
    onboard = data["vendor_onboarding_checklist.csv"]
    contracts = data["vendor_contract_security_checklist.csv"]
    slas = data["vendor_sla_register.csv"]
    mons = data["vendor_monitoring_register.csv"]
    capas = data["vendor_corrective_action_plan.csv"]
    fourth = data["fourth_party_risk_register.csv"]
    off = data["vendor_offboarding_checklist.csv"]
    mappings = data["vendor_control_mapping.csv"]

    for rows, field, label in [
        (inv, "Vendor_ID", "Vendor inventory"),
        (risks, "Vendor_Risk_ID", "Vendor risk"),
        (qs, "Question_ID", "Questionnaire"),
        (responses, "Response_ID", "Responses"),
        (ev, "Evidence_ID", "Evidence"),
        (capas, "Vendor_CAPA_ID", "CAPA"),
        (fourth, "Fourth_Party_Risk_ID", "Fourth party"),
    ]:
        unique(rows, field, label, errors)
    vendor_ids = {r["Vendor_ID"] for r in inv}
    risk_ids = {r["Vendor_Risk_ID"] for r in risks}
    qids = {r["Question_ID"] for r in qs}
    evidence_ids = {r["Evidence_ID"] for r in ev}
    enterprise, ee = read(ROOT / "risk_management/risk_register.csv")
    errors += ee
    policy, pe = read(ROOT / "policies/policy_register.csv")
    errors += pe
    controls, ce = read(ROOT / "compliance/iso27001/annex_a_control_register.csv")
    errors += ce
    nist, ne = read(ROOT / "compliance/nist_csf/nist_target_profile.csv")
    errors += ne
    oblig, oe = read(ROOT / "compliance/india_regulatory/regulatory_obligation_register.csv")
    errors += oe
    if errors:
        return errors, {}
    enterprise_ids = {r["Risk ID"] for r in enterprise}
    policy_ids = {r["Policy ID"] for r in policy}
    iso_ids = {r["Control ID"] for r in controls}
    nist_ids = {r["Category ID"] for r in nist}
    obligation_ids = {r["Obligation ID"] for r in oblig}

    for row in inv:
        vid = row["Vendor_ID"]
        if row["Vendor_Tier"] not in TIERS:
            errors.append(f"{vid}: invalid Vendor_Tier")
        if row["Service_Criticality"] not in CRITICALITIES:
            errors.append(f"{vid}: invalid Service_Criticality")
        if row["Simulation_Flag"] != "Simulated":
            errors.append(f"{vid}: Simulation_Flag must be Simulated")
        start = check_date(row["Contract_Start_Date"], f"{vid} Contract_Start_Date", errors)
        end = check_date(row["Contract_End_Date"], f"{vid} Contract_End_Date", errors)
        last = check_date(row["Last_Assessment_Date"], f"{vid} Last_Assessment_Date", errors)
        nxt = check_date(row["Next_Assessment_Date"], f"{vid} Next_Assessment_Date", errors)
        if start and end and end <= start:
            errors.append(f"{vid}: Contract_End_Date must be after Contract_Start_Date")
        if last and nxt and nxt <= last:
            errors.append(f"{vid}: Next_Assessment_Date must be after Last_Assessment_Date")
        if not row["Next_Assessment_Date"]:
            errors.append(f"{vid}: missing reassessment date")

    for row in qs:
        if not row["Security_Question"] or not row["Security_Domain"]:
            errors.append(f"{row['Question_ID']}: missing question/domain")
        try:
            if float(row["Question_Weight"]) <= 0:
                errors.append(f"{row['Question_ID']}: weight must be positive")
        except ValueError:
            errors.append(f"{row['Question_ID']}: invalid weight")

    for row in responses:
        rid = row["Response_ID"]
        if row["Vendor_ID"] not in vendor_ids:
            errors.append(f"{rid}: unknown Vendor_ID")
        if row["Question_ID"] not in qids:
            errors.append(f"{rid}: unknown Question_ID")
        if row["Vendor_Response"] not in RESPONSE_VALUES:
            errors.append(f"{rid}: invalid Vendor_Response")
        if row["Evidence_ID"] and row["Evidence_ID"] not in evidence_ids:
            errors.append(f"{rid}: unknown Evidence_ID")
        if row["Simulation_Flag"] != "Simulated":
            errors.append(f"{rid}: Simulation_Flag must be Simulated")
        score_by_response = {
            "Yes": "2",
            "Partially": "1",
            "No": "0",
            "Not Applicable": "",
            "Not Assessed": "",
        }
        expected = score_by_response.get(row["Vendor_Response"])
        if expected is not None and row["Response_Score"] != expected:
            errors.append(f"{rid}: incorrect Response_Score")
        if row["Verification_Status"] == "Verified":
            errors.append(f"{rid}: simulated self-report cannot be Verified")

    for row in risks:
        rid = row["Vendor_Risk_ID"]
        if row["Vendor_ID"] not in vendor_ids:
            errors.append(f"{rid}: unknown Vendor_ID")
        if row["Enterprise_Risk_ID"] not in enterprise_ids:
            errors.append(f"{rid}: unknown Enterprise_Risk_ID")
        if row["Evidence_ID"] and row["Evidence_ID"] not in evidence_ids:
            errors.append(f"{rid}: unknown Evidence_ID")
        try:
            il = int(row["Inherent_Likelihood"])
            ii = int(row["Inherent_Impact"])
            rl = int(row["Residual_Likelihood"])
            ri = int(row["Residual_Impact"])
            if not all(1 <= x <= 5 for x in (il, ii, rl, ri)):
                raise ValueError
            ins = il * ii
            res = rl * ri
            if int(row["Inherent_Risk_Score"]) != ins or row["Inherent_Risk_Level"] != risk_level(
                ins
            ):
                errors.append(f"{rid}: incorrect inherent calculation")
            if int(row["Residual_Risk_Score"]) != res or row["Residual_Risk_Level"] != risk_level(
                res
            ):
                errors.append(f"{rid}: incorrect residual calculation")
        except ValueError:
            errors.append(f"{rid}: invalid likelihood/impact/calculation")
        check_date(row["Target_Date"], f"{rid} Target_Date", errors)
        if row["Simulation_Flag"] != "Simulated":
            errors.append(f"{rid}: Simulation_Flag must be Simulated")

    for label, rows in [
        ("Onboarding", onboard),
        ("Contract", contracts),
        ("SLA", slas),
        ("Monitoring", mons),
        ("Offboarding", off),
    ]:
        for row in rows:
            if row["Vendor_ID"] not in vendor_ids:
                errors.append(f"{label}: unknown Vendor_ID {row['Vendor_ID']}")
            if row.get("Evidence_ID") and row["Evidence_ID"] not in evidence_ids:
                errors.append(f"{label}: unknown Evidence_ID {row['Evidence_ID']}")
    for row in onboard:
        if row["Approval_Status"] not in {"Not Submitted", "Approved"}:
            errors.append(f"{row['Onboarding_Check_ID']}: invalid Approval_Status")
        if row["Approval_Status"] == "Approved":
            errors.append(f"{row['Onboarding_Check_ID']}: unsupported approval")
        if row["Assessment_Status"] != "Not Assessed":
            errors.append(f"{row['Onboarding_Check_ID']}: unsupported assessment")
    for row in ev:
        if row["Vendor_ID"] not in vendor_ids:
            errors.append(f"{row['Evidence_ID']}: unknown Vendor_ID")
        if row["Verification_Status"] not in EVIDENCE_STATUSES:
            errors.append(f"{row['Evidence_ID']}: invalid Verification_Status")
        for field in ("Requested_Date", "Received_Date", "Expiry_Date"):
            check_date(row[field], f"{row['Evidence_ID']} {field}", errors)
        if row["Verification_Status"] == "Verified" and not row["Verified_By"]:
            errors.append(f"{row['Evidence_ID']}: unsupported verification")
        if row["SHA256_Hash"] and (
            len(row["SHA256_Hash"]) != 64
            or any(c not in "0123456789abcdef" for c in row["SHA256_Hash"].lower())
        ):
            errors.append(f"{row['Evidence_ID']}: invalid SHA256")
    for row in slas:
        if row["SLA_Status"] not in SLA_STATUSES:
            errors.append(f"{row['SLA_ID']}: invalid SLA_Status")
        if row["SLA_Status"] == "Met" and not row["Actual_Value"]:
            errors.append(f"{row['SLA_ID']}: Met without Actual_Value")
    for row in mons:
        last = check_date(
            row["Last_Review_Date"], f"{row['Monitoring_ID']} Last_Review_Date", errors
        )
        nxt = check_date(
            row["Next_Review_Date"], f"{row['Monitoring_ID']} Next_Review_Date", errors
        )
        if last and nxt and nxt <= last:
            errors.append(
                f"{row['Monitoring_ID']}: Next_Review_Date must be after Last_Review_Date"
            )
    for row in capas:
        if row["Vendor_ID"] not in vendor_ids or row["Vendor_Risk_ID"] not in risk_ids:
            errors.append(f"{row['Vendor_CAPA_ID']}: invalid vendor/risk reference")
        if row["Verification_Evidence_ID"] not in evidence_ids:
            errors.append(f"{row['Vendor_CAPA_ID']}: invalid Verification_Evidence_ID")
        for field in ("Start_Date", "Target_Date", "Completion_Date"):
            check_date(row[field], f"{row['Vendor_CAPA_ID']} {field}", errors)
        if row["Closure_Status"] in {"Closed", "Approved"} and not row["Completion_Date"]:
            errors.append(f"{row['Vendor_CAPA_ID']}: unsupported closure")
    for row in off:
        for field in ("Target_Date", "Completion_Date"):
            check_date(row[field], f"{row['Offboarding_Check_ID']} {field}", errors)
        if row["Completion_Status"] != "Not Started":
            errors.append(f"{row['Offboarding_Check_ID']}: unsupported offboarding completion")
    for row in fourth:
        if row["Primary_Vendor_ID"] not in vendor_ids:
            errors.append(f"{row['Fourth_Party_Risk_ID']}: invalid Primary_Vendor_ID")
        try:
            likelihood = int(row["Likelihood"])
            i = int(row["Impact"])
            s = likelihood * i
            if int(row["Risk_Score"]) != s or row["Risk_Level"] != risk_level(s):
                errors.append(f"{row['Fourth_Party_Risk_ID']}: incorrect risk calculation")
        except ValueError:
            errors.append(f"{row['Fourth_Party_Risk_ID']}: invalid risk values")
    for row in mappings:
        if row["Policy_ID"] not in policy_ids:
            errors.append(f"{row['Mapping_ID']}: invalid Policy_ID")
        if row["Risk_ID"] not in enterprise_ids:
            errors.append(f"{row['Mapping_ID']}: invalid Risk_ID")
        cid = row["Control_ID"]
        if row["Framework"] == "ISO/IEC 27001:2022" and cid not in iso_ids:
            errors.append(f"{row['Mapping_ID']}: invalid ISO control")
        if row["Framework"] == "NIST CSF 2.0" and cid not in nist_ids:
            errors.append(f"{row['Mapping_ID']}: invalid NIST category")
        if (
            row["Framework"] in {"CERT-In Directions 2022", "DPDP Act 2023 / Rules 2025"}
            and cid not in obligation_ids
        ):
            errors.append(f"{row['Mapping_ID']}: invalid obligation")
        if not row["Source_Reference"].startswith("https://"):
            errors.append(f"{row['Mapping_ID']}: invalid Source_Reference")

    metrics = {
        "vendors": len(inv),
        "questions": len(qs),
        "responses": len(responses),
        "risks": len(risks),
        "evidence": len(ev),
        "slas": len(slas),
        "capa": len(capas),
        "fourth_party": len(fourth),
    }
    return errors, metrics


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--vendor-dir", type=Path, default=VENDOR_DIR)
    p.add_argument("--as-of")
    a = p.parse_args(argv)
    try:
        as_of = date.fromisoformat(a.as_of) if a.as_of else date.today()
    except ValueError:
        print("Error: --as-of must use YYYY-MM-DD", file=sys.stderr)
        return 1
    errors, metrics = validate_vendor_project(a.vendor_dir, as_of)
    print("Vendor Management Validation Report")
    print(f"- Vendors: {metrics.get('vendors', 0)}")
    print(f"- Questionnaire questions: {metrics.get('questions', 0)}")
    print(f"- Vendor risks: {metrics.get('risks', 0)}")
    print(f"- SLA requirements: {metrics.get('slas', 0)}")
    print(f"- Evidence requirements: {metrics.get('evidence', 0)}")
    print(f"- CAPA actions: {metrics.get('capa', 0)}")
    print(f"- Fourth-party scenarios: {metrics.get('fourth_party', 0)}")
    if errors:
        print(f"- Status: FAILED ({len(errors)} error(s))")
        for e in errors:
            print(f"  ERROR: {e}")
        return 1
    print("- Status: PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
