from __future__ import annotations

import sys
from datetime import UTC, date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from incident_metrics import (
    continuity_metrics,
    incident_metrics,
    recovery_metrics,
    regulatory_deadline_breaches,
)


def row(**kwargs):
    base = {
        "Incident_ID": "I-1",
        "Estimated_Occurrence_DateTime": "2026-01-01T10:00:00+05:30",
        "Detection_DateTime": "2026-01-01T10:10:00+05:30",
        "Reported_DateTime": "2026-01-01T10:20:00+05:30",
        "Acknowledged_DateTime": "2026-01-01T10:25:00+05:30",
        "Investigation_Start_DateTime": "2026-01-01T10:30:00+05:30",
        "Containment_DateTime": "2026-01-01T11:00:00+05:30",
        "Recovery_DateTime": "2026-01-01T13:00:00+05:30",
        "Closure_DateTime": "2026-01-01T15:00:00+05:30",
        "Severity": "P2 - High",
        "Incident_Category": "Phishing",
        "Affected_Department": "IT Operations",
        "Affected_Asset_ID": "A-1",
        "Incident_Status": "Closed",
    }
    base.update(kwargs)
    return base


def test_incident_time_metrics_and_closure_rate():
    m = incident_metrics([row()])
    assert m["mttd_minutes"] == 10
    assert m["mtta_minutes"] == 5
    assert m["mttr_minutes"] == 10
    assert m["mttc_minutes"] == 35
    assert m["mean_time_to_recover_minutes"] == 120
    assert m["incident_closure_rate"] == 100


def test_missing_timestamp_excluded_from_sample():
    m = incident_metrics([row(Estimated_Occurrence_DateTime="")])
    assert m["mttd_minutes"] == 0 and m["mttd_sample_count"] == 0


def test_invalid_chronology_excluded():
    m = incident_metrics([row(Detection_DateTime="2026-01-01T09:00:00+05:30")])
    assert "I-1" in m["invalid_chronology_or_timestamp_incidents"]
    assert m["mttd_sample_count"] == 0


def test_timezone_handling():
    x = row(
        Estimated_Occurrence_DateTime="2026-01-01T04:00:00+00:00",
        Detection_DateTime="2026-01-01T10:10:00+05:30",
    )
    assert incident_metrics([x])["mttd_minutes"] == 40


def test_regulatory_deadline_calculation():
    rows = [
        {
            "Notification_ID": "N1",
            "Reporting_Deadline": "2026-01-01T10:00:00+00:00",
            "Notification_Status": "Pending Preparation",
        },
        {
            "Notification_ID": "N2",
            "Reporting_Deadline": "2026-12-31T10:00:00+00:00",
            "Notification_Status": "Pending Preparation",
        },
    ]
    assert regulatory_deadline_breaches(rows, datetime(2026, 2, 1, tzinfo=UTC)) == ["N1"]


def test_empty_dataset_metrics():
    assert incident_metrics([])["incident_closure_rate"] == 0
    assert continuity_metrics([])["bia_coverage_percentage"] == 0
    assert recovery_metrics([], [], [])["rto_achievement_rate"] == 0


def test_continuity_and_recovery_metrics():
    bia = [
        {
            "Criticality": "Critical",
            "Recovery_Time_Objective": "4",
            "Recovery_Point_Objective": "1",
            "Maximum_Tolerable_Period_of_Disruption": "8",
        },
        {
            "Criticality": "High",
            "Recovery_Time_Objective": "24",
            "Recovery_Point_Objective": "8",
            "Maximum_Tolerable_Period_of_Disruption": "48",
        },
    ]
    c = continuity_metrics(bia, date(2026, 12, 15), [])
    assert c["total_critical_business_processes"] == 1 and c["bia_coverage_percentage"] == 100
    ro = [{"Asset_ID": "A", "RTO_Hours": "4", "RPO_Hours": "1"}]
    bk = [{"Asset_ID": "A", "Backup_Status": "Verified"}]
    tests = [
        {
            "Asset_ID": "A",
            "Test_Result": "Passed",
            "Target_RTO": "4",
            "Observed_Recovery_Time": "3",
            "Target_RPO": "1",
            "Observed_Data_Loss_Window": "1",
            "Planned_Test_Date": "2027-01-01",
        }
    ]
    r = recovery_metrics(ro, bk, tests, date(2026, 12, 15))
    assert r["rto_achievement_rate"] == 100 and r["rpo_achievement_rate"] == 100
