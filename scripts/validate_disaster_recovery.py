"""Validate disaster recovery objectives, backups, tests, and validation checks."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "disaster_recovery"


def read(p):
    if not p.is_file():
        return [], [f"missing {p}"]
    with p.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f)), []


def unique(rows, field, errors):
    c = Counter(r.get(field, "") for r in rows)
    for x, n in c.items():
        if not x or n > 1:
            errors.append(f"duplicate or missing {field} {x}")


def validate(dir=D, as_of=None):
    errors = []
    asof = as_of or date.today()
    files = [
        "recovery_objectives_register.csv",
        "backup_register.csv",
        "disaster_recovery_test_register.csv",
        "recovery_validation_checklist.csv",
    ]
    data = {}
    for f in files:
        data[f], e = read(dir / f)
        errors += e
    if errors:
        return errors, {}
    ro = data["recovery_objectives_register.csv"]
    bk = data["backup_register.csv"]
    tests = data["disaster_recovery_test_register.csv"]
    checks = data["recovery_validation_checklist.csv"]
    assets, e = read(ROOT / "asset_management/asset_inventory.csv")
    proc, e2 = read(ROOT / "business_continuity/critical_business_processes.csv")
    vendors, e3 = read(ROOT / "vendor_management/vendor_inventory.csv")
    errors += e + e2 + e3
    aids = {r["Asset ID"] for r in assets}
    pids = {r["Business_Process_ID"] for r in proc}
    vids = {r["Vendor_ID"] for r in vendors}
    for rows, f in [
        (ro, "Recovery_Objective_ID"),
        (bk, "Backup_ID"),
        (tests, "DR_Test_ID"),
        (checks, "Validation_Check_ID"),
    ]:
        unique(rows, f, errors)
    for r in ro:
        if r["Asset_ID"] not in aids or r["Business_Process_ID"] not in pids:
            errors.append(f"{r['Recovery_Objective_ID']}: invalid asset/process")
        if r["Vendor_ID"] and r["Vendor_ID"] not in vids:
            errors.append(f"{r['Recovery_Objective_ID']}: invalid Vendor_ID")
        try:
            rto = float(r["RTO_Hours"])
            rpo = float(r["RPO_Hours"])
            if rto <= 0 or rpo <= 0:
                errors.append(f"{r['Recovery_Objective_ID']}: RTO/RPO must be positive")
        except ValueError:
            errors.append(f"{r['Recovery_Objective_ID']}: invalid RTO/RPO")
        try:
            if (
                date.fromisoformat(r["Next_Test_Date"]) <= asof
                and r["Validation_Status"] == "Not Tested"
            ):
                pass
        except ValueError:
            errors.append(f"{r['Recovery_Objective_ID']}: invalid Next_Test_Date")
    for r in bk:
        if r["Asset_ID"] not in aids:
            errors.append(f"{r['Backup_ID']}: invalid Asset_ID")
        if r["Backup_Status"] in {"Verified", "Successful"} and (
            not r["Last_Restore_Test_Date"] or not r["Verification_Evidence_ID"]
        ):
            errors.append(f"{r['Backup_ID']}: unsupported verification")
    for r in tests:
        if r["Asset_ID"] not in aids:
            errors.append(f"{r['DR_Test_ID']}: invalid Asset_ID")
        try:
            date.fromisoformat(r["Planned_Test_Date"])
        except ValueError:
            errors.append(f"{r['DR_Test_ID']}: invalid Planned_Test_Date")
        if r["Test_Result"] not in {
            "Not Conducted",
            "Passed",
            "Failed",
            "Partially Passed",
            "Cancelled",
        }:
            errors.append(f"{r['DR_Test_ID']}: invalid Test_Result")
        if r["Test_Result"] in {"Passed", "Failed", "Partially Passed"} and (
            not r["Actual_Test_Date"]
            or not r["Evidence_ID"]
            or not r["Observed_Recovery_Time"]
            or not r["Observed_Data_Loss_Window"]
        ):
            errors.append(f"{r['DR_Test_ID']}: unsupported test result")
    for r in checks:
        if r["Asset_ID"] not in aids:
            errors.append(f"{r['Validation_Check_ID']}: invalid Asset_ID")
    return errors, {
        "objectives": len(ro),
        "backups": len(bk),
        "tests": len(tests),
        "checklist": len(checks),
    }


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--directory", type=Path, default=D)
    p.add_argument("--as-of")
    a = p.parse_args(argv)
    try:
        d = date.fromisoformat(a.as_of) if a.as_of else date.today()
    except ValueError:
        print("invalid --as-of")
        return 1
    e, m = validate(a.directory, d)
    print("Disaster Recovery Validation Report")
    print(json.dumps(m, indent=2))
    if e:
        print(f"Status: FAILED ({len(e)})")
        [print("ERROR:", x) for x in e]
        return 1
    print("Status: PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
