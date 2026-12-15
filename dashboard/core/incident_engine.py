"""Incident, continuity, and DR metric adapter."""

from __future__ import annotations

from datetime import date

from scripts.incident_metrics import (
    continuity_metrics,
    incident_metrics,
    recovery_metrics,
)


def incident_summary(rows: list[dict], as_of: date | None = None, **filters) -> dict:
    return incident_metrics(rows, as_of=as_of, **filters)


def continuity_summary(bia, exercises, as_of: date | None = None):
    return continuity_metrics(bia, as_of=as_of, exercise=exercises)


def recovery_summary(objectives, backups, tests, as_of: date | None = None):
    return recovery_metrics(objectives, backups, tests, as_of)
