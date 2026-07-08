from data_analysis.pandas_generator import PandasCodeGenerator
from data_analysis.pandas_executor import PandasExecutor


class DataAnalysisEngine:

    def __init__(self, dataframe, llm):

        self.df = dataframe
        self.generator = PandasCodeGenerator(llm)
        self.executor = PandasExecutor(dataframe)

    def analyze(self, question):

        columns = ", ".join(self.df.columns)

        code = self.generator.generate(
            question,
            columns
        )

        print("\nGenerated Pandas Code:\n")
        print(code)

        result = self.executor.execute(code)

        return {
            "success": result["success"],
            "message": result["result"]
        }