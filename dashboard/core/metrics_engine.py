"""Centralized, documented GRC metric calculations."""

from __future__ import annotations

from datetime import date
from typing import Any

import pandas as pd

from dashboard.core.audit_engine import audit_metrics
from dashboard.core.compliance_engine import implementation_metrics
from dashboard.core.incident_engine import (
    continuity_summary,
    incident_summary,
    recovery_summary,
)
from dashboard.core.risk_engine import risk_metrics
from dashboard.core.vendor_engine import vendor_metrics

Metric = dict[str, Any]


def dataframe(records: dict, name: str) -> pd.DataFrame:
    value = records.get(name, pd.DataFrame())
    return value if isinstance(value, pd.DataFrame) else pd.DataFrame()


def executive_metrics(records: dict) -> dict[str, Any]:
    assets = dataframe(records, "assets")
    risk = risk_metrics(dataframe(records, "risks"))
    iso = implementation_metrics(dataframe(records, "iso_controls"))
    audit = audit_metrics(dataframe(records, "audit_checks"), dataframe(records, "audit_findings"))
    incidents = dataframe(records, "incidents").to_dict(orient="records")
    incident = incident_summary(incidents, date.today())
    bc = dataframe(records, "bia").to_dict(orient="records")
    exercises = dataframe(records, "bc_exercises").to_dict(orient="records")
    continuity = continuity_summary(bc, exercises, date.today())
    recovery = recovery_summary(
        dataframe(records, "recovery_objectives").to_dict(orient="records"),
        dataframe(records, "backups").to_dict(orient="records"),
        dataframe(records, "dr_tests").to_dict(orient="records"),
        date.today(),
    )
    vendor = vendor_metrics(date.today())
    return {
        "assets": {
            "total": len(assets),
            "critical": int(
                assets.get("Business Criticality", pd.Series(dtype=str)).eq("Critical").sum()
            ),
        },
        "risks": risk,
        "iso": iso,
        "audit": audit,
        "vendors": vendor,
        "incidents": incident,
        "continuity": continuity,
        "recovery": recovery,
    }


def corrective_actions(records: dict) -> pd.DataFrame:
    frames = []
    sources = [
        (
            "risk_management",
            "risks",
            "Risk ID",
            "Proposed Mitigation",
            "Risk Owner",
            "Target Completion Date",
            "Risk Status",
        ),
        (
            "internal_audit",
            "audit_capa",
            "CAPA_ID",
            "Corrective Action",
            "Action_Owner",
            "Target_Date",
            "Action_Status",
        ),
        (
            "vendor",
            "vendor_capa",
            "Vendor_CAPA_ID",
            "Corrective_Action",
            "Action_Owner",
            "Target_Date",
            "Action_Status",
        ),
        (
            "incident",
            "incident_capa",
            "Incident_CAPA_ID",
            "Corrective_Action",
            "Responsible_Owner",
            "Target_Date",
            "Action_Status",
        ),
    ]
    for module, name, identifier, action, owner, target, status in sources:
        frame = dataframe(records, name)
        if frame.empty:
            continue
        frames.append(
            pd.DataFrame(
                {
                    "Action_ID": frame.get(identifier, pd.Series(dtype=str)),
                    "Source_Module": module,
                    "Action": frame.get(action, pd.Series(dtype=str)),
                    "Owner": frame.get(owner, pd.Series(dtype=str)),
                    "Priority": frame.get("Priority", frame.get("Residual Risk Level", "")),
                    "Target_Date": frame.get(target, pd.Series(dtype=str)),
                    "Action_Status": frame.get(status, pd.Series(dtype=str)),
                    "Verification_Evidence": frame.get(
                        "Verification_Evidence_ID", frame.get("Verification Evidence ID", "")
                    ),
                    "Closure_Status": frame.get(
                        "Closure_Approval_Status", frame.get("Closure_Status", "")
                    ),
                }
            )
        )
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()
