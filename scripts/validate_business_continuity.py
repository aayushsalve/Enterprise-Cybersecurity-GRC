"""Validate BIA, critical process, dependency, and continuity exercise data."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "business_continuity"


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


def validate(dir=D):
    errors = []
    files = [
        "business_impact_register.csv",
        "critical_business_processes.csv",
        "business_dependency_register.csv",
        "business_continuity_exercise_register.csv",
    ]
    data = {}
    for f in files:
        data[f], e = read(dir / f)
        errors += e
    if errors:
        return errors, {}
    bia = data["business_impact_register.csv"]
    proc = data["critical_business_processes.csv"]
    dep = data["business_dependency_register.csv"]
    ex = data["business_continuity_exercise_register.csv"]
    assets, e = read(ROOT / "asset_management/asset_inventory.csv")
    vendors, e2 = read(ROOT / "vendor_management/vendor_inventory.csv")
    risks, e3 = read(ROOT / "risk_management/risk_register.csv")
    errors += e + e2 + e3
    aids = {r["Asset ID"] for r in assets}
    vids = {r["Vendor_ID"] for r in vendors}
    rids = {r["Risk ID"] for r in risks}
    for rows, f in [
        (bia, "BIA_ID"),
        (proc, "Business_Process_ID"),
        (dep, "Dependency_ID"),
        (ex, "BC_Exercise_ID"),
    ]:
        unique(rows, f, errors)
    pids = {r["Business_Process_ID"] for r in proc}
    for r in bia:
        if r["Business_Process_ID"] not in pids:
            errors.append(f"{r['BIA_ID']}: invalid Business_Process_ID")
        try:
            mtpd = float(r["Maximum_Tolerable_Period_of_Disruption"])
            rto = float(r["Recovery_Time_Objective"])
            rpo = float(r["Recovery_Point_Objective"])
            if min(mtpd, rto, rpo) <= 0 or rto >= mtpd:
                errors.append(f"{r['BIA_ID']}: inconsistent MTPD/RTO/RPO")
        except ValueError:
            errors.append(f"{r['BIA_ID']}: invalid recovery values")
    for r in proc:
        if r["Supporting_Asset_ID"] not in aids:
            errors.append(f"{r['Business_Process_ID']}: invalid Supporting_Asset_ID")
        if r["Supporting_Vendor_ID"] and r["Supporting_Vendor_ID"] not in vids:
            errors.append(f"{r['Business_Process_ID']}: invalid Supporting_Vendor_ID")
    for r in dep:
        if r["Business_Process_ID"] not in pids:
            errors.append(f"{r['Dependency_ID']}: invalid Business_Process_ID")
        if r["Enterprise_Risk_ID"] not in rids:
            errors.append(f"{r['Dependency_ID']}: invalid Enterprise_Risk_ID")
        if r["Vendor_ID"] and r["Vendor_ID"] not in vids:
            errors.append(f"{r['Dependency_ID']}: invalid Vendor_ID")
    for r in ex:
        if r["Business_Process_ID"] not in pids:
            errors.append(f"{r['BC_Exercise_ID']}: invalid process")
        try:
            date.fromisoformat(r["Planned_Date"])
        except ValueError:
            errors.append(f"{r['BC_Exercise_ID']}: invalid Planned_Date")
        if r["Exercise_Status"] not in {"Planned - Not Conducted", "Completed", "Cancelled"}:
            errors.append(f"{r['BC_Exercise_ID']}: invalid status")
    return errors, {
        "bia": len(bia),
        "critical_processes": sum(r["Criticality"] == "Critical" for r in bia),
        "dependencies": len(dep),
        "exercises": len(ex),
    }


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--directory", type=Path, default=D)
    a = p.parse_args(argv)
    e, m = validate(a.directory)
    print("Business Continuity Validation Report")
    print(json.dumps(m, indent=2))
    if e:
        print(f"Status: FAILED ({len(e)})")
        [print("ERROR:", x) for x in e]
        return 1
    print("Status: PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
