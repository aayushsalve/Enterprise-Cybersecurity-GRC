"""Audit, evidence, and corrective-action analytics."""

from __future__ import annotations

import pandas as pd


def audit_metrics(checks: pd.DataFrame, findings: pd.DataFrame) -> dict[str, int]:
    status = checks.get("Assessment_Status", pd.Series(dtype=str))
    finding_status = findings.get("Finding_Status", pd.Series(dtype=str))
    return {
        "checks": len(checks),
        "assessed": int((status != "Not Assessed").sum()),
        "unassessed": int((status == "Not Assessed").sum()),
        "open_findings": int(finding_status.ne("Closed").sum()),
        "closed_findings": int(finding_status.eq("Closed").sum()),
    }
