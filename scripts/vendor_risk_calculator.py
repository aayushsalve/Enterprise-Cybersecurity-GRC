"""Calculate vendor risks, questionnaire scores, coverage, and monitoring metrics."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
VENDOR_DIR = ROOT / "vendor_management"
RESPONSE_SCORE = {"Yes": 2, "Partially": 1, "No": 0}


def validate_score(value: Any, field: str) -> int:
    if isinstance(value, bool):
        raise TypeError(f"{field} must be an integer from 1 to 5")
    try:
        score = int(str(value).strip())
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{field} must be an integer from 1 to 5") from exc
    if str(value).strip() != str(score) or not 1 <= score <= 5:
        raise ValueError(f"{field} must be from 1 to 5; received {value!r}")
    return score


def calculate_risk(likelihood: Any, impact: Any) -> tuple[int, str]:
    score = validate_score(likelihood, "Likelihood") * validate_score(impact, "Impact")
    if score <= 4:
        return score, "Low"
    if score <= 9:
        return score, "Medium"
    if score <= 16:
        return score, "High"
    return score, "Critical"


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.is_file():
        raise ValueError(f"CSV does not exist: {path}")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def questionnaire_score(
    responses: list[dict[str, str]], questions: list[dict[str, str]]
) -> dict[str, float | int]:
    weights = {
        q.get("Question_ID", ""): float(q.get("Question_Weight", "0") or 0) for q in questions
    }
    weighted = 0.0
    denominator = 0.0
    assessed = 0
    unassessed = 0
    applicable = 0
    for row in responses:
        response = row.get("Vendor_Response", "")
        weight = weights.get(row.get("Question_ID", ""), 0.0)
        if response == "Not Applicable":
            continue
        applicable += 1
        if response == "Not Assessed":
            unassessed += 1
            continue
        if response not in RESPONSE_SCORE:
            raise ValueError(f"Invalid questionnaire response {response!r}")
        weighted += weight * RESPONSE_SCORE[response]
        denominator += weight * 2
        assessed += 1
    return {
        "score": round(100.0 * weighted / denominator, 2) if denominator else 0.0,
        "coverage_percentage": round(100.0 * assessed / applicable, 2) if applicable else 0.0,
        "assessed": assessed,
        "unassessed": unassessed,
        "applicable": applicable,
    }


def evidence_verification_rate(rows: list[dict[str, str]]) -> float:
    if not rows:
        return 0.0
    verified = sum(1 for row in rows if row.get("Verification_Status") == "Verified")
    return round(100.0 * verified / len(rows), 2)


def build_summary(vendor_dir: Path = VENDOR_DIR, as_of: date | None = None) -> dict[str, Any]:
    as_of = as_of or date.today()
    vendors = read_csv(vendor_dir / "vendor_inventory.csv")
    risks = read_csv(vendor_dir / "vendor_risk_register.csv")
    questions = read_csv(vendor_dir / "vendor_security_questionnaire.csv")
    responses = read_csv(vendor_dir / "vendor_questionnaire_responses.csv")
    evidence = read_csv(vendor_dir / "vendor_evidence_register.csv")
    sla = read_csv(vendor_dir / "vendor_sla_register.csv")
    actions = read_csv(vendor_dir / "vendor_corrective_action_plan.csv")
    fourth = read_csv(vendor_dir / "fourth_party_risk_register.csv")

    active = sum(1 for row in vendors if row.get("Vendor_Status") == "Active")
    by_vendor_responses: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in responses:
        by_vendor_responses[row.get("Vendor_ID", "")].append(row)
    questionnaire = {
        vendor_id: questionnaire_score(rows, questions)
        for vendor_id, rows in by_vendor_responses.items()
    }
    high_vendors = {
        row.get("Vendor_ID")
        for row in risks
        if row.get("Residual_Risk_Level") in {"High", "Critical"}
    }
    critical_vendors = {
        row.get("Vendor_ID") for row in risks if row.get("Residual_Risk_Level") == "Critical"
    }
    overdue_assessments = []
    expired_contracts = []
    for row in vendors:
        try:
            if (
                row.get("Next_Assessment_Date")
                and date.fromisoformat(row["Next_Assessment_Date"]) < as_of
            ):
                overdue_assessments.append(row.get("Vendor_ID"))
        except ValueError:
            pass
        try:
            if (
                row.get("Contract_End_Date")
                and date.fromisoformat(row["Contract_End_Date"]) < as_of
            ):
                expired_contracts.append(row.get("Vendor_ID"))
        except ValueError:
            pass
    overdue_actions = []
    for row in actions:
        try:
            if (
                row.get("Target_Date")
                and date.fromisoformat(row["Target_Date"]) < as_of
                and row.get("Action_Status") not in {"Completed", "Cancelled"}
            ):
                overdue_actions.append(row.get("Vendor_CAPA_ID"))
        except ValueError:
            pass
    expiring_evidence = [
        row.get("Evidence_ID")
        for row in evidence
        if row.get("Expiry_Date")
        and date.fromisoformat(row["Expiry_Date"]) <= as_of.replace(year=as_of.year + 1)
    ]
    return {
        "generated_as_of": as_of.isoformat(),
        "total_vendors": len(vendors),
        "active_vendors": active,
        "vendors_by_tier": dict(sorted(Counter(row.get("Vendor_Tier") for row in vendors).items())),
        "vendors_by_category": dict(
            sorted(Counter(row.get("Service_Category") for row in vendors).items())
        ),
        "total_vendor_risks": len(risks),
        "risk_distribution": dict(
            sorted(Counter(row.get("Residual_Risk_Level") for row in risks).items())
        ),
        "high_risk_vendors": sorted(high_vendors),
        "critical_risk_vendors": sorted(critical_vendors),
        "questionnaire": questionnaire,
        "evidence_verification_rate": evidence_verification_rate(evidence),
        "overdue_assessments": overdue_assessments,
        "expired_contracts": expired_contracts,
        "expiring_evidence": expiring_evidence,
        "sla_breaches": [row.get("SLA_ID") for row in sla if row.get("SLA_Status") == "Breached"],
        "overdue_corrective_actions": overdue_actions,
        "total_corrective_actions": len(actions),
        "fourth_party_dependencies": len(fourth),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--likelihood", type=int)
    parser.add_argument("--impact", type=int)
    parser.add_argument("--summary", type=Path, default=VENDOR_DIR / "vendor_risk_summary.json")
    parser.add_argument("--as-of", type=str)
    args = parser.parse_args(argv)
    try:
        if (args.likelihood is None) != (args.impact is None):
            raise ValueError("--likelihood and --impact must be provided together")
        if args.likelihood is not None:
            score, level = calculate_risk(args.likelihood, args.impact)
            print(f"Risk Score: {score}")
            print(f"Risk Level: {level}")
        as_of = date.fromisoformat(args.as_of) if args.as_of else date.today()
        summary = build_summary(as_of=as_of)
        args.summary.parent.mkdir(parents=True, exist_ok=True)
        args.summary.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        print(f"Vendor summary: {args.summary}")
        print(f"Vendors: {summary['total_vendors']}; risks: {summary['total_vendor_risks']}")
        print(f"Critical-risk vendors: {len(summary['critical_risk_vendors'])}")
        print(f"High-risk vendors: {len(summary['high_risk_vendors'])}")
        return 0
    except (ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
