import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_business_continuity import validate


def mutate(tmp, name, fn):
    import shutil

    d = tmp / "business_continuity"
    shutil.copytree(ROOT / "business_continuity", d)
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


def test_repository_bc_valid():
    e, m = validate()
    assert e == [] and m["bia"] >= 15


def test_duplicate_process(tmp_path):
    d = mutate(
        tmp_path,
        "critical_business_processes.csv",
        lambda r: r[1].update(Business_Process_ID=r[0]["Business_Process_ID"]),
    )
    assert any("duplicate" in e for e in validate(d)[0])


def test_invalid_rto(tmp_path):
    d = mutate(
        tmp_path, "business_impact_register.csv", lambda r: r[0].update(Recovery_Time_Objective="0")
    )
    assert any("inconsistent MTPD/RTO/RPO" in e for e in validate(d)[0])


def test_invalid_asset_reference(tmp_path):
    d = mutate(
        tmp_path,
        "critical_business_processes.csv",
        lambda r: r[0].update(Supporting_Asset_ID="XYZ-NOT-REAL"),
    )
    assert any("invalid Supporting_Asset_ID" in e for e in validate(d)[0])


def test_invalid_dependency_risk(tmp_path):
    d = mutate(
        tmp_path,
        "business_dependency_register.csv",
        lambda r: r[0].update(Enterprise_Risk_ID="R-999"),
    )
    assert any("invalid Enterprise_Risk_ID" in e for e in validate(d)[0])
