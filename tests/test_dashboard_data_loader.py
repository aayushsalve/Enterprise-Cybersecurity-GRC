from __future__ import annotations

from pathlib import Path

import pandas as pd

from dashboard.core.data_loader import clear_cache, load_csv, load_yaml
from dashboard.core.data_registry import discover_datasets


def test_loads_real_registered_csv() -> None:
    frame = load_csv("asset_management/asset_inventory.csv")
    assert not frame.empty
    assert "Asset ID" in frame.columns


def test_missing_dataset_returns_empty_frame() -> None:
    assert load_csv("missing/dashboard.csv").empty


def test_dataset_discovery_has_all_major_domains() -> None:
    specs = discover_datasets()
    assert len(specs) >= 56
    assert {"assets", "risks", "vendors", "incidents", "bia", "recovery_objectives"} <= set(specs)


def test_yaml_configuration_loading() -> None:
    config = load_yaml("config/dashboard_config.yaml")
    assert config["application"]["timezone"] == "Asia/Kolkata"


def test_cache_refresh_uses_modified_signature(tmp_path: Path) -> None:
    project_file = Path("dashboard/core/__pycache_test_refresh.csv")
    project_file.write_text("ID,Value\n1,old\n", encoding="utf-8")
    try:
        clear_cache()
        first = load_csv(project_file)
        project_file.write_text("ID,Value\n1,new\n2,next\n", encoding="utf-8")
        second = load_csv(project_file)
        assert len(first) == 1
        assert len(second) == 2
    finally:
        project_file.unlink(missing_ok=True)
        clear_cache()


def test_invalid_date_normalization_is_coerced() -> None:
    from dashboard.core.data_normalizer import normalize_frame

    frame = normalize_frame(pd.DataFrame({"Next_Review_Date": ["not-a-date"]}))
    assert pd.isna(frame.loc[0, "Next_Review_Date"])
