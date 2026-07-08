from langchain_core.prompts import PromptTemplate


class ComparisonEngine:

    def __init__(self, llm):
        self.llm = llm

    def compare(self, documents):

        context = "\n\n".join(
            f"""
Source:
{doc.metadata.get('source', 'Unknown')}

Content:
{doc.page_content}
"""
            for doc in documents
        )

        prompt = PromptTemplate.from_template(
            """
You are an expert AI Data Auditor.

You are comparing information retrieved from multiple uploaded documents.

Your task is to identify:

1. Conflicting values
2. Missing information
3. Duplicate records
4. Inconsistent dates
5. Status mismatches
6. Numeric differences
7. Possible data quality issues

If no issue exists,
explicitly say that no inconsistency was found.

If conflicts exist, explain:

• Which records conflict
• Why they conflict
• Which values differ
• Which source document each value came from
• Possible business impact
• Suggested resolution

Context:

{context}

Generate a professional comparison report using headings and bullet points.
"""
        )

        chain = prompt | self.llm

        return chain.invoke(
            {
                "context": context
            }
        )