from __future__ import annotations

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_incident_response import validate


def mutate(tmp, name, fn):
    import shutil

    d = tmp / "incident_response"
    shutil.copytree(ROOT / "incident_response", d)
    p = d / name
    with p.open(encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        fields = r.fieldnames
        rows = list(r)
    fn(rows)
    with p.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    return d


def test_repository_incident_data_valid():
    e, m = validate()
    assert e == []
    assert m["incidents"] >= 25


def test_duplicate_incident_id(tmp_path):
    d = mutate(
        tmp_path, "incident_register.csv", lambda r: r[1].update(Incident_ID=r[0]["Incident_ID"])
    )
    assert any("duplicate" in x for x in validate(d)[0])


def test_invalid_severity(tmp_path):
    d = mutate(tmp_path, "incident_register.csv", lambda r: r[0].update(Severity="Severe"))
    assert any("invalid Severity" in x for x in validate(d)[0])


def test_invalid_asset_reference(tmp_path):
    d = mutate(
        tmp_path, "incident_register.csv", lambda r: r[0].update(Affected_Asset_ID="XYZ-NOT-REAL")
    )
    assert any("invalid Affected_Asset_ID" in x for x in validate(d)[0])


def test_invalid_timestamp(tmp_path):
    d = mutate(
        tmp_path, "incident_register.csv", lambda r: r[0].update(Detection_DateTime="01-01-2026")
    )
    assert any("invalid Detection_DateTime" in x for x in validate(d)[0])


def test_unsupported_closure(tmp_path):
    d = mutate(
        tmp_path,
        "incident_register.csv",
        lambda r: r[0].update(Incident_Status="Closed", Closure_DateTime=""),
    )
    assert any("unsupported closure" in x for x in validate(d)[0])


def test_unsupported_evidence_verification(tmp_path):
    d = mutate(
        tmp_path,
        "digital_evidence_register.csv",
        lambda r: r[0].update(Verification_Status="Verified"),
    )
    assert any("unsupported verification" in x for x in validate(d)[0])


def test_invalid_timeline_reference(tmp_path):
    d = mutate(tmp_path, "incident_timeline.csv", lambda r: r[0].update(Evidence_ID="IEV-999"))
    assert any("invalid Evidence_ID" in x for x in validate(d)[0])
