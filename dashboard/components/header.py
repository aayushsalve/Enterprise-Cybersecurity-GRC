"""Page header."""

from __future__ import annotations

from datetime import datetime
from html import escape

import streamlit as st

from dashboard.core.configuration import load_config, organization_config
from dashboard.utils.date_utils import reporting_period


def render_header(page: str, refreshed_at: datetime | None = None) -> None:
    config = load_config()
    org = organization_config().get("organization", {})
    page_label = escape(page)
    organization = escape(org.get("name", "XYZ Technologies Pvt. Ltd."))
    environment = escape(config["application"]["environment_label"])
    updated = (refreshed_at or datetime.now()).strftime("%H:%M:%S")
    st.title(page)
    st.markdown(
        '<section class="command-header">'
        '<div class="command-heading">'
        f'<div class="eyebrow"><span class="live-dot"></span>{environment}</div>'
        f'<div class="command-title">{page_label}</div>'
        f'<div class="command-subtitle">{organization} · '
        "Unified cyber governance intelligence</div>"
        "</div>"
        '<div class="command-telemetry">'
        '<div class="telemetry-item"><span>WINDOW</span>'
        f"<strong>{reporting_period()}</strong></div>"
        '<div class="telemetry-item"><span>PLATFORM</span>'
        f"<strong>v{config['application']['version']}</strong></div>"
        '<div class="telemetry-item telemetry-live"><span>SYNC</span>'
        f"<strong>{updated} IST</strong></div>"
        "</div>"
        "</section>",
        unsafe_allow_html=True,
    )
