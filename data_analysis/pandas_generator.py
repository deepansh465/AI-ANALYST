from langchain_core.prompts import PromptTemplate

from data_analysis.pandas_prompt import PANDAS_PROMPT


class PandasCodeGenerator:

    def __init__(self, llm):
        self.llm = llm

        self.prompt = PromptTemplate(
            template=PANDAS_PROMPT + """

Columns:
{columns}

Question:
{question}
""",
            input_variables=[
                "columns",
                "question"
            ]
        )

    def generate(self, question, columns):

        chain = self.prompt | self.llm

        response = chain.invoke(
            {
                "columns": columns,
                "question": question
            }
        )

        code = response.content.strip()

        print("\n==============================")
        print("Generated Pandas Code")
        print("==============================")
        print(code)
        print("==============================\n")

        return code