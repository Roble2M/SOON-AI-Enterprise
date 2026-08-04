from app.services.ai.embedding_service import embedding_service
from app.services.ai.vector_store import vector_store


class SemanticSearchService:

    def search(
        self,
        question: str,
        limit: int = 5,
        document_id: int | None = None,
    ) -> list[dict]:

        embedding = embedding_service.create_embedding(
            question
        )

        result = vector_store.search(
            embedding=embedding,
            limit=limit,
            document_id=document_id,
        )

        ids = result.get("ids", [[]])[0]
        documents = result.get("documents", [[]])[0]
        metadatas = result.get("metadatas", [[]])[0]
        distances = result.get("distances", [[]])[0]

        results = []

        for chunk_id, text, metadata, distance in zip(
            ids,
            documents,
            metadatas,
            distances,
        ):

            results.append(
                {
                    "chunk_id": int(chunk_id),
                    "document_id": metadata["document_id"],
                    "text": text,
                    "score": float(distance),
                    "type": "semantic",
                }
            )

        return results


semantic_search_service = SemanticSearchService()