"""Organization and governance view."""

from __future__ import annotations

import streamlit as st

from dashboard.components.data_tables import data_explorer
from dashboard.components.metric_cards import metric_row
from dashboard.core.data_loader import discover_markdown
from dashboard.views._common import frame


def render(records: dict, issues: list) -> None:
    org = records.get("organization", {}).get("organization", {})
    project = org.get("project", {})
    metric_row(
        [
            ("Employees", org.get("employee_count", "N/A"), None, "organization.yaml"),
            ("Stakeholders", len(frame(records, "stakeholders")), None, "Phase 2 register"),
            ("RACI activities", len(frame(records, "raci")), None, "Phase 2 matrix"),
        ]
    )
    st.subheader("Organization Profile")
    st.json({"organization": org, "project": project})
    st.subheader("Governance Documents")
    documents = discover_markdown("governance")
    selected = st.selectbox("Document", [path.name for path in documents])
    if selected:
        chosen = next(path for path in documents if path.name == selected)
        st.markdown(chosen.read_text(encoding="utf-8"))
    data_explorer(frame(records, "stakeholders"), "Stakeholder register")
    data_explorer(frame(records, "raci"), "RACI matrix")
