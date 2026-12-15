"""Searchable, paginated, exportable data tables."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from dashboard.components.download_buttons import dataframe_download


def data_explorer(frame: pd.DataFrame, label: str, max_rows: int = 500) -> pd.DataFrame:
    st.subheader(label)
    if frame.empty:
        st.info("No records are available for the selected source and filters.")
        return frame
    search = st.text_input("Search records", key=f"search-{label}")
    result = frame
    if search:
        mask = result.astype(str).apply(
            lambda row: row.str.contains(search, case=False, regex=False).any(), axis=1
        )
        result = result[mask]
    page_size = st.selectbox("Rows per page", [25, 50, 100, 250], index=0, key=f"size-{label}")
    pages = max(1, (len(result) + page_size - 1) // page_size)
    page = st.number_input("Page", 1, pages, 1, key=f"page-{label}")
    start = (int(page) - 1) * page_size
    visible = result.iloc[start : start + page_size]
    st.caption(f"{len(result):,} matching record(s)")
    st.dataframe(visible, width="stretch", hide_index=True)
    dataframe_download(result.head(max_rows), label=f"{label} CSV", key=f"download-{label}")
    return result
