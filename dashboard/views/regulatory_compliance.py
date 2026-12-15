"""Indian regulatory compliance view."""

from __future__ import annotations

import streamlit as st

from dashboard.components.charts import bar_distribution
from dashboard.components.data_tables import data_explorer
from dashboard.components.metric_cards import metric_row
from dashboard.views._common import frame


def render(records: dict, issues: list) -> None:
    obligations = frame(records, "regulations")
    metric_row(
        [
            ("Obligations", len(obligations), None, None),
            ("In force", int(obligations.get("Legal Status", "").eq("In Force").sum()), None, None),
            (
                "Not yet in force",
                int(obligations.get("Legal Status", "").eq("Not Yet In Force").sum()),
                None,
                "Preparation only",
            ),
        ]
    )
    status = (
        st.multiselect(
            "Legal status", sorted(obligations["Legal Status"].unique()), key="filter-legal-status"
        )
        if not obligations.empty
        else []
    )
    assessment = (
        st.multiselect(
            "Assessment status",
            sorted(obligations["Assessment Status"].unique()),
            key="filter-reg-assessment",
        )
        if not obligations.empty
        else []
    )
    filtered = obligations if not status else obligations[obligations["Legal Status"].isin(status)]
    filtered = (
        filtered if not assessment else filtered[filtered["Assessment Status"].isin(assessment)]
    )
    bar_distribution(filtered, "Regulation Name", "Obligations by regulation")
    bar_distribution(filtered, "Legal Status", "Legal commencement status")
    data_explorer(filtered, "Regulatory obligation register")
    st.caption(
        "Not Yet In Force and Conditional rows are readiness inputs, not current statutory compliance failures."
    )
