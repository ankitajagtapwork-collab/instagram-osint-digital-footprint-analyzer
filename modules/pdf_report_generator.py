import json
from pathlib import Path
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak
)


def generate_pdf(investigation, folder="reports"):
    if not isinstance(investigation, dict):
        raise TypeError("Investigation must be a dictionary.")

    analyses = investigation.get("analyses", [])

    if not analyses:
        raise ValueError("No investigation data available.")

    output_folder = Path(folder)
    output_folder.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = output_folder / f"investigation_{timestamp}.pdf"

    document = SimpleDocTemplate(
        str(filepath),
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        textColor=colors.HexColor("#C13584"),
        fontSize=19,
        spaceAfter=12
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#833AB4"),
        spaceBefore=12,
        spaceAfter=8
    )

    body_style = styles["BodyText"]

    story = []

    story.append(Paragraph(
        "INSTAGRAM OSINT & DIGITAL FOOTPRINT ANALYZER",
        title_style
    ))

    story.append(Paragraph("INVESTIGATION REPORT", heading_style))
    story.append(Spacer(1, 10))

    summary = [
        ["Report Information", "Details"],
        ["Project", str(investigation.get("project", "Instagram OSINT Analyzer"))],
        ["Created At", str(investigation.get("created_at", "N/A"))],
        ["Generated At", datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
        ["Total Analyses", str(len(analyses))]
    ]

    table = Table(summary, colWidths=[48 * mm, 112 * mm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#833AB4")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#F7F2FA")),
        ("PADDING", (0, 0), (-1, -1), 7),
        ("VALIGN", (0, 0), (-1, -1), "TOP")
    ]))

    story.append(table)
    story.append(Spacer(1, 18))

    story.append(Paragraph("ANALYSIS DETAILS", heading_style))

    for index, analysis in enumerate(analyses, start=1):
        if not isinstance(analysis, dict):
            continue

        analysis_type = str(analysis.get("type", "General")).upper()
        username = str(analysis.get("username", "N/A"))

        story.append(Paragraph(
            f"{index}. {analysis_type} ANALYSIS",
            heading_style
        ))

        story.append(Paragraph(
            f"Username: {username}",
            body_style
        ))

        rows = [["Field", "Value"]]

        for key, value in analysis.items():
            if key == "caption":
                value = str(value)[:1000] + (
                    "..." if len(str(value)) > 1000 else ""
                )
            elif isinstance(value, (dict, list)):
                value = json.dumps(value, ensure_ascii=False)

            rows.append([
                Paragraph(str(key).replace("_", " ").title(), body_style),
                Paragraph(str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"), body_style)
            ])

        detail_table = Table(
            rows,
            colWidths=[48 * mm, 112 * mm],
            repeatRows=1
        )

        detail_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#C13584")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.lightgrey),
            ("PADDING", (0, 0), (-1, -1), 6),
            ("VALIGN", (0, 0), (-1, -1), "TOP")
        ]))

        story.append(detail_table)
        story.append(Spacer(1, 12))

    story.append(Spacer(1, 15))
    story.append(Paragraph("PRIVACY AND DISCLAIMER", heading_style))
    story.append(Paragraph(
        "This report is based on information manually supplied by the "
        "user. It does not establish identity, verify claims, or confirm "
        "relationships. Use only lawfully obtained public information. "
        "The results are educational and should not be treated as "
        "verified facts.",
        body_style
    ))

    document.build(story)

    return filepath
