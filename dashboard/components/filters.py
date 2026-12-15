"""Reusable dataframe filters."""

from __future__ import annotations

import pandas as pd
import streamlit as st


def select_filter(frame: pd.DataFrame, column: str, label: str, key: str) -> pd.DataFrame:
    if frame.empty or column not in frame.columns:
        return frame
    values = sorted(frame[column].astype(str).replace("", "(blank)").unique())
    selected = st.multiselect(label, values, key=key)
    if not selected:
        return frame
    return frame[frame[column].astype(str).isin(selected)]


def date_filter(frame: pd.DataFrame, column: str, label: str, key: str) -> pd.DataFrame:
    if frame.empty or column not in frame.columns:
        return frame
    values = pd.to_datetime(frame[column], errors="coerce")
    valid = values.dropna()
    if valid.empty:
        return frame
    start, end = valid.min().date(), valid.max().date()
    chosen = st.date_input(label, (start, end), key=key)
    if not isinstance(chosen, tuple) or len(chosen) != 2:
        return frame
    return frame[(values.dt.date >= chosen[0]) & (values.dt.date <= chosen[1]) | values.isna()]


def reset_filters_button() -> None:
    if st.button("Reset page filters"):
        for key in list(st.session_state):
            if key.startswith(("filter-", "search-")):
                del st.session_state[key]
        st.rerun()
