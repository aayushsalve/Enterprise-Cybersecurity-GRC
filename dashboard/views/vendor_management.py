"""Vendor risk management view."""

from __future__ import annotations

import streamlit as st

from dashboard.components.charts import bar_distribution
from dashboard.components.data_tables import data_explorer
from dashboard.components.metric_cards import metric_row
from dashboard.core.vendor_engine import vendor_metrics
from dashboard.views._common import frame


def render(records: dict, issues: list) -> None:
    summary = vendor_metrics()
    metric_row(
        [
            ("Vendors", summary["total_vendors"], None, None),
            ("Active", summary["active_vendors"], None, None),
            ("Tier 1", summary["vendors_by_tier"].get("Tier 1", 0), None, None),
            ("Critical-risk vendors", len(summary["critical_risk_vendors"]), None, None),
            ("High/Critical vendors", len(summary["high_risk_vendors"]), None, None),
            ("Overdue assessments", len(summary["overdue_assessments"]), None, None),
        ]
    )
    risks = frame(records, "vendor_risks")
    vendors = frame(records, "vendors")
    left, right = st.columns(2)
    with left:
        bar_distribution(vendors, "Vendor_Tier", "Vendor classification")
        bar_distribution(vendors, "Service_Category", "Vendor service categories")
    with right:
        bar_distribution(risks, "Residual_Risk_Level", "Vendor residual risk")
        bar_distribution(risks, "Risk_Category", "Vendor risk categories")
    selected = st.selectbox("Vendor profile", vendors["Vendor_ID"] if not vendors.empty else [])
    if selected:
        st.json(vendors[vendors["Vendor_ID"].eq(selected)].iloc[0].to_dict())
        data_explorer(risks[risks["Vendor_ID"].eq(selected)], f"Risks for {selected}")
        data_explorer(
            frame(records, "vendor_evidence")[lambda x: x["Vendor_ID"].eq(selected)],
            f"Evidence for {selected}",
        )
        data_explorer(
            frame(records, "fourth_party")[lambda x: x["Primary_Vendor_ID"].eq(selected)],
            f"Fourth parties for {selected}",
        )
    st.caption(
        "Questionnaire responses remain self-reported simulations; evidence verification status governs assurance."
    )
