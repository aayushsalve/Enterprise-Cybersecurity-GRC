"""Normalize loaded GRC records for analysis."""

from __future__ import annotations

import pandas as pd

DATE_TOKENS = ("Date", "DateTime", "_Date", "_DateTime")
NUMERIC_NAMES = {
    "Likelihood",
    "Impact",
    "Risk Score",
    "Inherent Likelihood",
    "Inherent Impact",
    "Inherent Risk Score",
    "Residual Likelihood",
    "Residual Impact",
    "Residual Risk Score",
    "RTO_Hours",
    "RPO_Hours",
}


def normalize_frame(frame: pd.DataFrame) -> pd.DataFrame:
    result = frame.copy()
    for column in result.columns:
        if column in NUMERIC_NAMES or column.endswith(("_Score", "_Likelihood", "_Impact")):
            result[column] = pd.to_numeric(result[column], errors="coerce")
        elif any(token in column for token in DATE_TOKENS):
            result[column] = pd.to_datetime(result[column], errors="coerce", utc=True)
        else:
            result[column] = result[column].fillna("").astype(str).str.strip()
    return result


def split_references(value: object) -> list[str]:
    if value is None or pd.isna(value):
        return []
    return [part.strip() for part in str(value).split(";") if part.strip()]


def normalized_records(
    records: dict[str, pd.DataFrame | dict],
) -> dict[str, pd.DataFrame | dict]:
    return {
        name: normalize_frame(value) if isinstance(value, pd.DataFrame) else value
        for name, value in records.items()
    }
