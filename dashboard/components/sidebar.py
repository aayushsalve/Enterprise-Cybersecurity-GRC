"""Compact top navigation for the dashboard."""

from __future__ import annotations

import streamlit as st

SECTIONS = {
    "Overview": ["Executive Dashboard", "Organization and Governance"],
    "Risk and Assets": ["Asset Management", "Enterprise Risk Management"],
    "Compliance": [
        "ISO 27001",
        "NIST CSF 2.0",
        "Indian Regulatory Compliance",
        "Security Policies",
    ],
    "Assurance": ["Internal Audit", "Corrective Actions", "Evidence Management"],
    "Third-Party Security": ["Vendor Risk Management"],
    "Security Operations": ["Incident Response"],
    "Resilience": ["Business Continuity", "Disaster Recovery"],
    "Administration and Reporting": ["Reporting Center", "Data Quality"],
}


def render_top_navigation(data_errors: int = 0) -> tuple[str, bool]:
    """Render one top navigation bar and return the selected page."""
    st.markdown(
        '<div class="nav-shell"><div class="nav-product">'
        '<span class="nav-mark"><span>G</span></span>'
        '<span><b>GRC</b> / SIGNAL</span></div>'
        '<div class="nav-signal"><i></i> SYSTEMS NOMINAL · 17 MODULES</div></div>',
        unsafe_allow_html=True,
    )
    nav, page_select, status, action = st.columns(
        [1.35, 2.5, 1.25, 0.75], vertical_alignment="center"
    )
    with nav:
        section = st.selectbox(
            "Module group",
            list(SECTIONS),
            key="top-nav-section",
            label_visibility="collapsed",
        )
    with page_select:
        page = st.selectbox(
            "Dashboard page",
            SECTIONS[section],
            key="top-nav-page",
            label_visibility="collapsed",
        )
    with status:
        if data_errors:
            st.caption(f"Data quality: {data_errors} issue(s)")
        else:
            st.caption("Data status: validated")
    with action:
        refresh = st.button("Refresh", icon=":material/refresh:", width="stretch")
    return page, refresh


def render_sidebar(data_errors: int = 0) -> tuple[str, bool]:
    """Backward-compatible alias for existing callers and tests."""
    return render_top_navigation(data_errors)
