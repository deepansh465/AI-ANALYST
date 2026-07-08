from report_export.pdf_export import export_pdf
from report_export.word_export import export_word
from report_export.ppt_export import export_ppt


class ReportManager:

    def export(self, report: str, format: str):

        format = format.lower()

        if format == "pdf":
            return export_pdf(report)

        elif format == "word":
            return export_word(report)

        elif format == "ppt":
            return export_ppt(report)

        else:
            raise ValueError(f"Unsupported format: {format}")