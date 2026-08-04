from sqlalchemy.orm import Session

from app.services.ai.semantic_search_service import (
    semantic_search_service,
)
from app.services.ai.keyword_search_service import (
    KeywordSearchService,
)


class HybridSearchService:

    def __init__(self, db: Session):
        self.keyword = KeywordSearchService(db)

    def search(
        self,
        question: str,
        limit: int = 5,
        document_id: int | None = None,
    ):

        semantic_limit = max(1, limit // 2)
        keyword_limit = limit - semantic_limit

        semantic_results = semantic_search_service.search(
            question=question,
            limit=semantic_limit,
            document_id=document_id,
        )

        keyword_results = self.keyword.search(
            question=question,
            limit=keyword_limit,
            document_id=document_id,
        )

        print("=" * 60)
        print("Semantic Results:", len(semantic_results))
        print("Keyword Results :", len(keyword_results))
        print("=" * 60)

        merged = []
        seen = set()

        # Semantic first
        for item in semantic_results:
            if item["chunk_id"] in seen:
                continue

            seen.add(item["chunk_id"])
            merged.append(item)

        # Keyword second
        for item in keyword_results:
            if item["chunk_id"] in seen:
                continue

            seen.add(item["chunk_id"])
            merged.append(item)

        return merged


hybrid_search_service = HybridSearchService