from langchain_core.tools import tool

from data_analysis.dataframe_manager import manager
from data_analysis.dataset_selector import select_dataset
from data_analysis.analysis_engine import DataAnalysisEngine
from data_analysis.llm_manager import get_llm


@tool
def data_analysis_tool(question: str) -> str:
    """
    Use this tool whenever the user asks questions about the contents
    of uploaded CSV or Excel datasets.

    Examples:

    - Show rows where status is pending
    - Find the highest salary
    - Find the average salary
    - Count employees by city
    - Group data by department
    - Show duplicate records
    - Find missing values
    - Sort by salary
    - Filter rows
    - Search for records
    - Perform calculations on dataset columns

    Do NOT use this tool for summarization of documents.
    """

    dataframes = manager.get_all_dataframes()

    if not dataframes:
        return "No CSV or Excel files have been loaded."

    # Select the most relevant dataset
    name, df = select_dataset(
        question,
        dataframes
    )

    # Get the shared LLM
    llm = get_llm()

    # Create the analysis engine
    engine = DataAnalysisEngine(
        df,
        llm
    )

    # Run the analysis
    result = engine.analyze(question)

    return result["message"]