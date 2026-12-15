from __future__ import annotations

import pytest
import yaml

from dashboard.core.configuration import resolve_workspace_path
from dashboard.utils.security_utils import safe_filename, spreadsheet_safe


def test_path_traversal_rejected() -> None:
    with pytest.raises(ValueError):
        resolve_workspace_path("../../secrets.txt")


def test_unsafe_filename_rejected() -> None:
    with pytest.raises(ValueError):
        safe_filename("../report.pdf")


@pytest.mark.parametrize("value", ["=1+1", "+cmd", "-cmd", "@SUM(A1:A2)"])
def test_spreadsheet_formula_injection_protected(value: str) -> None:
    assert spreadsheet_safe(value).startswith("'")


def test_safe_yaml_loading() -> None:
    value = yaml.safe_load("application:\n  name: test\n")
    assert value["application"]["name"] == "test"


def test_unauthorized_absolute_file_rejected() -> None:
    with pytest.raises(ValueError):
        resolve_workspace_path("C:/Windows/System32/drivers/etc/hosts")
