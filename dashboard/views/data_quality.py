"""Central data-quality dashboard."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from dashboard.components.data_tables import data_explorer
from dashboard.components.metric_cards import metric_row
from dashboard.core.data_registry import discover_datasets


def render(records: dict, issues: list) -> None:
    rows = [issue.as_dict() for issue in issues]
    validation = pd.DataFrame(rows)
    metric_row(
        [
            ("Datasets discovered", len(discover_datasets()), None, None),
            ("Loaded datasets", len(records), None, None),
            (
                "Blocking errors",
                int(validation.get("severity", pd.Series()).eq("error").sum()),
                None,
                None,
            ),
            (
                "Warnings",
                int(validation.get("severity", pd.Series()).eq("warning").sum()),
                None,
                None,
            ),
        ]
    )
    if validation.empty:
        st.success(
            "No registered schema, identifier, date, or cross-reference issues were detected."
        )
    else:
        data_explorer(validation, "Consolidated validation issues")
    st.caption("The dashboard never silently repairs or overwrites source records.")
