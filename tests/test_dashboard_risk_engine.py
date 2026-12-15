from __future__ import annotations

import pandas as pd

from dashboard.core.risk_engine import classify, heatmap_cells


def test_risk_classification_boundaries() -> None:
    assert classify(1, 1) == (1, "Low")
    assert classify(1, 5) == (5, "Medium")
    assert classify(2, 5) == (10, "High")
    assert classify(4, 5) == (20, "Critical")


def test_heatmap_aggregates_count_not_score() -> None:
    frame = pd.DataFrame(
        {
            "Inherent Likelihood": [3, 3, 2],
            "Inherent Impact": [4, 4, 5],
        }
    )
    cells = heatmap_cells(frame, "Inherent")
    count = cells[(cells["Likelihood"] == 3) & (cells["Impact"] == 4)]["Risk Count"].iloc[0]
    assert count == 2


def test_residual_calculation_independent() -> None:
    frame = pd.DataFrame(
        {
            "Residual Likelihood": [2, 4],
            "Residual Impact": [3, 5],
        }
    )
    cells = heatmap_cells(frame, "Residual")
    assert len(cells) == 2
