from dotenv import load_dotenv
import os
from data_analysis.llm_manager import initialize_llm
from agent import create_agent
from tools.export_report_tool import export_report_tool
from reporting.report_retriever import initialize_report_retriever
from tools.report_tool import executive_report_tool
from data_analysis.dataframe_manager import manager
from tools.retriever_tool import create_document_tool
from tools.calculator_tool import calculator_tool
from tools.web_search_tool import create_web_search_tool
from data_analysis.pandas_tool import (
    dataframe_info_tool,
    dataset_summary_tool,
)

from tools.analyst_tool import (
    summary_tool,
    compare_tool,
    risk_tool,
    metrics_tool,
    timeline_tool,
    action_items_tool,
)

# NEW IMPORT
from tools.comparison_tool import create_comparison_tool

from data_analysis.data_analysis_tool import data_analysis_tool

from LOADER.docsloader import DocumentLoader
from text_splitter import split_documents
from vectordb import create_vector_store
from retriever import create_retriever

from analysis_engine import initialize_engine

from langchain_openai import ChatOpenAI


load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


# Load Documents
loader = DocumentLoader()
documents = loader.load("data")

print(f"Loaded {len(documents)} documents")

manager.load_data("data")
print(manager.get_all_dataframes().keys())

# Split Documents
chunks = split_documents(documents)

print(f"Created {len(chunks)} chunks")


# Create Vector Store
vector_store = create_vector_store(chunks)


# Create Retriever
retriever = create_retriever(vector_store)
initialize_report_retriever(retriever)

# Create LLM
llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0
)
initialize_llm(llm)

# Initialize Analysis Engine
initialize_engine(
    llm,
    retriever
)


# Create Tools
document_tool = create_document_tool(retriever)
web_tool = create_web_search_tool()

# NEW TOOL
comparison_tool = create_comparison_tool(
    llm,
    retriever
)

tools = [
    document_tool,

    summary_tool,

    comparison_tool,

    compare_tool,
    risk_tool,
    metrics_tool,
    timeline_tool,
    action_items_tool,

    executive_report_tool,
    export_report_tool,   # <-- Add this line

    dataframe_info_tool,
    data_analysis_tool,

    calculator_tool,
    web_tool
]

# Create Agent
agent = create_agent(
    llm,
    tools
)

print("\n==============================")
print("      AI Analyst Ready")
print("==============================")
print("Type 'exit' to quit.\n")


# Chat Loop
while True:

    question = input("Ask: ")

    if question.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    try:
        response = agent.invoke(
            {
                "input": question
            }
        )

        print("\nAnswer:\n")
        print(response["output"])

    except Exception as e:
        print(f"\nError: {e}")