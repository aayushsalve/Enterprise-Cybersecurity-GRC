"""Enterprise risk management view."""

from __future__ import annotations

import streamlit as st

from dashboard.components.charts import bar_distribution
from dashboard.components.data_tables import data_explorer
from dashboard.components.metric_cards import metric_row
from dashboard.components.risk_heatmap import render_heatmap
from dashboard.core.risk_engine import classify, risk_metrics
from dashboard.views._common import frame


def render(records: dict, issues: list) -> None:
    risks = frame(records, "risks")
    metrics = risk_metrics(risks)
    metric_row(
        [
            ("Total risks", metrics["total"], None, None),
            ("Critical", metrics["critical"], None, None),
            ("High", metrics["high"], None, None),
            ("Medium", metrics["medium"], None, None),
            ("Low", metrics["low"], None, None),
            ("Open", metrics["open"], None, None),
        ]
    )
    left, right = st.columns(2)
    with left:
        render_heatmap(risks, "Inherent", "inherent-heatmap")
    with right:
        render_heatmap(risks, "Residual", "residual-heatmap")
    bar_distribution(risks, "Risk Category", "Risk category distribution")
    st.subheader("Hypothetical Risk Calculator")
    st.caption(
        "Results are not written to the enterprise risk register and require independent residual-risk justification."
    )
    il, ii, rl, ri = st.columns(4)
    inherent_l = il.selectbox("Inherent likelihood", range(1, 6), key="risk-il")
    inherent_i = ii.selectbox("Inherent impact", range(1, 6), key="risk-ii")
    residual_l = rl.selectbox("Residual likelihood", range(1, 6), key="risk-rl")
    residual_i = ri.selectbox("Residual impact", range(1, 6), key="risk-ri")
    justification = st.text_area("Residual risk justification", key="risk-justification")
    inherent_score, inherent_level = classify(inherent_l, inherent_i)
    residual_score, residual_level = classify(residual_l, residual_i)
    metric_row(
        [
            ("Inherent score", inherent_score, inherent_level, None),
            ("Residual score", residual_score, residual_level, None),
            ("Score reduction", inherent_score - residual_score, None, "Hypothetical only"),
        ]
    )
    if not justification.strip():
        st.warning(
            "Provide independent evidence-based justification before using any residual-risk result."
        )
    data_explorer(risks, "Enterprise risk register")
