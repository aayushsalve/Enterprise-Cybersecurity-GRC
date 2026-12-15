from __future__ import annotations

from pathlib import Path

from dashboard.core.data_loader import load_all
from dashboard.core.reporting_engine import generate_report


def test_json_report_generation(tmp_path: Path) -> None:
    records, _ = load_all()
    path = generate_report("executive", "json", tmp_path, records)
    assert path.exists()
    assert path.suffix == ".json"


def test_markdown_and_csv_report_generation(tmp_path: Path) -> None:
    records, _ = load_all()
    assert generate_report("risk", "md", tmp_path, records).exists()
    assert generate_report("risk", "csv", tmp_path, records).exists()


def test_pdf_and_excel_report_generation(tmp_path: Path) -> None:
    records, _ = load_all()
    assert generate_report("executive", "pdf", tmp_path, records).stat().st_size > 1000
    assert generate_report("risk", "xlsx", tmp_path, records).stat().st_size > 1000
