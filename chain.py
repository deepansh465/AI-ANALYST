from langchain.chains import ConversationalRetrievalChain
from langchain_core.prompts import PromptTemplate

from memory import create_memory


def create_chain(llm, retriever, prompt_template):

    memory = create_memory()

    prompt = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "question"]
    )

    chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=retriever,
        memory=memory,
        verbose=True,
        return_source_documents=True,
        combine_docs_chain_kwargs={
            "prompt": prompt
        }
    )

    return chain