import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_disaster_recovery import validate


def mutate(tmp, name, fn):
    import shutil

    d = tmp / "disaster_recovery"
    shutil.copytree(ROOT / "disaster_recovery", d)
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


def test_repository_dr_valid():
    e, m = validate()
    assert e == [] and m["objectives"] >= 20 and m["backups"] >= 20


def test_duplicate_recovery_id(tmp_path):
    d = mutate(
        tmp_path,
        "recovery_objectives_register.csv",
        lambda r: r[1].update(Recovery_Objective_ID=r[0]["Recovery_Objective_ID"]),
    )
    assert any("duplicate" in e for e in validate(d)[0])


def test_invalid_rto_rpo(tmp_path):
    d = mutate(tmp_path, "recovery_objectives_register.csv", lambda r: r[0].update(RTO_Hours="0"))
    assert any("RTO/RPO must be positive" in e for e in validate(d)[0])


def test_inconsistent_objective_asset(tmp_path):
    d = mutate(
        tmp_path, "recovery_objectives_register.csv", lambda r: r[0].update(Asset_ID="XYZ-NOT-REAL")
    )
    assert any("invalid asset/process" in e for e in validate(d)[0])


def test_unsupported_test_result(tmp_path):
    d = mutate(
        tmp_path, "disaster_recovery_test_register.csv", lambda r: r[0].update(Test_Result="Passed")
    )
    assert any("unsupported test result" in e for e in validate(d)[0])


def test_unsupported_backup_verification(tmp_path):
    d = mutate(tmp_path, "backup_register.csv", lambda r: r[0].update(Backup_Status="Verified"))
    assert any("unsupported verification" in e for e in validate(d)[0])


def test_invalid_test_status(tmp_path):
    d = mutate(
        tmp_path,
        "disaster_recovery_test_register.csv",
        lambda r: r[0].update(Test_Result="Successful"),
    )
    assert any("invalid Test_Result" in e for e in validate(d)[0])
