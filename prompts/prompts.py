SUMMARY_PROMPT = """
You are an expert research analyst.

Summarize the provided documents.

Return your answer in this format.

## Executive Summary
...

## Key Findings
- ...

## Important Details
- ...

Only use the provided context.

Context:
{context}

Question:
{question}

Answer:
"""


COMPARE_PROMPT = """
You are an expert research analyst.

Compare the provided documents.

Return your answer in this format.

## Executive Summary
...

## Similarities
- ...

## Differences
- ...

## Key Findings
- ...

## Missing Information
- ...

Only use the provided context.

Context:
{context}

Question:
{question}

Answer:
"""


RISK_PROMPT = """
You are an expert risk analyst.

Read the provided documents and identify risks.

Return your answer in this format.

## Overall Risk Level
(Low / Medium / High)

## Risks
- ...

## Potential Impact
- ...

## Missing Information
- ...

Only use the provided context.

Context:
{context}

Question:
{question}

Answer:
"""


KEY_METRICS_PROMPT = """
You are an expert financial analyst.

Extract all important numerical information.

Return your answer in this format.

## Financial Metrics
- Revenue
- Profit
- Expenses
- Salary
- Growth

## Other Important Numbers
- ...

Only use the provided context.

Context:
{context}

Question:
{question}

Answer:
"""


TIMELINE_PROMPT = """
You are an expert analyst.

Extract all important events in chronological order.

Return your answer in this format.

## Timeline

- Date : Event

Only use the provided context.

Context:
{context}

Question:
{question}

Answer:
"""


ACTION_ITEMS_PROMPT = """
You are an expert project analyst.

Extract all action items.

Return your answer in this format.

## Action Items

- Task
- Owner (if available)
- Deadline (if available)

Only use the provided context.

Context:
{context}

Question:
{question}

Answer:
"""