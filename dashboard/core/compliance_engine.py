"""Compliance profile and control analytics."""

from __future__ import annotations

import pandas as pd


def implementation_metrics(controls: pd.DataFrame) -> dict[str, float | int]:
    if controls.empty:
        return {"total": 0, "applicable": 0, "not_applicable": 0, "coverage": 0.0}
    applicable = controls["Applicability"].eq("Applicable")
    assessed = ~controls["Implementation Status"].eq("Not Assessed")
    return {
        "total": len(controls),
        "applicable": int(applicable.sum()),
        "not_applicable": int((~applicable).sum()),
        "coverage": round(100 * int(assessed.sum()) / len(controls), 2) if len(controls) else 0.0,
    }


def profile_coverage(frame: pd.DataFrame) -> dict[str, float]:
    if frame.empty or "Current Implementation Status" not in frame:
        return {}
    return {
        function: round(
            100 * (~group["Current Implementation Status"].eq("Not Assessed")).sum() / len(group),
            2,
        )
        for function, group in frame.groupby("Function")
    }
