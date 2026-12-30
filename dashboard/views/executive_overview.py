"""Executive cybersecurity overview."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from dashboard.components.charts import bar_distribution, line_trend
from dashboard.components.metric_cards import metric_row
from dashboard.core.alert_engine import generate_alerts
from dashboard.core.metrics_engine import executive_metrics
from dashboard.views._common import frame


def render(records: dict, issues: list) -> None:
    metrics = executive_metrics(records)
    risk = metrics["risks"]
    audit = metrics["audit"]
    vendor = metrics["vendors"]
    incident = metrics["incidents"]
    st.markdown(
        '<div class="hero-strip"><div class="hero-orb"><span></span></div>'
        '<div class="hero-copy"><span class="hero-kicker">Decision intelligence / live simulation</span>'
        "<strong>Cyber risk, <em>in focus.</em></strong>"
        "<span>Prioritize the signals that matter across risk, assurance, vendors, incidents and resilience.</span>"
        '<div class="hero-rail"><span>40 ASSETS</span><i></i>'
        "<span>32 RISKS</span><i></i><span>24 VENDORS</span><i></i><span>25 INCIDENTS</span></div>"
        '</div><div class="hero-chips">'
        "<span><b>●</b> PROJECT DATA LIVE</span><span>SIMULATED</span><span>NO ASSURANCE CLAIMS</span>"
        "</div></div>",
        unsafe_allow_html=True,
    )
    metric_row(
        [
            ("Registered assets", metrics["assets"]["total"], None, "Actual inventory rows"),
            (
                "Critical assets",
                metrics["assets"]["critical"],
                None,
                "Business Criticality = Critical",
            ),
            ("Enterprise risks", risk["total"], None, "Phase 4 register"),
            (
                "High + Critical residual",
                risk["high"] + risk["critical"],
                None,
                "Current residual risk",
            ),
            ("Open audit findings", audit["open_findings"], None, "Simulated findings"),
            (
                "Critical/high-risk vendors",
                len(vendor["high_risk_vendors"]),
                None,
                "Distinct vendors",
            ),
            ("Active incidents", incident["open_incidents"], None, "Not Closed/False Positive"),
            (
                "Critical business processes",
                metrics["continuity"]["total_critical_business_processes"],
                None,
                "BIA records",
            ),
        ]
    )
    st.markdown(
        '<div class="section-heading"><span>Operational pulse</span>'
        "<small>Current distribution from source registers</small></div>",
        unsafe_allow_html=True,
    )
    left, right = st.columns([1.15, 0.85], gap="medium")
    with left:
        with st.container(border=True):
            bar_distribution(
                frame(records, "risks"),
                "Residual Risk Level",
                "Enterprise residual risk",
                height=310,
            )
        with st.container(border=True):
            bar_distribution(
                frame(records, "vendor_risks"),
                "Residual_Risk_Level",
                "Vendor residual risk",
                height=310,
            )
    with right:
        with st.container(border=True):
            bar_distribution(
                frame(records, "incidents"), "Severity", "Incident severity", height=310
            )
        with st.container(border=True):
            line_trend(
                frame(records, "incidents"),
                "Reported_DateTime",
                "Monthly incident trend",
                height=310,
            )
    audit_col, action_col = st.columns(2, gap="medium")
    with audit_col, st.container(border=True):
        bar_distribution(frame(records, "audit_findings"), "Severity", "Audit findings by severity")
    with action_col, st.container(border=True):
        bar_distribution(frame(records, "audit_capa"), "Action_Status", "Corrective action status")
    st.markdown(
        '<div class="section-heading"><span>Decision queue</span>'
        "<small>Highest-priority records requiring review</small></div>",
        unsafe_allow_html=True,
    )
    attention = [
        (item["Alert_Title"], item["Source_Record_ID"], item["Responsible_Owner"])
        for item in generate_alerts(records)
    ]
    overdue = vendor.get("overdue_assessments", [])
    if overdue:
        attention.append(("Overdue vendor assessment", ", ".join(overdue), "Vendor Manager Role"))
    if incident.get("incident_response_target_breaches"):
        attention.append(
            (
                "Response target breaches",
                ", ".join(incident["incident_response_target_breaches"]),
                "Incident Commander",
            )
        )
    actions = frame(records, "audit_capa")
    if not actions.empty:
        attention.append(("Open corrective actions", str(len(actions)), "Multiple owners"))
    if attention:
        st.dataframe(
            pd.DataFrame(
                attention, columns=["Priority item", "Source record(s)", "Responsible owner"]
            ).head(20),
            width="stretch",
            hide_index=True,
        )
    else:
        st.info("No current attention records were detected.")
    st.caption(
        "No overall compliance or security score is displayed because the underlying evidence is incomplete and heterogeneous."
    )
