from __future__ import annotations

from pathlib import Path

from dashboard.core.data_loader import load_all
from dashboard.core.reporting_engine import generate_report


def test_risk_to_dashboard_to_report_workflow(tmp_path: Path) -> None:
    records, missing = load_all()
    assert not missing
    report = generate_report("risk", "xlsx", tmp_path, records)
    assert report.exists()
    assert report.stat().st_size > 1000


def test_incident_to_recovery_to_executive_report(tmp_path: Path) -> None:
    records, _ = load_all()
    assert len(records["incidents"]) == 25
    assert len(records["recovery_objectives"]) == 20
    report = generate_report("comprehensive", "json", tmp_path, records)
    assert report.exists()


def test_compliance_to_policy_to_evidence_workflow() -> None:
    records, _ = load_all()
    assert len(records["iso_controls"]) == 93
    assert len(records["nist_current"]) == 66
    assert len(records["policies"]) == 12
