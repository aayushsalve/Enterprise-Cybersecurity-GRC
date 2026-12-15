# Project Handover

## Version

`1.0.0-rc.1`

## Operate

```powershell
python scripts/validate_all_datasets.py
python scripts/run_grc_health_check.py
python -m streamlit run dashboard/app.py --server.address 127.0.0.1
```

Open `http://localhost:8501`.

## Validate and Test

```powershell
python -m ruff check .
python -m pytest -v
python scripts/run_security_checks.py
python scripts/final_project_validation.py
```

## Reports and Release

```powershell
python scripts/generate_grc_report.py --type executive --format pdf
python scripts/generate_project_statistics.py --json reports/generated/project_statistics.json
python scripts/generate_final_report.py
python scripts/generate_release_manifest.py
```

## Maintenance

Follow `docs/MAINTENANCE_GUIDE.md`. Preserve source IDs and cross-references. Never silently alter failed source data.

## Known Limitations

See `docs/PROJECT_LIMITATIONS.md` and `quality_assurance/known_issues_register.csv`.

## Support

This project is an independent educational portfolio. There is no service-level support, production guarantee or real organizational owner.
