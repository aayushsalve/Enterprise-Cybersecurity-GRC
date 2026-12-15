"""Command-line GRC report generation."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from dashboard.core.reporting_engine import REPORT_LABELS, generate_report
from dashboard.utils.logging_utils import configure_logging


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--type", choices=REPORT_LABELS, required=True)
    parser.add_argument("--format", choices=["pdf", "xlsx", "csv", "json", "md"], required=True)
    parser.add_argument("--start-date")
    parser.add_argument("--end-date")
    parser.add_argument("--output", type=Path, default=ROOT / "reports/generated")
    args = parser.parse_args(argv)
    logger = configure_logging()
    try:
        path = generate_report(args.type, args.format, args.output)
        logger.info("Generated report %s", path.name)
        print(path)
        return 0
    except Exception as exc:
        logger.exception("Report generation failed")
        print(f"Report generation failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
