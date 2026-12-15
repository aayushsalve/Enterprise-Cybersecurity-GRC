"""Interactive 5x5 risk heatmap."""

from __future__ import annotations

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from dashboard.core.risk_engine import heatmap_cells


def render_heatmap(frame: pd.DataFrame, prefix: str, key: str) -> None:
    matrix = np.zeros((5, 5), dtype=int)
    cells = heatmap_cells(frame, prefix)
    for row in cells.itertuples(index=False):
        matrix[int(row.Impact) - 1, int(row.Likelihood) - 1] = int(row._2)
    colors = np.array([[int((i + 1) * (j + 1)) for j in range(5)] for i in range(5)])
    color_scale = [
        [0.0, "#2FB344"],
        [0.16, "#2FB344"],
        [0.17, "#F2C94C"],
        [0.36, "#F2C94C"],
        [0.37, "#F2994A"],
        [0.64, "#F2994A"],
        [0.65, "#EB5757"],
        [1.0, "#EB5757"],
    ]
    figure = go.Figure(
        go.Heatmap(
            z=colors,
            x=list(range(1, 6)),
            y=list(range(1, 6)),
            text=matrix,
            texttemplate="%{text}",
            customdata=matrix,
            colorscale=color_scale,
            showscale=False,
            hovertemplate="Likelihood %{x}<br>Impact %{y}<br>Risk count %{customdata}<extra></extra>",
        )
    )
    figure.update_layout(
        title=f"{prefix} Risk Heatmap",
        template="plotly_dark",
        xaxis_title="Likelihood",
        yaxis_title="Impact",
    )
    st.plotly_chart(figure, width="stretch", key=key)
    st.caption("Cell labels show the number of registered risks, not the risk score.")
