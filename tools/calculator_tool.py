from langchain.tools import Tool


def calculate(expression: str):

    try:
        return str(eval(expression))
    except Exception as e:
        return f"Error: {e}"


calculator_tool = Tool(
    name="calculator",
    func=calculate,
    description="""
Useful for solving mathematical expressions.

Examples:
- 25*48
- 5000/12
- (45+67)*9
"""
)