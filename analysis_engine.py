from chain import create_chain


_engine = None


class AnalysisEngine:

    def __init__(self, llm, retriever):
        self.llm = llm
        self.retriever = retriever

    def analyze(self, question, prompt):

        chain = create_chain(
            self.llm,
            self.retriever,
            prompt
        )

        response = chain.invoke(
            {
                "question": question
            }
        )

        return response


def initialize_engine(llm, retriever):

    global _engine

    _engine = AnalysisEngine(
        llm,
        retriever
    )


def get_engine():

    return _engine