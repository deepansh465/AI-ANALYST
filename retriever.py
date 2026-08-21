from langchain_community.retrievers import BM25Retriever
from langchain.retrievers import EnsembleRetriever
from langchain_core.retrievers import BaseRetriever

from reranker import DocumentReranker


class HybridRerankerRetriever(BaseRetriever):

    hybrid_retriever: object
    reranker: object
    hyde: object
    top_k: int = 4

    def _get_relevant_documents(self, query):

        # Generate hypothetical document using HyDE
        hypothetical_document = self.hyde.generate(query)

        print("\n===== HyDE RETRIEVAL QUERY =====")
        print(hypothetical_document)
        print("===============================\n")

        # Retrieve using the hypothetical document
        documents = self.hybrid_retriever.invoke(
            hypothetical_document
        )

        # Rerank using the original user query
        reranked_documents = self.reranker.rerank(
            query,
            documents,
            top_k=self.top_k
        )

        return reranked_documents


def create_retriever(vector_store, chunks, hyde):

    # Dense semantic retriever
    dense_retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 8}
    )

    # Keyword-based BM25 retriever
    bm25_retriever = BM25Retriever.from_documents(
        chunks
    )

    bm25_retriever.k = 8

    # Hybrid retrieval
    hybrid_retriever = EnsembleRetriever(
        retrievers=[
            dense_retriever,
            bm25_retriever
        ],
        weights=[
            0.5,
            0.5
        ]
    )

    # FlashRank reranker
    reranker = DocumentReranker()

    # LangChain-compatible retriever
    retriever = HybridRerankerRetriever(
        hybrid_retriever=hybrid_retriever,
        reranker=reranker,
        hyde=hyde,
        top_k=4
    )

    return retriever