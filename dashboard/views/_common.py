"""Shared page helpers."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from dashboard.core.configuration import resolve_workspace_path


def frame(records: dict, name: str) -> pd.DataFrame:
    value = records.get(name, pd.DataFrame())
    return value if isinstance(value, pd.DataFrame) else pd.DataFrame()


def warning_empty(frame: pd.DataFrame, source: str) -> bool:
    if frame.empty:
        st.warning(
            f"{source} is unavailable or has no rows. Other dashboard modules remain available."
        )
        return True
    return False


def document_viewer(path: str, label: str) -> None:
    try:
        source = resolve_workspace_path(path)
        if not source.is_file():
            st.warning(f"{label} is unavailable: {path}")
            return
        with st.expander(label):
            st.markdown(source.read_text(encoding="utf-8"))
    except ValueError as exc:
        st.error(str(exc))
