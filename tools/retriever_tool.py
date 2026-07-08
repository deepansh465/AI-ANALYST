from langchain.tools.retriever import create_retriever_tool


def create_document_tool(retriever):

    tool = create_retriever_tool(
        retriever=retriever,
        name="document_search",
        description="""
Use this tool to search the uploaded documents.

Always use this tool when the user asks questions about uploaded PDFs, CSV files, Excel files, reports, or any other uploaded documents.
"""
    )

    return tool