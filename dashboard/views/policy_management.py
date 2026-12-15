"""Policy management view."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from dashboard.components.charts import bar_distribution
from dashboard.components.data_tables import data_explorer
from dashboard.components.metric_cards import metric_row
from dashboard.views._common import frame


def render(records: dict, issues: list) -> None:
    policies = frame(records, "policies")
    exceptions = frame(records, "policy_exceptions")
    acknowledgements = frame(records, "policy_acknowledgements")
    metric_row(
        [
            ("Policies", len(policies), None, None),
            (
                "Draft",
                int(policies.get("Policy Status", pd.Series()).eq("Draft").sum()),
                None,
                None,
            ),
            (
                "Approved",
                int(policies.get("Policy Status", pd.Series()).eq("Approved").sum()),
                None,
                None,
            ),
            ("Exceptions", len(exceptions), None, "Simulated examples remain unapproved"),
        ]
    )
    bar_distribution(policies, "Policy Status", "Policy status")
    data_explorer(policies, "Policy register")
    data_explorer(exceptions, "Policy exceptions")
    data_explorer(acknowledgements, "Policy acknowledgements")
    data_explorer(frame(records, "policy_mapping"), "Policy-control mapping")
    st.warning(
        "No Draft policy or example exception is treated as approved, acknowledged, or implemented."
    )
