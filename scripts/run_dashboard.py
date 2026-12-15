"""Validate and start the local Streamlit dashboard."""

from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    required = ["streamlit", "pandas", "numpy", "plotly", "yaml", "openpyxl", "reportlab"]
    missing = [name for name in required if importlib.util.find_spec(name) is None]
    if missing:
        print(f"Missing dependencies: {', '.join(missing)}")
        print("Run: python -m pip install -r requirements.txt")
        return 1
    print("Validating dashboard configuration and basic data access...")
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "run_grc_health_check.py")],
        cwd=ROOT,
        check=False,
    )
    if result.returncode:
        print("Health check failed. Review the message above before startup.")
        return result.returncode
    print("Launching http://localhost:8501")
    return subprocess.call(
        [
            sys.executable,
            "-m",
            "streamlit",
            "run",
            str(ROOT / "dashboard" / "app.py"),
            "--server.address",
            "127.0.0.1",
        ],
        cwd=ROOT,
    )


if __name__ == "__main__":
    raise SystemExit(main())
