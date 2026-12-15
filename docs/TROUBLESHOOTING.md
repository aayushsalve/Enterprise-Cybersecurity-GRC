# Dashboard Troubleshooting

## Dependencies Missing

Run:
```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## PowerShell Activation Is Blocked

Do not permanently disable organizational security policy. Use the virtual environment interpreter directly:
```powershell
.\.venv\Scripts\python.exe -m streamlit run dashboard/app.py --server.address 127.0.0.1
```
or contact the workstation administrator.

## Invalid or Missing Dataset

Run:
```powershell
python scripts/validate_all_datasets.py
```
Review `reports/generated/dataset_validation.json`. Restore the source record or correct it; the dashboard does not silently generate replacement records.

## Port 8501 Is In Use

Choose another local port:
```powershell
python -m streamlit run dashboard/app.py --server.address 127.0.0.1 --server.port 8502
```

## Report Fails

Run `python scripts/run_grc_health_check.py`, verify output-directory permissions, and review `logs/dashboard.log`.

## Streamlit Uses Cached Data

Use **Refresh data** in the sidebar or restart the app. Cache invalidation uses source file modification time and size.

## Metrics Show N/A or Zero

Check valid sample counts and data-quality issues. Empty denominators and missing timestamps intentionally do not create 100% or zero-duration results.
