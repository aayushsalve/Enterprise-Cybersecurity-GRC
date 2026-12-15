from __future__ import annotations

from dashboard.core.compliance_engine import implementation_metrics, profile_coverage
from dashboard.core.data_loader import load_all, load_csv
from dashboard.core.data_normalizer import normalized_records
from dashboard.core.metrics_engine import executive_metrics


def test_executive_metrics_are_data_driven() -> None:
    records, _ = load_all()
    metrics = executive_metrics(normalized_records(records))
    assert metrics["assets"]["total"] == len(records["assets"])
    assert metrics["risks"]["total"] == len(records["risks"])


def test_iso_metrics_expected_annex_count() -> None:
    metrics = implementation_metrics(load_csv("compliance/iso27001/annex_a_control_register.csv"))
    assert metrics["total"] == 93
    assert metrics["applicable"] == 92
    assert metrics["not_applicable"] == 1


def test_not_assessed_zero_denominator_handling() -> None:
    assert profile_coverage(load_csv("missing.csv")) == {}
    assert implementation_metrics(load_csv("missing.csv"))["coverage"] == 0.0
