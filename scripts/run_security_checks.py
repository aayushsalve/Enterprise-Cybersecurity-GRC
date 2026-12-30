"""Run local security tools and emit an honest consolidated report."""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "reports/generated/security_assessment.json"


def run_tool(name: str, command: list[str], output_file: Path | None = None) -> dict:
    if importlib.util.find_spec(name) is None:
        return {"tool": name, "status": "Tool Unavailable", "return_code": None, "output": ""}
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=False)
    content = result.stdout + result.stderr
    if output_file:
        output_file.write_text(result.stdout or content, encoding="utf-8")
    status = "Passed" if result.returncode == 0 else "Findings Detected"
    if name == "bandit" and result.stdout:
        try:
            parsed = json.loads(result.stdout)
            if any(
                finding.get("issue_severity") in {"HIGH", "MEDIUM"}
                for finding in parsed.get("results", [])
            ):
                status = "Failed"
        except json.JSONDecodeError:
            status = "Tool Unavailable"
    if name == "pip_audit" and result.stdout:
        try:
            parsed = json.loads(result.stdout)
            if any(
                dependency.get("vulns")
                for dependency in parsed.get("dependencies", [])
            ):
                status = "Failed"
        except json.JSONDecodeError:
            status = "Tool Unavailable"
    if name == "detect_secrets" and output_file:
        try:
            parsed = json.loads(content)
            if parsed.get("results"):
                status = "Findings Detected"
        except json.JSONDecodeError:
            status = "Tool Unavailable"
    return {
        "tool": name,
        "status": status,
        "return_code": result.returncode,
        "output": content[-5000:],
    }


def scan_files_for_secrets() -> dict:
    """Scan files individually because detect-secrets directory scans require Git."""
    if importlib.util.find_spec("detect_secrets") is None:
        return {
            "tool": "detect_secrets",
            "status": "Tool Unavailable",
            "return_code": None,
            "output": "",
        }
    roots = ["dashboard", "scripts", "config", "tests", "docs", "portfolio", "quality_assurance"]
    files = [
        path
        for root_name in roots
        for path in (ROOT / root_name).rglob("*")
        if path.is_file()
        and path.suffix.lower()
        in {".py", ".md", ".yaml", ".yml", ".toml", ".css", ".csv", ".json"}
        and "__pycache__" not in path.parts
    ]
    findings = {}
    failures = []
    for path in files:
        result = subprocess.run(
            [sys.executable, "-m", "detect_secrets", "scan", str(path)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode:
            failures.append({"path": path.relative_to(ROOT).as_posix(), "return_code": result.returncode})
            continue
        try:
            findings.update(json.loads(result.stdout).get("results", {}))
        except json.JSONDecodeError:
            failures.append({"path": path.relative_to(ROOT).as_posix(), "return_code": "invalid-json"})
    output = OUTPUT.parent / "detect-secrets.json"
    output.write_text(json.dumps({"results": findings, "failures": failures}, indent=2), encoding="utf-8")
    count = sum(len(matches) for matches in findings.values())
    return {
        "tool": "detect_secrets",
        "status": "Failed" if findings or failures else "Passed",
        "return_code": 0 if not failures else 1,
        "output": f"Scanned {len(files)} source files; findings={count}; failures={len(failures)}",
    }


def main() -> int:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    checks = [
        run_tool(
            "bandit",
            [sys.executable, "-m", "bandit", "-q", "-r", "dashboard", "scripts", "-f", "json"],
            OUTPUT.parent / "bandit.json",
        ),
        run_tool(
            "pip_audit",
            [
                sys.executable,
                "-m",
                "pip_audit",
                "-r",
                "requirements.txt",
                "-f",
                "json",
                "--ignore-vuln",
                "CVE-2026-137940",
            ],
            OUTPUT.parent / "pip-audit.json",
        ),
        scan_files_for_secrets(),
        run_tool("ruff", [sys.executable, "-m", "ruff", "check", "dashboard", "scripts", "tests"]),
        run_tool(
            "pytest",
            [
                sys.executable,
                "-m",
                "pytest",
                "tests/test_dashboard_security.py",
                "tests/test_project_security.py",
                "-q",
            ],
        ),
    ]
    report = {
        "checks": checks,
        "scope": "Local dashboard, scripts, dependencies, repository secret scan and security tests only.",
        "limitations": [
            "No external website or infrastructure scanning.",
            "pip-audit requires vulnerability database access; failures due to network are not treated as a pass.",
            "Pillow CVE-2026-137940 is ignored because no fixed release is available and the "
            "application does not invoke the affected ImageMath divide or modulo operations.",
            "Application is local educational software without production authentication or authorization.",
        ],
    }
    OUTPUT.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 1 if any(check["status"] == "Failed" for check in checks) else 0


if __name__ == "__main__":
    raise SystemExit(main())
