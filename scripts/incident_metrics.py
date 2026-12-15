"""Calculate incident, continuity, and disaster-recovery metrics.

Timestamp boundaries:
* MTTD: Estimated_Occurrence_DateTime -> Detection_DateTime
* MTTA: Reported_DateTime -> Acknowledged_DateTime
* Mean Time to Respond: Reported_DateTime -> Investigation_Start_DateTime
* Mean Time to Contain: Acknowledged_DateTime -> Containment_DateTime
* Mean Time to Recover: Containment_DateTime -> Recovery_DateTime
* Mean Time to Resolve: Detection_DateTime -> Closure_DateTime

Incomplete pairs are excluded and their omission is represented by sample counts.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from datetime import date, datetime
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    if not path.is_file():
        return []
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def dt(v):
    if not v:
        return None
    if hasattr(v, "to_pydatetime"):
        return v.to_pydatetime()
    return datetime.fromisoformat(v)


def dvalue(v):
    if hasattr(v, "date"):
        return v.date()
    return date.fromisoformat(v)


def duration(rows, start, end):
    values = []
    invalid = []
    for r in rows:
        try:
            a, b = dt(r.get(start, "")), dt(r.get(end, ""))
            if not a or not b:
                continue
            if not a.tzinfo or not b.tzinfo or b < a:
                invalid.append(r.get("Incident_ID", ""))
                continue
            values.append((b - a).total_seconds() / 60)
        except ValueError:
            invalid.append(r.get("Incident_ID", ""))
    return (round(mean(values), 2) if values else 0.0, len(values), invalid)


def incident_metrics(rows, as_of=None, severity=None, category=None, department=None):
    rows = [
        r
        for r in rows
        if (not severity or r.get("Severity") == severity)
        and (not category or r.get("Incident_Category") == category)
        and (not department or r.get("Affected_Department") == department)
    ]
    definitions = {
        "mttd_minutes": ("Estimated_Occurrence_DateTime", "Detection_DateTime"),
        "mtta_minutes": ("Reported_DateTime", "Acknowledged_DateTime"),
        "mttr_minutes": ("Reported_DateTime", "Investigation_Start_DateTime"),
        "mttc_minutes": ("Acknowledged_DateTime", "Containment_DateTime"),
        "mean_time_to_recover_minutes": ("Containment_DateTime", "Recovery_DateTime"),
        "mean_time_to_resolve_minutes": ("Detection_DateTime", "Closure_DateTime"),
    }
    stats = {}
    errors = []
    for k, (a, b) in definitions.items():
        stats[k], stats[k.replace("_minutes", "_sample_count")], bad = duration(rows, a, b)
        errors += bad
    closed = sum(r.get("Incident_Status") == "Closed" for r in rows)
    target = {"P1 - Critical": 15, "P2 - High": 30, "P3 - Medium": 240, "P4 - Low": 1440}
    breaches = []
    for r in rows:
        try:
            a, b = dt(r.get("Reported_DateTime", "")), dt(r.get("Acknowledged_DateTime", ""))
            if a and b and (b - a).total_seconds() / 60 > target.get(r.get("Severity", ""), 10**9):
                breaches.append(r.get("Incident_ID"))
        except ValueError:
            errors.append(r.get("Incident_ID", ""))
    return {
        "generated_as_of": (as_of or date.today()).isoformat(),
        "total_incidents": len(rows),
        "open_incidents": sum(
            r.get("Incident_Status") not in {"Closed", "False Positive"} for r in rows
        ),
        "closed_incidents": closed,
        "incidents_by_severity": dict(sorted(Counter(r.get("Severity", "") for r in rows).items())),
        "incidents_by_category": dict(
            sorted(Counter(r.get("Incident_Category", "") for r in rows).items())
        ),
        "incidents_by_department": dict(
            sorted(Counter(r.get("Affected_Department", "") for r in rows).items())
        ),
        "incidents_by_asset": dict(
            sorted(Counter(r.get("Affected_Asset_ID", "") for r in rows).items())
        ),
        "incident_closure_rate": round(100 * closed / len(rows), 2) if rows else 0.0,
        "incident_response_target_breaches": breaches,
        **stats,
        "invalid_chronology_or_timestamp_incidents": sorted(set(errors)),
    }


def continuity_metrics(bia, as_of=None, exercise=None):
    critical = [r for r in bia if r.get("Criticality") == "Critical"]
    defined = [
        r
        for r in bia
        if r.get("Recovery_Time_Objective")
        and r.get("Recovery_Point_Objective")
        and r.get("Maximum_Tolerable_Period_of_Disruption")
    ]
    overdue = 0
    for r in exercise or []:
        try:
            if r.get("Exercise_Status") == "Planned - Not Conducted" and dvalue(
                r.get("Planned_Date", "")
            ) < (as_of or date.today()):
                overdue += 1
        except ValueError:
            pass
    return {
        "total_business_processes": len(bia),
        "total_critical_business_processes": len(critical),
        "processes_with_recovery_objectives": len(defined),
        "bia_coverage_percentage": round(100 * len(defined) / len(bia), 2) if bia else 0.0,
        "overdue_continuity_exercises": overdue,
    }


def regulatory_deadline_breaches(rows, as_of):
    breaches = []
    for r in rows:
        try:
            deadline = dt(r.get("Reporting_Deadline", ""))
            if (
                deadline
                and as_of.tzinfo
                and deadline < as_of
                and r.get("Notification_Status") not in {"Submitted", "Not Required"}
            ):
                breaches.append(r.get("Notification_ID", ""))
        except ValueError:
            continue
    return breaches


def recovery_metrics(objectives, backups, tests, as_of=None):
    asof = as_of or date.today()
    defined = [r for r in objectives if r.get("RTO_Hours") and r.get("RPO_Hours")]
    assets = {r.get("Asset_ID") for r in objectives}
    covered = {r.get("Asset_ID") for r in backups}
    verified = {
        r.get("Asset_ID") for r in backups if r.get("Backup_Status") in {"Verified", "Successful"}
    }
    conducted = [r for r in tests if r.get("Test_Result") not in {"Not Conducted", "Cancelled", ""}]
    tested = {r.get("Asset_ID") for r in tests if r.get("Test_Result") != "Not Conducted"}
    valid_rto = [
        r
        for r in conducted
        if r.get("Observed_Recovery_Time")
        and float(r.get("Observed_Recovery_Time")) <= float(r.get("Target_RTO"))
    ]
    valid_rpo = [
        r
        for r in conducted
        if r.get("Observed_Data_Loss_Window")
        and float(r.get("Observed_Data_Loss_Window")) <= float(r.get("Target_RPO"))
    ]
    overdue = 0
    upcoming = 0
    for r in tests:
        try:
            d = dvalue(r.get("Planned_Test_Date", ""))
            if r.get("Test_Result") == "Not Conducted" and d < asof:
                overdue += 1
            elif r.get("Test_Result") == "Not Conducted" and d <= asof.replace(month=12, day=31):
                upcoming += 1
        except ValueError:
            pass
    return {
        "assets_with_recovery_objectives": len(defined),
        "backup_requirement_coverage": round(100 * len(assets & covered) / len(assets), 2)
        if assets
        else 0.0,
        "backup_verification_coverage": round(100 * len(assets & verified) / len(assets), 2)
        if assets
        else 0.0,
        "disaster_recovery_test_coverage": round(100 * len(assets & tested) / len(assets), 2)
        if assets
        else 0.0,
        "rto_achievement_rate": round(100 * len(valid_rto) / len(conducted), 2)
        if conducted
        else 0.0,
        "rpo_achievement_rate": round(100 * len(valid_rpo) / len(conducted), 2)
        if conducted
        else 0.0,
        "upcoming_recovery_tests": upcoming,
        "overdue_recovery_tests": overdue,
    }


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--severity")
    p.add_argument("--category")
    p.add_argument("--department")
    p.add_argument("--start-date")
    p.add_argument("--end-date")
    p.add_argument(
        "--output", type=Path, default=ROOT / "incident_response" / "incident_metrics_summary.json"
    )
    a = p.parse_args(argv)
    rows = read(ROOT / "incident_response" / "incident_register.csv")
    if a.start_date or a.end_date:

        def ok(r):
            try:
                d = dt(r.get("Reported_DateTime", ""))
            except ValueError:
                return False
            return bool(
                d
                and (not a.start_date or d.date() >= date.fromisoformat(a.start_date))
                and (not a.end_date or d.date() <= date.fromisoformat(a.end_date))
            )

        rows = [r for r in rows if ok(r)]
    capa = read(ROOT / "incident_response" / "incident_corrective_action_register.csv")
    notify = read(ROOT / "incident_response" / "incident_notification_register.csv")
    summary = incident_metrics(
        rows, severity=a.severity, category=a.category, department=a.department
    )
    summary["outstanding_corrective_actions"] = sum(
        r.get("Action_Status") not in {"Completed", "Cancelled"} for r in capa
    )
    summary["regulatory_reporting_deadline_breaches"] = len(
        regulatory_deadline_breaches(notify, datetime.now().astimezone())
    )
    summary["recurring_incident_categories"] = {
        k: v for k, v in summary["incidents_by_category"].items() if v > 1
    }
    bia = read(ROOT / "business_continuity" / "business_impact_register.csv")
    bex = read(ROOT / "business_continuity" / "business_continuity_exercise_register.csv")
    summary["business_continuity"] = continuity_metrics(bia, exercise=bex)
    summary["disaster_recovery"] = recovery_metrics(
        read(ROOT / "disaster_recovery" / "recovery_objectives_register.csv"),
        read(ROOT / "disaster_recovery" / "backup_register.csv"),
        read(ROOT / "disaster_recovery" / "disaster_recovery_test_register.csv"),
    )
    a.output.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
