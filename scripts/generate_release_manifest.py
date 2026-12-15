"""Generate a controlled release manifest for the current local workspace."""

from __future__ import annotations

import hashlib
import json
import platform
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from generate_project_statistics import collect

EXCLUDED_PARTS = {
    ".git",
    ".venv",
    "__pycache__",
    ".pytest_cache",
    ".ruff_cache",
    "generated",
    "logs",
}
SELECTED = [
    "README.md",
    "LICENSE",
    "CHANGELOG.md",
    "VERSION",
    "requirements.txt",
    "pyproject.toml",
    "config/dashboard_config.yaml",
    "dashboard/app.py",
    "scripts/final_project_validation.py",
    "scripts/generate_grc_report.py",
]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    stats = collect()
    validation = ROOT / "reports/generated/final_validation.json"
    security = ROOT / "reports/generated/security_assessment.json"
    manifest = {
        "project": "Enterprise Cybersecurity GRC Assessment & Management Framework",
        "version": (ROOT / "VERSION").read_text(encoding="utf-8").strip(),
        "python": platform.python_version(),
        "statistics": stats,
        "validation": json.loads(validation.read_text(encoding="utf-8"))
        if validation.exists()
        else "Not generated",
        "security_assessment": json.loads(security.read_text(encoding="utf-8"))
        if security.exists()
        else "Not generated",
        "artifacts": [
            {"path": relative, "sha256": digest(ROOT / relative)}
            for relative in SELECTED
            if (ROOT / relative).is_file()
        ],
        "excluded": sorted(EXCLUDED_PARTS),
        "repository": {
            "url": "https://github.com/aayushsalve/Enterprise-Cybersecurity-GRC",
            "default_branch": "main",
            "remote_validation": "Published; CI and security workflows passed.",
        },
        "known_limitations": [
            "Local educational simulation; not a production multi-user GRC platform.",
            "Passing remote portfolio CI does not verify production authentication, hosting, or operations.",
            "Generated reports and logs are excluded from the manifest.",
        ],
    }
    output = ROOT / "reports/generated/release_manifest.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
