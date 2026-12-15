from __future__ import annotations

from pathlib import Path

from dashboard.core.data_loader import load_all
from dashboard.core.data_validator import validate_records

REQUIRED = [
    "README.md",
    "PROJECT_ROADMAP.md",
    "VERSION",
    "pyproject.toml",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    ".github/workflows/ci.yml",
    ".github/workflows/security.yml",
]


def test_required_release_files_exist() -> None:
    for relative in REQUIRED:
        assert (Path.cwd() / relative).is_file(), relative


def test_registered_datasets_are_valid() -> None:
    records, missing = load_all()
    issues = validate_records(records)
    assert missing == []
    assert issues == []


def test_release_version_is_candidate() -> None:
    version = Path("VERSION").read_text(encoding="utf-8").strip()
    assert version.startswith("1.0.0-rc.")
