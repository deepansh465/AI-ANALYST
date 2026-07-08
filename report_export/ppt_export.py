import os

from pptx import Presentation


OUTPUT_DIR = "reports"

os.makedirs(OUTPUT_DIR, exist_ok=True)


def export_ppt(report: str):

    prs = Presentation()

    slide_layout = prs.slide_layouts[1]

    slide = prs.slides.add_slide(slide_layout)

    slide.shapes.title.text = "AI Analysis Report"

    body = slide.placeholders[1].text_frame

    body.text = report

    path = os.path.join(OUTPUT_DIR, "analysis_report.pptx")

    prs.save(path)

    return path