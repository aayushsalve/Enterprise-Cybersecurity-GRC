"""Page header."""

from __future__ import annotations

from datetime import datetime

import streamlit as st

from dashboard.core.configuration import load_config, organization_config
from dashboard.utils.date_utils import reporting_period


def render_header(page: str, refreshed_at: datetime | None = None) -> None:
    config = load_config()
    org = organization_config().get("organization", {})
    title, brand, period, meta = st.columns([2.2, 2.2, 1.1, 1.5], vertical_alignment="center")
    with title:
        st.markdown(
            f'<div class="eyebrow"><span class="live-dot"></span>{config["application"]["environment_label"]}</div>',
            unsafe_allow_html=True,
        )
        st.title(page)
    with brand:
        st.markdown(
            f'<div class="brand-name">{org.get("name", "XYZ Technologies Pvt. Ltd.")}</div>'
            f'<div class="brand-subtitle">{config["application"]["name"]}</div>',
            unsafe_allow_html=True,
        )
    with period:
        st.caption("Reporting period")
        st.markdown(f"**{reporting_period()}**")
    with meta:
        st.caption("Platform")
        st.markdown(
            f"**v{config['application']['version']}** · {config['application']['timezone']}  "
            f"<span class='refresh-time'>Updated {(refreshed_at or datetime.now()).strftime('%H:%M:%S')}</span>",
            unsafe_allow_html=True,
        )
    st.divider()
