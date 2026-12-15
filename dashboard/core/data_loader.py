"""Read-only cached access to YAML, CSV, and Markdown project data."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

from dashboard.core.configuration import resolve_workspace_path
from dashboard.core.data_registry import DatasetSpec, discover_datasets


def source_signature(path: Path) -> str:
    stat = path.stat()
    return f"{stat.st_mtime_ns}:{stat.st_size}"


def load_csv(path: str | Path) -> pd.DataFrame:
    resolved = resolve_workspace_path(path)
    if not resolved.is_file():
        return pd.DataFrame()
    signature = source_signature(resolved)
    return _load_csv_cached(resolved.as_posix(), signature).copy(deep=True)


@lru_cache(maxsize=128)
def _load_csv_cached(path: str, signature: str) -> pd.DataFrame:
    del signature
    return pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8-sig")


def load_yaml(path: str | Path) -> dict[str, Any]:
    resolved = resolve_workspace_path(path)
    if not resolved.is_file():
        return {}
    with resolved.open(encoding="utf-8") as stream:
        value = yaml.safe_load(stream)
    return value if isinstance(value, dict) else {}


def load_dataset(spec: DatasetSpec) -> pd.DataFrame | dict[str, Any]:
    path = resolve_workspace_path(spec.path)
    if not path.exists():
        return {} if path.suffix.lower() in {".yaml", ".yml"} else pd.DataFrame()
    if path.suffix.lower() in {".yaml", ".yml"}:
        return load_yaml(path)
    return load_csv(path)


def load_all() -> tuple[dict[str, pd.DataFrame | dict[str, Any]], list[str]]:
    records: dict[str, pd.DataFrame | dict[str, Any]] = {}
    missing: list[str] = []
    for name, spec in discover_datasets().items():
        resolved = resolve_workspace_path(spec.path)
        if not resolved.is_file():
            missing.append(name)
            continue
        try:
            records[name] = load_dataset(spec)
        except (OSError, ValueError, TypeError, pd.errors.ParserError, yaml.YAMLError) as exc:
            missing.append(f"{name}: {type(exc).__name__}")
    return records, missing


def discover_markdown(directory: str) -> list[Path]:
    base = resolve_workspace_path(directory)
    if not base.exists():
        return []
    return sorted(path for path in base.rglob("*.md") if path.is_file())


def clear_cache() -> None:
    _load_csv_cached.cache_clear()
