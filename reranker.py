from flashrank import Ranker, RerankRequest


class DocumentReranker:

    def __init__(self):

        self.ranker = Ranker(
            model_name="ms-marco-MiniLM-L-12-v2"
        )

    def rerank(self, query, documents, top_k=4):

        passages = []

        for i, doc in enumerate(documents):

            passages.append({
                "id": str(i),
                "text": doc.page_content,
                "meta": doc.metadata
            })

        rerank_request = RerankRequest(
            query=query,
            passages=passages
        )

        results = self.ranker.rerank(rerank_request)

        results = results[:top_k]

        reranked_documents = []

        for result in results:

            original_index = int(result["id"])

            reranked_documents.append(
                documents[original_index]
            )

        return reranked_documents