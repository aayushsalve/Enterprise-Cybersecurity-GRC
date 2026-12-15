"""Dynamic report generation shared by Streamlit and CLI."""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from dashboard.core.data_loader import load_all
from dashboard.core.metrics_engine import executive_metrics
from dashboard.utils.export_utils import (
    report_output_path,
    write_excel,
)
from dashboard.utils.security_utils import safe_filename, spreadsheet_safe

REPORT_SOURCES = {
    "executive": ["assets", "risks", "audit_findings", "vendors", "incidents", "bia"],
    "risk": ["risks"],
    "iso27001": ["iso_controls", "iso_clauses", "iso_evidence"],
    "nist": ["nist_current", "nist_target", "nist_iso_mapping"],
    "regulatory": ["regulations"],
    "audit": ["audit_checks", "audit_findings", "audit_evidence", "audit_capa"],
    "capa": ["audit_capa", "vendor_capa", "incident_capa"],
    "vendor": ["vendors", "vendor_risks", "vendor_sla", "vendor_evidence"],
    "incident": ["incidents", "incident_timeline", "incident_evidence", "incident_capa"],
    "continuity": ["bia", "business_processes", "dependencies", "bc_exercises"],
    "disaster_recovery": ["recovery_objectives", "backups", "dr_tests", "recovery_checks"],
}
REPORT_LABELS = {
    "executive": "Executive Cybersecurity GRC Report",
    "risk": "Enterprise Risk Assessment Report",
    "iso27001": "ISO 27001 Assessment Report",
    "nist": "NIST CSF Gap Assessment Report",
    "regulatory": "Indian Regulatory Assessment Report",
    "audit": "Internal Audit Report",
    "capa": "Corrective Action Status Report",
    "vendor": "Vendor Risk Assessment Report",
    "incident": "Incident Response Summary Report",
    "continuity": "Business Continuity Report",
    "disaster_recovery": "Disaster Recovery Readiness Report",
    "comprehensive": "Comprehensive Enterprise GRC Report",
}


def report_records(
    report_type: str,
    records: dict[str, pd.DataFrame | dict] | None = None,
) -> dict[str, pd.DataFrame]:
    records = records or load_all()[0]
    names = list(records) if report_type == "comprehensive" else REPORT_SOURCES[report_type]
    return {name: value for name in names if isinstance((value := records.get(name)), pd.DataFrame)}


def summary_for(report_type: str, frames: dict[str, pd.DataFrame]) -> dict:
    all_records = dict(frames)
    metrics = executive_metrics(all_records)
    summary = {
        "report_type": report_type,
        "report_title": REPORT_LABELS[report_type],
        "generated_on": date.today().isoformat(),
        "record_count": int(sum(len(frame) for frame in frames.values())),
    }
    if report_type in {"executive", "comprehensive"}:
        summary.update(
            {
                "assets": metrics["assets"]["total"],
                "enterprise_risks": metrics["risks"]["total"],
                "high_critical_risks": metrics["risks"]["high"] + metrics["risks"]["critical"],
                "open_audit_findings": metrics["audit"]["open_findings"],
                "total_incidents": metrics["incidents"]["total_incidents"],
            }
        )
    return summary


def markdown_report(report_type: str, frames: dict[str, pd.DataFrame], summary: dict) -> str:
    sections = [
        f"# {REPORT_LABELS[report_type]}",
        "",
        "## Simulation Disclaimer",
        "XYZ Technologies Pvt. Ltd. is fictional. This report is generated from educational project datasets and is not a certification, legal opinion, or claim of control effectiveness.",
        "",
        "## Summary",
    ]
    sections.extend(f"- **{key}**: {value}" for key, value in summary.items())
    sections.extend(
        [
            "",
            "## Data Limitations",
            "Missing, unassessed, uncollected, draft, and unverified records remain visible and are not treated as positive results.",
        ]
    )
    for name, frame in frames.items():
        sections.extend(
            ["", f"## {name.replace('_', ' ').title()}", f"{len(frame)} record(s).", ""]
        )
        if frame.empty:
            sections.append("_No records._")
        else:
            display = frame.fillna("").astype(str).head(100)
            columns = list(display.columns)
            sections.append("| " + " | ".join(columns) + " |")
            sections.append("| " + " | ".join(["---"] * len(columns)) + " |")
            sections.extend(
                "| " + " | ".join(row) + " |" for row in display[columns].values.tolist()
            )
    return "\n".join(sections)


