# Installation Guide

## Windows

1. Install Python 3.12+.
2. Open the project in VS Code.
3. Create `.venv`: `python -m venv .venv`
4. Activate: `.\.venv\Scripts\Activate.ps1`
5. Upgrade/install: `python -m pip install --upgrade pip`; `python -m pip install -r requirements.txt`
6. Validate: `python scripts/validate_all_datasets.py`
7. Run tests: `python -m pytest -v`
8. Start: `python -m streamlit run dashboard/app.py --server.address 127.0.0.1`
9. Open `http://localhost:8501`

If activation is blocked, use `.\.venv\Scripts\python.exe` directly and follow approved local policy. Do not permanently weaken system security.
