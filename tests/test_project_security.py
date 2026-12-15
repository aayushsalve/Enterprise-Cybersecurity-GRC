from __future__ import annotations

from pathlib import Path

import pytest

from dashboard.core.configuration import resolve_workspace_path
from dashboard.utils.security_utils import safe_filename, spreadsheet_safe


def test_path_traversal_blocked() -> None:
    with pytest.raises(ValueError):
        resolve_workspace_path("../../../etc/passwd")


def test_spreadsheet_formula_protection() -> None:
    assert spreadsheet_safe('=HYPERLINK("x","y")').startswith("'")


def test_unsafe_output_name_blocked() -> None:
    with pytest.raises(ValueError):
        safe_filename("../release.pdf")


def test_report_paths_stay_in_workspace() -> None:
    path = resolve_workspace_path("reports/generated/security-test.json")
    assert Path.cwd().resolve() in path.parents
