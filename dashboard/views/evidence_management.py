"""Consolidated evidence and chain-of-custody view."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from dashboard.components.charts import bar_distribution
from dashboard.components.data_tables import data_explorer
from dashboard.components.metric_cards import metric_row
from dashboard.core.configuration import resolve_workspace_path
from dashboard.views._common import frame


def normalize(frame: pd.DataFrame, module: str, status: str) -> pd.DataFrame:
    if frame.empty:
        return frame
    return pd.DataFrame(
        {
            "Evidence_ID": frame.iloc[:, 0],
            "Source_Module": module,
            "Evidence_Name": frame.get("Evidence_Name", frame.get("Evidence_Description", "")),
            "Verification_Status": frame.get(status, frame.get("Integrity_Status", "")),
            "Owner": frame.get("Evidence_Owner", frame.get("Collected_By", "")),
        }
    )


def render(records: dict, issues: list) -> None:
    sources = [
        normalize(frame(records, "iso_evidence"), "ISO 27001", "Evidence Status"),
        normalize(frame(records, "audit_evidence"), "Internal Audit", "Verification_Status"),
        normalize(frame(records, "vendor_evidence"), "Vendor Management", "Verification_Status"),
        normalize(frame(records, "incident_evidence"), "Incident Response", "Verification_Status"),
    ]
    evidence = pd.concat([source for source in sources if not source.empty], ignore_index=True)
    metric_row(
        [
            ("Evidence requirements", len(evidence), None, None),
            ("Verified", int(evidence["Verification_Status"].eq("Verified").sum()), None, None),
            (
                "Pending",
                int(
                    evidence["Verification_Status"]
                    .astype(str)
                    .str.contains("Pending", case=False)
                    .sum()
                ),
                None,
                None,
            ),
            (
                "Not collected",
                int(
                    evidence["Verification_Status"]
                    .astype(str)
                    .str.contains("Not Collected|Not Requested", case=False, regex=True)
                    .sum()
                ),
                None,
                None,
            ),
        ]
    )
    bar_distribution(evidence, "Verification_Status", "Evidence verification")
    data_explorer(evidence, "Evidence register")
    st.subheader("Incident Chain of Custody")
    custody_path = resolve_workspace_path("incident_response/chain_of_custody_register.csv")
    data_explorer(
        pd.read_csv(custody_path) if custody_path.exists() else pd.DataFrame(), "Chain of custody"
    )
    st.caption(
        "Hashes and file contents are read only from the workspace; no arbitrary filesystem browsing is provided."
    )
