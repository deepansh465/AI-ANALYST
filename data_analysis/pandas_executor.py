import pandas as pd


class PandasExecutor:

    def __init__(self, dataframe):
        self.df = dataframe

    def execute(self, code: str):

        local_vars = {
            "df": self.df,
            "pd": pd
        }

        try:

            # Clean LLM output
            code = code.replace("```python", "")
            code = code.replace("```", "")
            code = code.strip()

            result = eval(code, {}, local_vars)

            return {
                "success": True,
                "result": str(result)
            }

        except Exception as e:

            return {
                "success": False,
                "result": str(e)
            }