def pdf_report(
    path: Path, report_type: str, frames: dict[str, pd.DataFrame], summary: dict
) -> None:
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(str(path), pagesize=A4, title=REPORT_LABELS[report_type])
    story = [
        Paragraph(REPORT_LABELS[report_type], styles["Title"]),
        Spacer(1, 12),
        Paragraph("XYZ Technologies Pvt. Ltd.", styles["Heading2"]),
        Paragraph(f"Generated: {date.today().isoformat()}", styles["Normal"]),
        Paragraph(
            "Educational GRC simulation — not an audit, certification, or legal opinion.",
            styles["Italic"],
        ),
        PageBreak(),
        Paragraph("Executive Summary", styles["Heading1"]),
    ]
    for key, value in summary.items():
        story.append(
            Paragraph(f"<b>{key.replace('_', ' ').title()}:</b> {value}", styles["Normal"])
        )
    story += [
        Spacer(1, 8),
        Paragraph(
            "Key observations and recommendations must be interpreted against the source record status, evidence, limitations, and current ownership.",
            styles["Normal"],
        ),
    ]
    for name, frame in frames.items():
        story.append(PageBreak())
        story.append(Paragraph(name.replace("_", " ").title(), styles["Heading1"]))
        story.append(
            Paragraph(f"{len(frame)} source record(s). Showing up to 30 rows.", styles["Normal"])
        )
        display = frame.fillna("").astype(str).head(30)
        if display.empty:
            story.append(Paragraph("No records available.", styles["Normal"]))
            continue
        columns = list(display.columns)[:10]
        table_data = [columns, *display[columns].values.tolist()]
        table = Table(table_data, repeatRows=1)
        table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2F80ED")),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("FONTSIZE", (0, 0), (-1, -1), 6),
                    ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ]
            )
        )
        story.append(table)
    story.extend(
        [
            PageBreak(),
            Paragraph("Data Limitations", styles["Heading1"]),
            Paragraph(
                "Draft, Not Assessed, Not Collected, Not Conducted, self-reported, and simulated records are not positive assurance results. Filters and source availability affect displayed metrics.",
                styles["Normal"],
            ),
        ]
    )
    doc.build(story)


def generate_report(
    report_type: str,
    output_format: str,
    output_directory: Path | None = None,
    records: dict[str, pd.DataFrame | dict] | None = None,
) -> Path:
    if report_type not in REPORT_LABELS:
        raise ValueError(f"Unsupported report type: {report_type}")
    if output_format not in {"pdf", "xlsx", "csv", "json", "md"}:
        raise ValueError(f"Unsupported report format: {output_format}")
    frames = report_records(report_type, records)
    summary = summary_for(report_type, frames)
    filename = f"{report_type}_grc_report_{date.today().isoformat()}.{output_format}"
    path = (
        (output_directory / safe_filename(filename))
        if output_directory
        else report_output_path(filename)
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix == ".pdf":
        pdf_report(path, report_type, frames, summary)
    elif path.suffix == ".xlsx":
        write_excel(path, frames, summary)
    elif path.suffix == ".csv":
        first = next(iter(frames.values()), pd.DataFrame())
        first.map(spreadsheet_safe).to_csv(path, index=False)
    elif path.suffix == ".json":
        path.write_text(
            json.dumps(
                {
                    "summary": summary,
                    "datasets": {
                        name: frame.to_dict(orient="records") for name, frame in frames.items()
                    },
                },
                indent=2,
                default=str,
            ),
            encoding="utf-8",
        )
    else:
        path.write_text(markdown_report(report_type, frames, summary), encoding="utf-8")
    return path
