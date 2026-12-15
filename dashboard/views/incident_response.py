"""Incident response and investigation view."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from dashboard.components.charts import bar_distribution, line_trend
from dashboard.components.data_tables import data_explorer
from dashboard.components.metric_cards import metric_row
from dashboard.core.incident_engine import incident_summary
from dashboard.views._common import frame


def render(records: dict, issues: list) -> None:
    incidents = frame(records, "incidents")
    metrics = incident_summary(incidents.to_dict(orient="records"))
    metric_row(
        [
            ("Total incidents", metrics["total_incidents"], None, None),
            ("Active", metrics["open_incidents"], None, None),
            ("Closed", metrics["closed_incidents"], None, None),
            ("MTTD min", metrics["mttd_minutes"], f"n={metrics['mttd_sample_count']}", None),
            ("MTTA min", metrics["mtta_minutes"], f"n={metrics['mtta_sample_count']}", None),
            ("MTTC min", metrics["mttc_minutes"], f"n={metrics['mttc_sample_count']}", None),
        ]
    )
    bar_distribution(incidents, "Severity", "Incident severity")
    bar_distribution(incidents, "Incident_Category", "Incident categories")
    line_trend(incidents, "Reported_DateTime", "Monthly incident trend")
    selected = st.selectbox(
        "Incident investigation", incidents["Incident_ID"] if not incidents.empty else []
    )
    if selected:
        st.json(incidents[incidents["Incident_ID"].eq(selected)].iloc[0].to_dict())
        timeline = frame(records, "incident_timeline")
        timeline = timeline[timeline["Incident_ID"].eq(selected)].copy()
        timeline["Event_DateTime"] = pd.to_datetime(
            timeline["Event_DateTime"], errors="coerce", utc=True
        )
        if not timeline.empty:
            fig = px.scatter(
                timeline,
                x="Event_DateTime",
                y="Event_Category",
                color="Confidence_Level",
                hover_data=["Event_Description"],
                title="Incident timeline",
            )
            fig.update_layout(template="plotly_dark")
            st.plotly_chart(fig, width="stretch")
        data_explorer(
            frame(records, "incident_evidence")[lambda x: x["Incident_ID"].eq(selected)],
            f"Evidence for {selected}",
        )
        data_explorer(
            frame(records, "incident_notifications")[lambda x: x["Incident_ID"].eq(selected)],
            f"Notifications for {selected}",
        )
        data_explorer(
            frame(records, "incident_capa")[lambda x: x["Incident_ID"].eq(selected)],
            f"Corrective actions for {selected}",
        )
    st.caption(
        "Mean times exclude missing or chronologically invalid pairs and display their valid sample count."
    )
