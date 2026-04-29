from __future__ import annotations
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet


def _pdf_buffer(title: str, intro: str, rows: list[tuple[str, str]], table_title: str | None = None, table_data: list[list[str]] | None = None) -> bytes:
    buf = BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
    styles = getSampleStyleSheet()
    story = []
    story.append(Paragraph(title, styles['Title']))
    story.append(Spacer(1, 10))
    story.append(Paragraph(intro, styles['BodyText']))
    story.append(Spacer(1, 16))
    for key, value in rows:
        story.append(Paragraph(f"<b>{key}:</b> {value}", styles['BodyText']))
        story.append(Spacer(1, 8))
    if table_title and table_data:
        story.append(Spacer(1, 12))
        story.append(Paragraph(table_title, styles['Heading2']))
        story.append(Spacer(1, 8))
        tbl = Table(table_data, repeatRows=1)
        tbl.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f3a5f')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.whitesmoke, colors.HexColor('#eaf1fb')]),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('PADDING', (0, 0), (-1, -1), 6),
        ]))
        story.append(tbl)
    doc.build(story)
    return buf.getvalue()


def home_report(summary_rows, table_rows):
    return _pdf_buffer(
        "Security Operations Dashboard Summary Report",
        "This report provides a summary of the current operational posture shown on the home dashboard.",
        summary_rows,
        "Current issue list",
        table_rows,
    )


def website_report(summary_rows, table_rows):
    return _pdf_buffer(
        "Website Safety Check Report",
        "This report contains the latest website safety check completed inside the dashboard.",
        summary_rows,
        "Findings",
        table_rows,
    )


def analytics_report(summary_rows, table_rows):
    return _pdf_buffer(
        "Detailed Threat Analytics Report",
        "This report summarizes the current analytics page and visible issue distribution.",
        summary_rows,
        "Issue records",
        table_rows,
    )
