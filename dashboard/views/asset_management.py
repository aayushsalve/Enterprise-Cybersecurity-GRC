"""Asset management view."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from dashboard.components.charts import bar_distribution
from dashboard.components.data_tables import data_explorer
from dashboard.components.metric_cards import metric_row
from dashboard.views._common import frame


def render(records: dict, issues: list) -> None:
    assets = frame(records, "assets")
    metric_row(
        [
            ("Total assets", len(assets), None, None),
            (
                "Critical assets",
                int(assets.get("Business Criticality", pd.Series()).eq("Critical").sum()),
                None,
                None,
            ),
            (
                "Internet-facing",
                int(assets.get("Internet Facing", pd.Series()).eq("Yes").sum()),
                None,
                None,
            ),
            (
                "Personal data",
                int(assets.get("Contains Personal Data", pd.Series()).eq("Yes").sum()),
                None,
                None,
            ),
        ]
    )
    if not assets.empty:
        category = st.multiselect(
            "Asset category", sorted(assets["Asset Category"].unique()), key="filter-asset-category"
        )
        criticality = st.multiselect(
            "Criticality",
            sorted(assets["Business Criticality"].unique()),
            key="filter-asset-criticality",
        )
        filtered = assets[
            (~pd.Series([False] * len(assets)))
            if not category
            else assets["Asset Category"].isin(category)
        ]
        filtered = (
            filtered
            if not criticality
            else filtered[filtered["Business Criticality"].isin(criticality)]
        )
    else:
        filtered = assets
    left, right = st.columns(2)
    with left:
        bar_distribution(filtered, "Asset Category", "Assets by category")
        bar_distribution(filtered, "Department", "Assets by department")
    with right:
        bar_distribution(filtered, "Data Classification", "Assets by classification")
        bar_distribution(filtered, "Lifecycle Status", "Lifecycle distribution")
    data_explorer(filtered, "Asset inventory")
