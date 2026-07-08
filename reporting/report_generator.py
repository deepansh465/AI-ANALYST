from langchain_core.prompts import PromptTemplate

from reporting.report_prompts import EXECUTIVE_REPORT_PROMPT


class ReportGenerator:

    def __init__(self, llm):

        self.chain = (
            PromptTemplate(
                template=EXECUTIVE_REPORT_PROMPT + """

Context:
{context}
""",
                input_variables=["context"]
            )
            | llm
        )

    def generate(self, context):

        response = self.chain.invoke(
            {
                "context": context
            }
        )

        return response.content