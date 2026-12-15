"""Report generation center."""

from __future__ import annotations

import streamlit as st

from dashboard.core.reporting_engine import REPORT_LABELS, generate_report


def render(records: dict, issues: list) -> None:
    st.info(
        "Reports are generated from the current loaded records. Draft, unassessed, and unverified data remains explicitly identified."
    )
    report_type = st.selectbox(
        "Report", REPORT_LABELS, format_func=lambda value: REPORT_LABELS[value]
    )
    output_format = st.selectbox("Format", ["pdf", "xlsx", "csv", "json", "md"])
    if st.button("Generate report", type="primary"):
        try:
            path = generate_report(report_type, output_format, records=records)
            st.success(f"Generated {path.name}")
            st.download_button("Download generated report", path.read_bytes(), file_name=path.name)
        except (OSError, ValueError, ImportError) as exc:
            st.error(f"Report generation failed: {type(exc).__name__}: {exc}")
