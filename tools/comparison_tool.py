from langchain.tools import Tool

from multi_file.comparison_engine import ComparisonEngine


def create_comparison_tool(llm, retriever):

    engine = ComparisonEngine(llm)

    def compare_documents(question: str):

        documents = retriever.invoke(question)

        result = engine.compare(documents)

        if hasattr(result, "content"):
            return result.content

        return str(result)

    return Tool(
        name="compare_documents_tool",
        func=compare_documents,
        description="""
Use this tool whenever the user wants to:

- compare multiple documents
- find inconsistencies
- detect conflicting values
- identify duplicate records
- validate information across files
- compare PDF and Excel
- compare CSV and PDF
- compare Word and Excel
- detect data quality issues
"""
    )