"""Reusable enterprise risk calculations."""

from __future__ import annotations

import pandas as pd

from scripts.risk_calculator import calculate_risk_score


def classify(likelihood: int, impact: int) -> tuple[int, str]:
    return calculate_risk_score(likelihood, impact)


def heatmap_cells(frame: pd.DataFrame, prefix: str) -> pd.DataFrame:
    likelihood = pd.to_numeric(frame.get(f"{prefix} Likelihood"), errors="coerce")
    impact = pd.to_numeric(frame.get(f"{prefix} Impact"), errors="coerce")
    valid = pd.DataFrame({"Likelihood": likelihood, "Impact": impact}).dropna()
    counts = valid.groupby(["Impact", "Likelihood"]).size().reset_index(name="Risk Count")
    return counts


def risk_metrics(frame: pd.DataFrame) -> dict[str, int]:
    residual = frame.get("Residual Risk Level", pd.Series(dtype=str))
    status = frame.get("Risk Status", pd.Series(dtype=str))
    return {
        "total": len(frame),
        "critical": int(residual.eq("Critical").sum()),
        "high": int(residual.eq("High").sum()),
        "medium": int(residual.eq("Medium").sum()),
        "low": int(residual.eq("Low").sum()),
        "open": int((~status.astype(str).str.contains("Closed", case=False)).sum()),
    }
