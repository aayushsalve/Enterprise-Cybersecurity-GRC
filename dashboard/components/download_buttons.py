"""Safe Streamlit downloads."""

from __future__ import annotations

import json

import pandas as pd
import streamlit as st

from dashboard.utils.security_utils import safe_filename, spreadsheet_safe


def dataframe_download(frame: pd.DataFrame, label: str, key: str) -> None:
    safe = frame.map(spreadsheet_safe)
    st.download_button(
        label,
        safe.to_csv(index=False).encode("utf-8"),
        file_name=safe_filename(f"{key}.csv"),
        mime="text/csv",
        key=key,
    )


def json_download(value: object, label: str, key: str) -> None:
    st.download_button(
        label,
        json.dumps(value, indent=2, default=str).encode("utf-8"),
        file_name=safe_filename(f"{key}.json"),
        mime="application/json",
        key=key,
    )
