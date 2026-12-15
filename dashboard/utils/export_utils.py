"""Safe dataframe and report export helpers."""

from __future__ import annotations

from copy import copy
from pathlib import Path

import pandas as pd

from dashboard.core.configuration import (
    load_config,
    resolve_workspace_path,
)
from dashboard.utils.security_utils import safe_filename, spreadsheet_safe


def report_output_path(filename: str) -> Path:
    config = load_config()
    name = safe_filename(filename)
    directory = resolve_workspace_path(config["reports"]["output_directory"])
    directory.mkdir(parents=True, exist_ok=True)
    destination = (directory / name).resolve()
    if directory.resolve() not in destination.parents:
        raise ValueError("Report output escapes controlled directory")
    return destination


def safe_workbook_frames(frames: dict[str, pd.DataFrame]) -> dict[str, pd.DataFrame]:
    return {name[:31]: frame.map(spreadsheet_safe) for name, frame in frames.items()}


def write_excel(path: Path, frames: dict[str, pd.DataFrame], summary: dict) -> Path:
    safe = safe_workbook_frames(frames)
    with pd.ExcelWriter(path, engine="openpyxl") as writer:
        pd.DataFrame(
            [{"Metric": str(key), "Value": str(value)} for key, value in summary.items()]
        ).to_excel(writer, sheet_name="Summary", index=False)
        for sheet, frame in safe.items():
            frame.to_excel(writer, sheet_name=sheet, index=False)
            ws = writer.sheets[sheet]
            ws.freeze_panes = "A2"
            ws.auto_filter.ref = ws.dimensions
            for cell in ws[1]:
                font = copy(cell.font)
                font.bold = True
                cell.font = font
            for column in ws.columns:
                length = min(60, max(len(str(cell.value or "")) for cell in column) + 2)
                ws.column_dimensions[column[0].column_letter].width = length
    return path
