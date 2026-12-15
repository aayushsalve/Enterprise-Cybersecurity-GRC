"""Display and data formatting helpers."""

from __future__ import annotations

from typing import Any

import pandas as pd


def percent(value: Any) -> str:
    if value is None or pd.isna(value):
        return "N/A"
    return f"{float(value):.1f}%"


def integer(value: Any) -> str:
    if value is None or pd.isna(value):
        return "N/A"
    return f"{int(value):,}"


def clean_records(frame: pd.DataFrame) -> pd.DataFrame:
    return frame.where(pd.notna(frame), "")
