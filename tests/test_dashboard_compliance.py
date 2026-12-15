from __future__ import annotations

import pandas as pd

from dashboard.core.audit_engine import audit_metrics
from dashboard.core.compliance_engine import implementation_metrics, profile_coverage


def test_compliance_applicability_and_implementation() -> None:
    controls = pd.DataFrame(
        {
            "Applicability": ["Applicable", "Not Applicable", "Applicable"],
            "Implementation Status": ["Not Assessed", "Not Assessed", "Partially Implemented"],
        }
    )
    metrics = implementation_metrics(controls)
    assert metrics["applicable"] == 2
    assert metrics["not_applicable"] == 1
    assert round(metrics["coverage"], 1) == 33.3


def test_nist_not_assessed_handling() -> None:
    profile = pd.DataFrame(
        {
            "Function": ["Govern", "Govern", "Protect"],
            "Current Implementation Status": [
                "Not Assessed",
                "Partially Implemented",
                "Not Assessed",
            ],
        }
    )
    assert profile_coverage(profile) == {"Govern": 50.0, "Protect": 0.0}


def test_audit_open_findings() -> None:
    checks = pd.DataFrame({"Assessment_Status": ["Not Assessed", "Conforming"]})
    findings = pd.DataFrame({"Finding_Status": ["Open", "Closed"]})
    metrics = audit_metrics(checks, findings)
    assert metrics["assessed"] == 1
    assert metrics["open_findings"] == 1
