"""ISO/IEC 27001 assessment view."""

from __future__ import annotations

from dashboard.components.charts import bar_distribution
from dashboard.components.data_tables import data_explorer
from dashboard.components.metric_cards import metric_row
from dashboard.core.compliance_engine import implementation_metrics
from dashboard.views._common import frame


def render(records: dict, issues: list) -> None:
    controls = frame(records, "iso_controls")
    clauses = frame(records, "iso_clauses")
    metrics = implementation_metrics(controls)
    metric_row(
        [
            ("Annex A controls", metrics["total"], None, "Expected: 93"),
            ("Applicable", metrics["applicable"], None, None),
            ("Not applicable", metrics["not_applicable"], None, None),
            (
                "Assessment coverage",
                f"{metrics['coverage']:.1f}%",
                None,
                "Not evidence of certification",
            ),
        ]
    )
    bar_distribution(controls, "Implementation Status", "Control implementation status")
    bar_distribution(controls, "Control Category", "Control category distribution")
    bar_distribution(clauses, "Assessment Status", "Clause assessment coverage")
    data_explorer(controls, "Statement of Applicability / Annex A explorer")
