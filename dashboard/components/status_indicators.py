"""Textual status badges."""

from __future__ import annotations

import streamlit as st


def status_notice(status: str, text: str) -> None:
    normalized = status.lower()
    if any(word in normalized for word in ("critical", "failed", "nonconforming", "breached")):
        st.error(f"{status}: {text}")
    elif any(word in normalized for word in ("high", "partial", "warning", "pending")):
        st.warning(f"{status}: {text}")
    elif any(word in normalized for word in ("verified", "conforming", "completed", "approved")):
        st.success(f"{status}: {text}")
    else:
        st.info(f"{status}: {text}")
