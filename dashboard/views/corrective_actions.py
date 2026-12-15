"""Normalized corrective action view."""

from __future__ import annotations

import streamlit as st

from dashboard.components.charts import bar_distribution
from dashboard.components.data_tables import data_explorer
from dashboard.components.metric_cards import metric_row
from dashboard.core.metrics_engine import corrective_actions
from dashboard.utils.date_utils import days_until


def render(records: dict, issues: list) -> None:
    actions = corrective_actions(records)
    if actions.empty:
        st.warning("No corrective actions are available.")
        return
    actions["Days_Remaining"] = actions["Target_Date"].apply(days_until)
    actions["Overdue"] = actions["Days_Remaining"].apply(
        lambda value: value is not None and value < 0
    )
    metric_row(
        [
            ("Total actions", len(actions), None, None),
            ("Overdue", int(actions["Overdue"].sum()), None, None),
            (
                "Pending verification",
                int(
                    actions["Action_Status"]
                    .astype(str)
                    .str.contains("Pending Verification", case=False)
                    .sum()
                ),
                None,
                None,
            ),
        ]
    )
    source = st.multiselect(
        "Source module", sorted(actions["Source_Module"].unique()), key="filter-capa-source"
    )
    filtered = actions if not source else actions[actions["Source_Module"].isin(source)]
    bar_distribution(filtered, "Action_Status", "Corrective action status")
    bar_distribution(filtered, "Source_Module", "Actions by source module")
    data_explorer(filtered, "Normalized corrective actions")
