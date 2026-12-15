"""Continuity and disaster-recovery supporting calculations."""

from __future__ import annotations

import pandas as pd


def objective_conflicts(bia: pd.DataFrame, objectives: pd.DataFrame) -> pd.DataFrame:
    if bia.empty or objectives.empty:
        return pd.DataFrame()
    merged = objectives.merge(
        bia[["Business_Process_ID", "Recovery Time Objective", "Recovery_Time_Objective"]]
        if "Recovery Time Objective" in bia.columns
        else bia[["Business_Process_ID", "Recovery_Time_Objective"]],
        on="Business_Process_ID",
        how="left",
    )
    source = (
        "Recovery Time Objective"
        if "Recovery Time Objective" in merged
        else "Recovery_Time_Objective"
    )
    merged["Objective_Conflict"] = pd.to_numeric(
        merged["RTO_Hours"], errors="coerce"
    ) > pd.to_numeric(merged[source], errors="coerce")
    return merged[merged["Objective_Conflict"].fillna(False)]
