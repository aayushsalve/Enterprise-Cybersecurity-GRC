"""Metric cards."""

from __future__ import annotations

import streamlit as st


def metric_row(metrics: list[tuple[str, object, str | None, str | None]]) -> None:
    if not metrics:
        return
    column_count = min(4, len(metrics))
    rows = [metrics[index : index + column_count] for index in range(0, len(metrics), column_count)]
    for row in rows:
        columns = st.columns(column_count, gap="small")
        for index, (column, (label, value, delta, help_text)) in enumerate(zip(columns, row, strict=False)):
            accent = ["blue", "cyan", "violet", "orange"][index % 4]
            with column, st.container(border=True):
                st.markdown(
                    f'<div class="metric-accent metric-accent-{accent}"></div>',
                    unsafe_allow_html=True,
                )
                st.metric(label, value, delta=delta, help=help_text)
