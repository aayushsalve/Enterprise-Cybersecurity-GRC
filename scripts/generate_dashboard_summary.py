"""Generate the machine-readable executive dashboard summary."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from dashboard.core.data_loader import load_all
from dashboard.core.data_normalizer import normalized_records
from dashboard.core.metrics_engine import executive_metrics


def main() -> int:
    records, missing = load_all()
    summary = executive_metrics(normalized_records(records))
    summary["missing_datasets"] = missing
    output = ROOT / "reports/generated/dashboard_summary.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(summary, indent=2, default=str), encoding="utf-8")
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
