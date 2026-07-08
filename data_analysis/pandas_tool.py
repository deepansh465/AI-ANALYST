from langchain_core.tools import tool

from data_analysis.dataframe_manager import manager


@tool
def dataframe_info_tool(question: str) -> str:
    """
    Use this tool to inspect uploaded CSV or Excel files.
    It returns basic information about every loaded dataframe.
    """

    dataframes = manager.get_all_dataframes()

    if not dataframes:
        return "No CSV or Excel files have been loaded."

    result = []

    for name, df in dataframes.items():

        result.append(f"File: {name}")
        result.append(f"Rows: {len(df)}")
        result.append(f"Columns: {len(df.columns)}")
        result.append(f"Column Names: {', '.join(df.columns)}")
        result.append("")

    return "\n".join(result)


@tool
def dataset_summary_tool(question: str) -> str:
    """
    Use this tool when the user asks for a statistical summary,
    descriptive statistics, or an overview of a CSV or Excel dataset.
    """

    dataframes = manager.get_all_dataframes()

    if not dataframes:
        return "No CSV or Excel files have been loaded."

    name, df = next(iter(dataframes.items()))

    result = []
    result.append(f"Dataset: {name}")
    result.append("")
    result.append(df.describe(include="all").to_string())

    return "\n".join(result)