"""Disaster recovery view."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from dashboard.components.charts import bar_distribution
from dashboard.components.data_tables import data_explorer
from dashboard.components.metric_cards import metric_row
from dashboard.core.incident_engine import recovery_summary
from dashboard.views._common import frame


def render(records: dict, issues: list) -> None:
    objectives = frame(records, "recovery_objectives")
    backups = frame(records, "backups")
    tests = frame(records, "dr_tests")
    metrics = recovery_summary(
        objectives.to_dict(orient="records"),
        backups.to_dict(orient="records"),
        tests.to_dict(orient="records"),
    )
    metric_row(
        [
            ("Recovery assets", metrics["assets_with_recovery_objectives"], None, None),
            ("Backup coverage", f"{metrics['backup_requirement_coverage']:.1f}%", None, None),
            ("Backup verified", f"{metrics['backup_verification_coverage']:.1f}%", None, None),
            ("DR test coverage", f"{metrics['disaster_recovery_test_coverage']:.1f}%", None, None),
            ("RTO achievement", f"{metrics['rto_achievement_rate']:.1f}%", None, None),
            ("RPO achievement", f"{metrics['rpo_achievement_rate']:.1f}%", None, None),
        ]
    )
    left, right = st.columns(2)
    with left:
        bar_distribution(backups, "Backup_Status", "Backup status")
    with right:
        bar_distribution(tests, "Test_Result", "DR test result")
    if not tests.empty:
        chart = tests[tests["Test_Result"].ne("Not Conducted")].copy()
        if not chart.empty:
            chart["Target_RTO"] = pd.to_numeric(chart["Target_RTO"], errors="coerce")
            chart["Observed_Recovery_Time"] = pd.to_numeric(
                chart["Observed_Recovery_Time"], errors="coerce"
            )
            st.plotly_chart(
                px.bar(
                    chart,
                    x="DR_Test_ID",
                    y=["Target_RTO", "Observed_Recovery_Time"],
                    barmode="group",
                    title="Target vs observed RTO",
                ),
                width="stretch",
            )
    data_explorer(objectives, "Recovery objectives")
    data_explorer(backups, "Backup requirements")
    data_explorer(tests, "DR tests")
