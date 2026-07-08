def route(question: str, agent):

    question_lower = question.lower()

    # Export Requests
    export_keywords = [
        "export",
        "pdf",
        "word",
        "docx",
        "ppt",
        "powerpoint"
    ]

    if any(keyword in question_lower for keyword in export_keywords):

        return agent.invoke(
            {
                "input": f"Use export_report_tool.\n\nUser request: {question}"
            }
        )

    # Default
    return agent.invoke(
        {
            "input": question
        }
    )