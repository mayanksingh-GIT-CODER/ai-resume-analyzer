from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from .models import AnalysisResult


def build_pdf_report(result: AnalysisResult) -> bytes:
    """Create a recruiter-ready PDF summary entirely in memory."""
    output = BytesIO()
    doc = SimpleDocTemplate(output, pagesize=A4, rightMargin=18 * mm, leftMargin=18 * mm)
    styles = getSampleStyleSheet()
    story = [Paragraph("AI Resume Analyzer Report", styles["Title"]), Spacer(1, 8)]
    story.append(Paragraph(f"ATS readiness score: <b>{result.score}/100</b>", styles["Heading2"]))
    rows = [
        ["Category", "Score"],
        ["Keyword match", f"{result.breakdown.keyword_match}/45"],
        ["Structure", f"{result.breakdown.structure}/15"],
        ["Measured impact", f"{result.breakdown.impact}/25"],
        ["Readability", f"{result.breakdown.readability}/15"],
    ]
    table = Table(rows, colWidths=[110 * mm, 35 * mm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#111827")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#d1d5db")),
        ("PADDING", (0, 0), (-1, -1), 7),
    ]))
    story.extend([table, Spacer(1, 12)])
    for title, items in (
        ("Detected skills", result.detected_skills),
        ("Strengths", result.strengths),
        ("Priority improvements", result.suggestions),
        ("Missing role keywords", result.missing_keywords),
    ):
        story.append(Paragraph(title, styles["Heading2"]))
        story.append(Paragraph(" • ".join(items) if items else "None detected", styles["BodyText"]))
        story.append(Spacer(1, 8))
    story.append(Paragraph("Generated locally; resume content is not stored.", styles["Italic"]))
    doc.build(story)
    return output.getvalue()

