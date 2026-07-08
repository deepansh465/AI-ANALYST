from langchain_core.tools import tool

from reporting.report_generator import ReportGenerator
from reporting.report_retriever import get_report_retriever
from data_analysis.llm_manager import get_llm
from reporting.report_store import save_report



@tool
def executive_report_tool(question: str) -> str:
    """
    Generate a professional executive report from the uploaded documents.
    """

    retriever = get_report_retriever()

    llm = get_llm()

    # Retrieve relevant documents
    documents = retriever.invoke(question)

    context_data = "\n\n".join(
        doc.page_content
        for doc in documents
    )

    # Generate report
    generator = ReportGenerator(llm)

    report = generator.generate(context_data)

    # Save report
    save_report(report)

    

    return report