import os

from reportlab.platypus import SimpleDocTemplate
from reportlab.platypus import Paragraph
from reportlab.lib.styles import getSampleStyleSheet


OUTPUT_DIR = "reports"

os.makedirs(OUTPUT_DIR, exist_ok=True)


def export_pdf(report: str):

    path = os.path.join(OUTPUT_DIR, "analysis_report.pdf")

    doc = SimpleDocTemplate(path)

    styles = getSampleStyleSheet()

    story = []

    for line in report.split("\n"):
        story.append(Paragraph(line, styles["BodyText"]))

    doc.build(story)

    return path