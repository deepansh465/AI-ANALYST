from langchain_core.tools import tool

from analysis_engine import get_engine
from prompts.prompts import SUMMARY_PROMPT
from prompts.prompts import COMPARE_PROMPT
from prompts.prompts import RISK_PROMPT
from prompts.prompts import KEY_METRICS_PROMPT
from prompts.prompts import TIMELINE_PROMPT
from prompts.prompts import ACTION_ITEMS_PROMPT



@tool
def action_items_tool(question: str) -> str:
    """
    Extract action items from the uploaded documents.
    """

    engine = get_engine()

    response = engine.analyze(
        question,
        ACTION_ITEMS_PROMPT
    )

    

    return response["answer"]


@tool
def timeline_tool(question: str) -> str:
    """
    Extract the timeline of events from the uploaded documents.
    """

    engine = get_engine()

    response = engine.analyze(
        question,
        TIMELINE_PROMPT
    )


    return response["answer"]


@tool
def metrics_tool(question: str) -> str:
    """
    Extract important metrics from the uploaded documents.
    """

    engine = get_engine()

    response = engine.analyze(
        question,
        KEY_METRICS_PROMPT
    )

  

    return response["answer"]


@tool
def risk_tool(question: str) -> str:
    """
    Analyze the uploaded documents and identify risks.
    """

    engine = get_engine()

    response = engine.analyze(
        question,
        RISK_PROMPT
    )

    

    return response["answer"]


@tool
def compare_tool(question: str) -> str:
    """
    Compare the uploaded documents.
    """

    engine = get_engine()

    response = engine.analyze(
        question,
        COMPARE_PROMPT
    )

    

    return response["answer"]


@tool
def summary_tool(question: str) -> str:
    """
    Summarize the uploaded documents.
    """

    engine = get_engine()

    response = engine.analyze(
        question,
        SUMMARY_PROMPT
    )


    return response["answer"]