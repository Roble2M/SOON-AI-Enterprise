from sqlalchemy.orm import Session

from app.repositories.document_repository import DocumentRepository


class SourceService:

    def __init__(self, db: Session):
        self.repo = DocumentRepository(db)

    def build_sources(
        self,
        results: list[dict],
    ) -> list[dict]:

        sources = []

        seen = set()

        for item in results:

            document = self.repo.get(
                item["document_id"]
            )

            if not document:
                continue

            key = (
                document.id,
                item["chunk_id"],
            )

            if key in seen:
                continue

            seen.add(key)

            sources.append(
                {
                    "document_id": document.id,
                    "document_name": document.original_name,
                    "chunk_id": item["chunk_id"],
                }
            )

        return sources


source_service = SourceService