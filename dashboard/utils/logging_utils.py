"""Rotating application logging."""

from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler

from dashboard.core.configuration import (
    load_config,
    resolve_workspace_path,
)


def configure_logging() -> logging.Logger:
    config = load_config()
    log_dir = resolve_workspace_path(config["logging"]["directory"])
    log_dir.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("grc_dashboard")
    if logger.handlers:
        return logger
    logger.setLevel(getattr(logging, config["logging"]["level"].upper()))
    handler = RotatingFileHandler(
        log_dir / "dashboard.log",
        maxBytes=int(config["logging"]["max_bytes"]),
        backupCount=int(config["logging"]["backup_count"]),
        encoding="utf-8",
    )
    handler.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | %(message)s"))
    logger.addHandler(handler)
    return logger
