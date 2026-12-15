# Enterprise GRC Dashboard User Guide

## Purpose

The local Streamlit application presents the existing XYZ Technologies Pvt. Ltd. educational GRC datasets through 17 linked management modules. It is read-only against source datasets and does not change risk, policy, vendor, evidence, audit, incident, continuity, or recovery records.

## Windows Installation

1. Open the project in Visual Studio Code.
2. Create a virtual environment:
   ```powershell
   python -m venv .venv
   ```
3. Activate it:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
4. Install dependencies:
   ```powershell
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```
5. Validate:
   ```powershell
   python scripts/validate_all_datasets.py
   python -m pytest -v
   ```
6. Start:
   ```powershell
   python -m streamlit run dashboard/app.py --server.address 127.0.0.1
   ```
7. Open `http://localhost:8501`.

If PowerShell blocks script execution, use the project environment interpreter directly or follow your organization's approved execution-policy guidance. Do not permanently disable PowerShell security controls.

## Navigation

The sidebar has one module-group selector and one page selector. It provides:

- Executive and governance.
- Assets and risk.
- ISO, NIST, India regulatory, and policies.
- Audit, CAPA, and evidence.
- Vendor risk.
- Incident response.
- Continuity and disaster recovery.
- Reporting and data quality.

## Refresh and Filters

Use **Refresh data** after a source file changes. The loader keys its cache by file size and modification timestamp. Relevant pages offer source filters, search, record counts, and CSV download. Filtered metrics and charts use the same filtered dataframe where supported.

## Risk

The Risk Management page displays inherent and residual 5x5 heatmaps. Cell labels show counts of risks. The hypothetical calculator uses Likelihood × Impact and requires independent written justification for a residual result. It never updates the source register.

## Compliance and Assurance

Not Assessed, Not Applicable, Draft, Not Collected, Not Conducted, and self-reported values are displayed as distinct states. Implementation percentages are coverage metrics, not ISO certification, legal compliance, or operating-effectiveness claims.

## Incidents and Evidence

Incident timing and sample counts are shown with the Phase 10 definitions. Missing timestamp pairs are excluded from means. Evidence pages are read-only and display identifiers, source modules, verification state, and controlled workspace metadata—not confidential evidence content.

## Reports

The Reporting Center generates PDF, Excel, CSV, JSON, and Markdown reports from loaded records. Exports protect spreadsheet formula cells. Report limitations and simulation disclaimers are included.

## Known Limitations

- This is a local educational application, not a production multi-user GRC platform.
- No authentication, authorization database, tenant isolation, encrypted content store, or secure production hosting is implemented.
- Data is file-backed and may represent Draft or simulated scenarios.
- Historical trends are limited to dates in current records.
- Dashboard visual verification requires local operation; automated tests cover startup and core behavior.
