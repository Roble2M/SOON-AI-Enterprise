from app.services.ai.document_loader import document_loader
from app.services.document_service import DocumentService


class DocumentContextService:

    def __init__(self, db):
        self.db = db
        self.document_service = DocumentService(db)

    def build_context(
        self,
        document_id: int,
    ) -> str | None:

        document = self.document_service.get_document(
            document_id
        )

        if not document:
            return None

        text = document_loader.load(
            document.storage_path
        )

        if not text:
            return None

        return text[:12000]


document_context_service = DocumentContextService