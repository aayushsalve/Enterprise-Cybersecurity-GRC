"""Common Plotly charts."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

COLORS = {
    "Low": "#2FB344",
    "Medium": "#F2C94C",
    "High": "#F2994A",
    "Critical": "#EB5757",
}


def bar_distribution(
    frame: pd.DataFrame,
    column: str,
    title: str,
    color: str | None = None,
    height: int = 290,
) -> None:
    if frame.empty or column not in frame.columns:
        st.info(f"No data for {title}.")
        return
    counts = frame[column].fillna("Unknown").replace("", "Unknown").value_counts().reset_index()
    counts.columns = [column, "Count"]
    figure = px.bar(counts, x=column, y="Count", color=column, color_discrete_map=COLORS)
    figure.update_traces(
        marker_line_width=0,
        marker_opacity=0.94,
        marker_cornerradius=8,
        hovertemplate="<b>%{x}</b><br>Records: %{y}<extra></extra>",
    )
    figure.update_layout(
        template="plotly_dark",
        height=height,
        xaxis_title=None,
        title={"text": title, "x": 0.01},
        margin={"l": 10, "r": 10, "t": 44, "b": 10},
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"color": "#D9CEE8", "family": "Inter, sans-serif", "size": 11},
        showlegend=False,
        xaxis={"gridcolor": "rgba(255,255,255,0)", "showgrid": False},
        yaxis={"gridcolor": "rgba(192,132,252,0.09)", "zeroline": False},
    )
    st.plotly_chart(figure, width="stretch")


def line_trend(frame: pd.DataFrame, date_column: str, title: str, height: int = 290) -> None:
    if frame.empty or date_column not in frame.columns:
        st.info(f"No data for {title}.")
        return
    dates = pd.to_datetime(frame[date_column], errors="coerce", utc=True).dropna()
    counts = (
        dates.dt.tz_localize(None)
        .dt.to_period("M")
        .astype(str)
        .value_counts()
        .sort_index()
        .reset_index()
    )
    counts.columns = ["Month", "Count"]
    figure = px.line(counts, x="Month", y="Count", markers=True)
    figure.update_traces(
        line_color="#A855F7",
        line_width=3,
        fill="tozeroy",
        fillcolor="rgba(168,85,247,0.16)",
        hovertemplate="<b>%{x}</b><br>Incidents: %{y}<extra></extra>",
    )
    figure.update_layout(
        template="plotly_dark",
        height=height,
        title={"text": title, "x": 0.01},
        margin={"l": 10, "r": 10, "t": 44, "b": 10},
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"color": "#D9CEE8", "family": "Inter, sans-serif", "size": 11},
        xaxis={"gridcolor": "rgba(255,255,255,0)", "showgrid": False},
        yaxis={"gridcolor": "rgba(192,132,252,0.09)", "zeroline": False},
    )
    st.plotly_chart(figure, width="stretch")
