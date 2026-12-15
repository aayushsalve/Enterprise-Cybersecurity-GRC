"""Vendor metrics using the existing vendor calculator."""

from __future__ import annotations

from datetime import date

from dashboard.core.configuration import PROJECT_ROOT
from scripts.vendor_risk_calculator import build_summary


def vendor_metrics(as_of: date | None = None) -> dict:
    return build_summary(PROJECT_ROOT / "vendor_management", as_of)
