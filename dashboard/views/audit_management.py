"""Internal audit view."""

from __future__ import annotations

from dashboard.components.charts import bar_distribution
from dashboard.components.data_tables import data_explorer
from dashboard.components.metric_cards import metric_row
from dashboard.core.audit_engine import audit_metrics
from dashboard.views._common import frame


def render(records: dict, issues: list) -> None:
    checks = frame(records, "audit_checks")
    findings = frame(records, "audit_findings")
    metrics = audit_metrics(checks, findings)
    metric_row(
        [
            ("Audit checks", metrics["checks"], None, None),
            ("Assessed", metrics["assessed"], None, None),
            ("Unassessed", metrics["unassessed"], None, None),
            ("Open findings", metrics["open_findings"], None, None),
            ("Closed findings", metrics["closed_findings"], None, None),
        ]
    )
    bar_distribution(findings, "Severity", "Findings by severity")
    bar_distribution(findings, "Finding_Classification", "Findings by classification")
    data_explorer(checks, "Audit checklist")
    data_explorer(findings, "Audit findings")
    data_explorer(frame(records, "audit_evidence"), "Audit evidence")
