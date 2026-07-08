from langchain.tools import Tool

from report_export.report_manager import ReportManager
from reporting.report_store import get_report


manager = ReportManager()


def export_report(query: str):

    

    # Fallback to report store
    if not report:
        report = get_report()

    if not report:
        return (
            "No report is available to export. "
            "Please generate an executive report first."
        )

    query_lower = query.lower()

    if "pdf" in query_lower:
        return manager.export(report, "pdf")

    elif "word" in query_lower or "docx" in query_lower:
        return manager.export(report, "word")

    elif "ppt" in query_lower or "powerpoint" in query_lower:
        return manager.export(report, "ppt")

    else:
        return (
            "Please specify one of the following formats: "
            "pdf, word, or ppt."
        )


export_report_tool = Tool(
    name="export_report_tool",
    func=export_report,
    description="""
Use this tool whenever the user wants to:
- export a report
- export the last report
- generate pdf
- save report as pdf
- export as pdf
- convert report to pdf
- generate word document
- generate powerpoint presentation

Always use this tool if the user asks to export or download a report.
"""
)