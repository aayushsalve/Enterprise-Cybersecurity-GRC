"""Date parsing and reporting helpers."""

from __future__ import annotations

from datetime import date, datetime
from typing import Any

import pandas as pd


def parse_datetime(value: Any) -> pd.Timestamp | pd.NaT:
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return pd.NaT
    return pd.to_datetime(value, errors="coerce", utc=True)


def days_until(value: Any, as_of: date | None = None) -> float | None:
    parsed = pd.to_datetime(value, errors="coerce")
    if pd.isna(parsed):
        return None
    if getattr(parsed, "tzinfo", None) is not None:
        parsed = parsed.tz_convert(None)
    today = pd.Timestamp(as_of or date.today()).tz_localize(None)
    return float((parsed.normalize() - today.normalize()).days)


def reporting_period() -> str:
    now = datetime.now().date()
    return f"{now.year}-Q{((now.month - 1) // 3) + 1}"
