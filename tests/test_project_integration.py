from __future__ import annotations

from dashboard.core.data_loader import load_all
from dashboard.core.data_normalizer import normalized_records
from dashboard.core.metrics_engine import executive_metrics


def test_cross_phase_executive_integration() -> None:
    records, missing = load_all()
    assert not missing
    metrics = executive_metrics(normalized_records(records))
    assert metrics["assets"]["total"] == 40
    assert metrics["risks"]["total"] == 32
    assert metrics["vendors"]["total_vendors"] == 24
    assert metrics["incidents"]["total_incidents"] == 25
    assert metrics["recovery"]["assets_with_recovery_objectives"] == 20


def test_corrective_actions_are_normalized_across_sources() -> None:
    from dashboard.core.metrics_engine import corrective_actions

    records, _ = load_all()
    actions = corrective_actions(normalized_records(records))
    assert {"internal_audit", "vendor", "incident"} <= set(actions["Source_Module"])
    assert len(actions) >= 60
