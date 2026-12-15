"""Generate read-only GRC attention items from current datasets."""

from __future__ import annotations

from datetime import date

import pandas as pd

from dashboard.utils.date_utils import days_until


def _alert(source, record, title, description, priority, owner, due) -> dict:
    remaining = days_until(due)
    return {
        "Alert_ID": f"{source}-{record}",
        "Source_Module": source,
        "Source_Record_ID": record,
        "Alert_Title": title,
        "Alert_Description": description,
        "Priority": priority,
        "Responsible_Owner": owner,
        "Due_Date": due,
        "Days_Remaining": remaining,
        "Recommended_Action": "Review owner, evidence, risk, and treatment; create or update action as authorized.",
    }


def generate_alerts(records: dict, as_of: date | None = None) -> list[dict]:
    alerts: list[dict] = []
    for _, row in records.get("risks", pd.DataFrame()).iterrows():
        if row.get("Residual Risk Level") in {"Critical", "High"}:
            alerts.append(
                _alert(
                    "Risk",
                    row["Risk ID"],
                    row["Risk Title"],
                    "Residual risk is High or Critical.",
                    "Critical" if row["Residual Risk Level"] == "Critical" else "High",
                    row.get("Risk Owner", ""),
                    row.get("Target Completion Date", ""),
                )
            )
    for _, row in records.get("audit_findings", pd.DataFrame()).iterrows():
        if row.get("Finding_Status") != "Closed":
            days = days_until(row.get("Target_Closure_Date"))
            if days is not None and days < 0:
                alerts.append(
                    _alert(
                        "Audit",
                        row["Finding_ID"],
                        row["Finding_Title"],
                        "Simulated finding is open beyond its target.",
                        row.get("Severity", "High"),
                        row.get("Responsible_Owner", ""),
                        row.get("Target_Closure_Date", ""),
                    )
                )
    for _, row in records.get("vendors", pd.DataFrame()).iterrows():
        days = days_until(row.get("Next_Assessment_Date"), as_of)
        if days is not None and days < 0:
            alerts.append(
                _alert(
                    "Vendor",
                    row["Vendor_ID"],
                    "Overdue vendor assessment",
                    "Tier-based reassessment date has passed.",
                    "High" if row.get("Vendor_Tier") in {"Tier 1", "Tier 2"} else "Medium",
                    row.get("Vendor_Manager", ""),
                    row.get("Next_Assessment_Date", ""),
                )
            )
    for _, row in records.get("incidents", pd.DataFrame()).iterrows():
        if row.get("Severity") == "P1 - Critical" and row.get("Incident_Status") not in {
            "Closed",
            "False Positive",
        }:
            alerts.append(
                _alert(
                    "Incident",
                    row["Incident_ID"],
                    row["Incident_Title"],
                    "Critical incident remains active in the simulated lifecycle.",
                    "Critical",
                    row.get("Incident_Owner", ""),
                    "",
                )
            )
    for _, row in records.get("dr_tests", pd.DataFrame()).iterrows():
        days = days_until(row.get("Planned_Test_Date"), as_of)
        if row.get("Test_Result") == "Not Conducted" and days is not None and days < 0:
            alerts.append(
                _alert(
                    "Disaster Recovery",
                    row["DR_Test_ID"],
                    "Overdue recovery test",
                    "Planned test is not conducted after target date.",
                    "High",
                    "IT Manager Role",
                    row.get("Planned_Test_Date", ""),
                )
            )
    return alerts
