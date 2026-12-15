# Reporting Guide

## Dashboard

Open **Reporting Center**, choose report type and format, then select **Generate report**. The same filtered/current loaded records used by the dashboard are passed to the reporting engine.

## CLI

```powershell
python scripts/generate_grc_report.py --type executive --format pdf
python scripts/generate_grc_report.py --type risk --format xlsx
python scripts/generate_grc_report.py --type comprehensive --format pdf
python scripts/generate_grc_report.py --type incident --format json
```

Output defaults to `reports/generated`.

## Supported Reports

Executive, enterprise risk, ISO 27001, NIST CSF, regulatory, internal audit, corrective action, vendor risk, incident response, continuity, disaster recovery, and comprehensive.

## Formats

- PDF: cover, summary, tables, limitations, and page-numbered report.
- XLSX: Summary plus detailed registers, filters, frozen header rows, widths, and protected text cells.
- CSV: first relevant register with formula-injection-safe strings.
- JSON: machine-readable summary and records.
- Markdown: portable report tables.

## Interpretation

Reports inherit source limitations. A report may show Draft, Not Assessed, Not Collected, Not Conducted, self-reported, or simulated states. It must not be represented as a certificate, approval, legal opinion, or completed assessment.

## Security

Output filenames are sanitized, output is restricted to the configured report directory, CSV/XLSX strings are escaped against spreadsheet formulas, and report generation does not need Streamlit to run.
