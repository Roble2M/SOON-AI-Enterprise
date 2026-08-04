from sqlalchemy.orm import Session

from app.services.ai.hybrid_search_service import (
    HybridSearchService,
)


class SearchOrchestrator:

    def __init__(self, db: Session):
        self.hybrid = HybridSearchService(db)

    def search(
        self,
        question: str,
        document_id: int | None = None,
        limit: int = 5,
    ):
        return self.hybrid.search(
            question=question,
            document_id=document_id,
            limit=limit,
        )


search_orchestrator = SearchOrchestrator