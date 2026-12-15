"""Business continuity and BIA view."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from dashboard.components.charts import bar_distribution
from dashboard.components.data_tables import data_explorer
from dashboard.components.metric_cards import metric_row
from dashboard.views._common import frame


def render(records: dict, issues: list) -> None:
    bia = frame(records, "bia")
    metric_row(
        [
            ("Processes", len(bia), None, None),
            ("Critical", int(bia.get("Criticality", pd.Series()).eq("Critical").sum()), None, None),
            (
                "BIA with RTO",
                int(bia.get("Recovery_Time_Objective", pd.Series()).astype(str).ne("").sum()),
                None,
                None,
            ),
            ("Exercises", len(frame(records, "bc_exercises")), None, None),
        ]
    )
    bar_distribution(bia, "Criticality", "Business process criticality")
    if not bia.empty:
        chart = bia.copy()
        chart["RTO_Hours"] = pd.to_numeric(chart["Recovery_Time_Objective"], errors="coerce")
        chart["RPO_Hours"] = pd.to_numeric(chart["Recovery_Point_Objective"], errors="coerce")
        fig = px.bar(
            chart,
            x="Business_Process_Name",
            y=["RTO_Hours", "RPO_Hours"],
            barmode="group",
            title="RTO and RPO comparison",
        )
        fig.update_layout(template="plotly_dark", xaxis_tickangle=-45)
        st.plotly_chart(fig, width="stretch")
    data_explorer(bia, "BIA register")
    data_explorer(frame(records, "dependencies"), "Business dependencies")
    data_explorer(frame(records, "bc_exercises"), "Continuity exercise schedule")
