"""Streamlit entry point for the Enterprise Cybersecurity GRC Platform."""

from __future__ import annotations

from datetime import datetime
from importlib import import_module

import streamlit as st

from dashboard.components.header import render_header
from dashboard.components.sidebar import render_top_navigation
from dashboard.core.configuration import load_config, resolve_workspace_path
from dashboard.core.data_loader import clear_cache, load_all
from dashboard.core.data_normalizer import normalized_records
from dashboard.core.data_validator import validate_records
from dashboard.utils.logging_utils import configure_logging

PAGES = {
    "Executive Dashboard": "executive_overview",
    "Organization and Governance": "governance",
    "Asset Management": "asset_management",
    "Enterprise Risk Management": "risk_management",
    "ISO 27001": "iso27001_compliance",
    "NIST CSF 2.0": "nist_csf_compliance",
    "Indian Regulatory Compliance": "regulatory_compliance",
    "Security Policies": "policy_management",
    "Internal Audit": "audit_management",
    "Corrective Actions": "corrective_actions",
    "Vendor Risk Management": "vendor_management",
    "Incident Response": "incident_response",
    "Evidence Management": "evidence_management",
    "Business Continuity": "business_continuity",
    "Disaster Recovery": "disaster_recovery",
    "Reporting Center": "reporting_center",
    "Data Quality": "data_quality",
}


def load_context() -> tuple[dict, list, datetime]:
    records, missing = load_all()
    issues = validate_records(records)
    normalized = normalized_records(records)
    for item in missing:
        st.session_state.setdefault("missing_datasets", []).append(item)
    return normalized, issues, datetime.now()


def main() -> None:
    logger = configure_logging()
    st.set_page_config(
        page_title="XYZ Enterprise Cybersecurity GRC Platform",
        page_icon=":material/shield:",
        layout="wide",
        initial_sidebar_state="collapsed",
    )
    load_config()
    css_path = resolve_workspace_path("dashboard/assets/styles.css")
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)
    logger.info("Dashboard startup")
    if "grc_context" not in st.session_state:
        st.session_state.grc_context = load_context()
    records, issues, refreshed = st.session_state.grc_context
    selected, refresh = render_top_navigation(len(issues))
    if refresh:
        clear_cache()
        st.session_state.grc_context = load_context()
        st.rerun()
    render_header(selected, refreshed)
    try:
        module = import_module(f"dashboard.views.{PAGES[selected]}")
        module.render(records, issues)
    except Exception as exc:
        logger.exception("Page rendering failed")
        st.error(f"The {selected} page could not be rendered: {type(exc).__name__}: {exc}")
        st.caption("Other pages and source datasets remain available.")
    st.divider()
    st.caption(
        "XYZ Technologies Pvt. Ltd. — Educational GRC simulation for a fictional organization."
    )


if __name__ == "__main__":
    main()
