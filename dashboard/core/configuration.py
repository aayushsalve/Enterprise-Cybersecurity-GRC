"""Application configuration and safe project path resolution."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any

import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CONFIG = PROJECT_ROOT / "config" / "dashboard_config.yaml"


@lru_cache(maxsize=2)
def load_config(path: Path = DEFAULT_CONFIG) -> dict[str, Any]:
    path = resolve_workspace_path(path)
    with path.open(encoding="utf-8") as stream:
        data = yaml.safe_load(stream)
    if not isinstance(data, dict):
        raise TypeError("Dashboard configuration must be a mapping")
    return data


def resolve_workspace_path(path: str | Path) -> Path:
    candidate = Path(path)
    if not candidate.is_absolute():
        candidate = PROJECT_ROOT / candidate
    resolved = candidate.resolve()
    root = PROJECT_ROOT.resolve()
    if resolved != root and root not in resolved.parents:
        raise ValueError(f"Path is outside project workspace: {path}")
    return resolved


def organization_config() -> dict[str, Any]:
    config = load_config()
    path = resolve_workspace_path(config["application"]["organization_config"])
    with path.open(encoding="utf-8") as stream:
        data = yaml.safe_load(stream)
    if not isinstance(data, dict):
        raise TypeError("Organization configuration must be a mapping")
    return data
