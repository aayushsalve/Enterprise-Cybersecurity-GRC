"""Validate Phase 10 incident response registers and cross-references."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "incident_response"


def read(path, header=None):
    if not path.is_file():
        return [], [f"missing {path}"]
    with path.open(encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        fields = r.fieldnames or []
        if header and fields != header:
            return [], [f"{path.name}: invalid header"]
        return list(r), []


def parse(v):
    if not v:
        return None
    x = datetime.fromisoformat(v)
    if not x.tzinfo:
        raise ValueError("timezone missing")
    return x


def uniq(rows, field, errors, label):
    c = Counter(r.get(field, "") for r in rows)
    for x, n in c.items():
        if not x or n > 1:
            errors.append(f"{label}: duplicate or missing {field} {x}")


def validate(dir=D):
    errors = []
    files = [
        "incident_register.csv",
        "digital_evidence_register.csv",
        "chain_of_custody_register.csv",
        "incident_timeline.csv",
        "incident_notification_register.csv",
        "incident_corrective_action_register.csv",
    ]
    data = {}
    for f in files:
        data[f], e = read(dir / f)
        errors += e
    if errors:
        return errors, {}
    inc = data["incident_register.csv"]
    ev = data["digital_evidence_register.csv"]
    coc = data["chain_of_custody_register.csv"]
    tl = data["incident_timeline.csv"]
    note = data["incident_notification_register.csv"]
    capa = data["incident_corrective_action_register.csv"]
    assets, _ = read(ROOT / "asset_management/asset_inventory.csv")
    risks, _ = read(ROOT / "risk_management/risk_register.csv")
    vendors, _ = read(ROOT / "vendor_management/vendor_inventory.csv")
    _policies, _ = read(ROOT / "policies/policy_register.csv")
    aids = {r["Asset ID"] for r in assets}
    rids = {r["Risk ID"] for r in risks}
    vids = {r["Vendor_ID"] for r in vendors}
    iids = {r["Incident_ID"] for r in inc}
    eids = {r["Evidence_ID"] for r in ev}
    for rows, field in [
        (inc, "Incident_ID"),
        (ev, "Evidence_ID"),
        (coc, "Custody_ID"),
        (tl, "Timeline_Event_ID"),
        (note, "Notification_ID"),
        (capa, "Incident_CAPA_ID"),
    ]:
        uniq(rows, field, errors, field)
    allowed_status = {
        "Reported",
        "Under Triage",
        "Under Investigation",
        "Contained",
        "Eradicated",
        "Recovering",
        "Pending Review",
        "Closed",
        "False Positive",
    }
    allowed_sev = {"P1 - Critical", "P2 - High", "P3 - Medium", "P4 - Low"}
    fields = [
        "Estimated_Occurrence_DateTime",
        "Detection_DateTime",
        "Reported_DateTime",
        "Acknowledged_DateTime",
        "Investigation_Start_DateTime",
        "Containment_DateTime",
        "Eradication_DateTime",
        "Recovery_DateTime",
        "Closure_DateTime",
    ]
    for r in inc:
        iid = r["Incident_ID"]
        if r["Severity"] not in allowed_sev:
            errors.append(f"{iid}: invalid Severity")
        if r["Incident_Status"] not in allowed_status:
            errors.append(f"{iid}: invalid Incident_Status")
        if r["Affected_Asset_ID"] not in aids:
            errors.append(f"{iid}: invalid Affected_Asset_ID")
        if r["Enterprise_Risk_ID"] not in rids:
            errors.append(f"{iid}: invalid Enterprise_Risk_ID")
        if r["Vendor_ID"] and r["Vendor_ID"] not in vids:
            errors.append(f"{iid}: invalid Vendor_ID")
        vals = {}
        for f in fields:
            try:
                vals[f] = parse(r.get(f, ""))
            except ValueError:
                errors.append(f"{iid}: invalid {f}")
        non = [vals.get(f) for f in fields if vals.get(f)]
        if any(non[i + 1] < non[i] for i in range(len(non) - 1)):
            errors.append(f"{iid}: invalid chronology")
        if r["Simulation_Flag"] != "Simulated":
            errors.append(f"{iid}: missing Simulation_Flag")
        if r["Incident_Status"] == "Closed" and (
            not r.get("Closure_DateTime") or not r.get("Recovery_DateTime")
        ):
            errors.append(f"{iid}: unsupported closure")
    for r in ev:
        if r["Incident_ID"] not in iids:
            errors.append(f"{r['Evidence_ID']}: invalid Incident_ID")
        if r["Source_Asset_ID"] not in aids:
            errors.append(f"{r['Evidence_ID']}: invalid Source_Asset_ID")
        if r["Verification_Status"] in {"Verified"} and (
            not r["Collected_By"] or not r["Collection_DateTime"]
        ):
            errors.append(f"{r['Evidence_ID']}: unsupported verification")
        try:
            parse(r["Collection_DateTime"])
        except ValueError:
            errors.append(f"{r['Evidence_ID']}: invalid Collection_DateTime")
    for r in coc:
        if r["Evidence_ID"] not in eids or r["Incident_ID"] not in iids:
            errors.append(f"{r['Custody_ID']}: invalid evidence/incident reference")
        if r["Integrity_Verification_Status"] == "Verified" and (
            not r["Hash_Before_Transfer"] or not r["Hash_After_Transfer"]
        ):
            errors.append(f"{r['Custody_ID']}: unsupported integrity verification")
    for r in tl:
        if r["Incident_ID"] not in iids or r["Asset_ID"] not in aids:
            errors.append(f"{r['Timeline_Event_ID']}: invalid incident/asset")
        if r["Evidence_ID"] and r["Evidence_ID"] not in eids:
            errors.append(f"{r['Timeline_Event_ID']}: invalid Evidence_ID")
        try:
            parse(r["Event_DateTime"])
        except ValueError:
            errors.append(f"{r['Timeline_Event_ID']}: invalid event timestamp")
    for iid in iids:
        es = [r for r in tl if r["Incident_ID"] == iid]
        vals = []
        try:
            vals = [parse(r["Event_DateTime"]) for r in es]
        except ValueError:
            continue
        if vals != sorted(vals):
            errors.append(f"{iid}: timeline is not chronological")
    for r in note:
        if r["Incident_ID"] not in iids:
            errors.append(f"{r['Notification_ID']}: invalid Incident_ID")
        if r["Notification_Status"] == "Submitted" and (
            not r["Notification_DateTime"] or not r["Reference_Number"]
        ):
            errors.append(f"{r['Notification_ID']}: unsupported regulatory submission")
        try:
            parse(r["Reporting_Trigger_DateTime"])
            parse(r["Reporting_Deadline"])
        except ValueError:
            errors.append(f"{r['Notification_ID']}: invalid reporting date")
    for r in capa:
        if r["Incident_ID"] not in iids:
            errors.append(f"{r['Incident_CAPA_ID']}: invalid Incident_ID")
        if r["Verification_Evidence_ID"] not in eids:
            errors.append(f"{r['Incident_CAPA_ID']}: invalid evidence")
        if r["Closure_Status"] in {"Closed", "Approved"} and not r["Completion_Date"]:
            errors.append(f"{r['Incident_CAPA_ID']}: unsupported closure")
    capa_incidents = {r["Incident_ID"] for r in capa}
    for r in inc:
        if r["Incident_Status"] == "Closed" and r["Incident_ID"] not in capa_incidents:
            errors.append(f"{r['Incident_ID']}: closed incident has no corrective action")
    return errors, {
        "incidents": len(inc),
        "evidence": len(ev),
        "timeline": len(tl),
        "notifications": len(note),
        "capa": len(capa),
    }


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--audit-dir", type=Path, default=D)
    a = p.parse_args(argv)
    e, m = validate(a.audit_dir)
    print("Incident Response Validation Report")
    print(json.dumps(m, indent=2))
    if e:
        print(f"Status: FAILED ({len(e)})")
        [print("ERROR:", x) for x in e]
        return 1
    print("Status: PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
