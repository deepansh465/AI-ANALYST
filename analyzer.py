from prompts.prompts import (
    SUMMARY_PROMPT,
    COMPARE_PROMPT,
    RISK_PROMPT,
    KEY_METRICS_PROMPT,
    TIMELINE_PROMPT,
    ACTION_ITEMS_PROMPT
)


def choose_prompt(question):

    question = question.lower()

    if "compare" in question:
        print("Using COMPARE_PROMPT")
        return COMPARE_PROMPT

    elif "risk" in question:
        print("Using RISK_PROMPT")
        return RISK_PROMPT

    elif "metric" in question or "number" in question or "salary" in question:
        print("Using KEY_METRICS_PROMPT")
        return KEY_METRICS_PROMPT

    elif "timeline" in question or "date" in question:
        print("Using TIMELINE_PROMPT")
        return TIMELINE_PROMPT

    elif "action" in question or "task" in question:
        print("Using ACTION_ITEMS_PROMPT")
        return ACTION_ITEMS_PROMPT

    else:
        print("Using SUMMARY_PROMPT")
        return SUMMARY_PROMPT