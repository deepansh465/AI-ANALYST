from langchain_core.prompts import ChatPromptTemplate


class HyDE:

    def __init__(self, llm):

        self.llm = llm

        self.prompt = ChatPromptTemplate.from_template(
            """
You are generating a hypothetical document for a retrieval system.

The user's question will be used to search a knowledge base.

Write a hypothetical passage that directly addresses the user's
question and contains the kinds of factual terms, concepts, entities,
relationships, and details that would likely appear in the relevant
documents.

Important:
- Stay focused on the user's question.
- Do not write generic statements about documents.
- Do not mention that the passage is hypothetical.
- Do not say "the uploaded document" unless the question specifically
  asks about an uploaded document.
- Include specific terminology that would help semantic and keyword
  retrieval.
- Do not invent specific facts that cannot reasonably be inferred
  from the question.
- Write only the hypothetical passage.

User question:
{question}
"""
        )

    def generate(self, question):

        chain = self.prompt | self.llm

        response = chain.invoke(
            {"question": question}
        )

        return response.content