"""Generate final Phase 12 report artifacts from actual validation results."""

from __future__ import annotations

import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from dashboard.core.reporting_engine import generate_report


def main() -> int:
    subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts/generate_project_statistics.py"),
            "--json",
            str(ROOT / "reports/generated/project_statistics.json"),
        ],
        cwd=ROOT,
        check=False,
    )
    paths = [
        generate_report("comprehensive", "pdf"),
        generate_report("comprehensive", "xlsx"),
        generate_report("executive", "json"),
    ]
    final_pdf = (
        ROOT
        / "reports/generated"
        / f"final_project_report_{date.today().isoformat()}.pdf"
    )
    shutil.copyfile(paths[0], final_pdf)
    paths.append(final_pdf)
    print("\n".join(str(path) for path in paths))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
