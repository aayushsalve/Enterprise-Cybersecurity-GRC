"""NIST CSF 2.0 profiles view."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from dashboard.components.charts import bar_distribution
from dashboard.components.data_tables import data_explorer
from dashboard.core.compliance_engine import profile_coverage
from dashboard.views._common import frame


def render(records: dict, issues: list) -> None:
    current = frame(records, "nist_current")
    target = frame(records, "nist_target")
    coverage = profile_coverage(current)
    if coverage:
        summary = pd.DataFrame(
            {"Function": coverage.keys(), "Assessed outcomes %": coverage.values()}
        )
        st.plotly_chart(
            px.bar(
                summary,
                x="Function",
                y="Assessed outcomes %",
                title="Current Profile assessment coverage",
            ),
            width="stretch",
        )
    cols = st.columns(2)
    with cols[0]:
        bar_distribution(current, "Current Implementation Status", "Current Profile")
    with cols[1]:
        bar_distribution(target, "Desired Implementation Status", "Target Profile")
    data_explorer(current, "Current Profile")
    data_explorer(target, "Target Profile")
    data_explorer(frame(records, "nist_iso_mapping"), "NIST-to-ISO mapping")
    st.caption(
        "No radar maturity score is shown because NIST does not provide an official maturity percentage from these statuses."
    )
