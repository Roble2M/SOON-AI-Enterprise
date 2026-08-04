from sqlalchemy.orm import Session

from app.repositories.chunk_repository import ChunkRepository


class KeywordSearchService:

    def __init__(self, db: Session):
        self.repo = ChunkRepository(db)

    def search(
        self,
        question: str,
        limit: int = 5,
        document_id: int | None = None,
    ) -> list[dict]:

        results = []
        seen = set()

        for word in question.lower().split():

            if len(word) < 3:
                continue

            chunks = self.repo.keyword_search(
                keyword=word,
                document_id=document_id,
                limit=limit,
            )

            for chunk in chunks:

                if chunk.id in seen:
                    continue

                seen.add(chunk.id)

                results.append(
                    {
                        "chunk_id": chunk.id,
                        "document_id": chunk.document_id,
                        "text": chunk.content,
                        "score": 1.0,
                        "type": "keyword",
                    }
                )

        return results[:limit]


keyword_search_service = KeywordSearchService