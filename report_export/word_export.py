import os

from docx import Document


OUTPUT_DIR = "reports"

os.makedirs(OUTPUT_DIR, exist_ok=True)


def export_word(report: str):

    doc = Document()

    doc.add_heading("AI Analysis Report", level=1)

    doc.add_paragraph(report)

    path = os.path.join(OUTPUT_DIR, "analysis_report.docx")

    doc.save(path)

    return path