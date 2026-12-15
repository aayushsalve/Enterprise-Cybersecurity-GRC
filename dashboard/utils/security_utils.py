"""Security helpers for paths, exports, and hashes."""

from __future__ import annotations

import hashlib
import re
from pathlib import Path

from dashboard.core.configuration import resolve_workspace_path

SAFE_FILENAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_. -]{0,119}$")


def safe_filename(value: str) -> str:
    name = Path(value).name
    if name != value or not SAFE_FILENAME.fullmatch(name):
        raise ValueError("Unsafe output filename")
    if "\x00" in name:
        raise ValueError("Unsafe output filename")
    return name


def spreadsheet_safe(value: object) -> object:
    if not isinstance(value, str):
        return value
    if value.startswith(("=", "+", "-", "@")):
        return "'" + value
    return value


def sha256_file(path: str | Path) -> str:
    source = resolve_workspace_path(path)
    if not source.is_file():
        raise FileNotFoundError(source)
    digest = hashlib.sha256()
    with source.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def is_workspace_file(path: str | Path) -> bool:
    try:
        resolved = resolve_workspace_path(path)
    except ValueError:
        return False
    return resolved.is_file()
