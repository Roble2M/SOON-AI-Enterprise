from app.repositories.document_repository import DocumentRepository
from app.services.ai.document_loader import document_loader


class KnowledgeBaseService:

    def __init__(self, db):
        self.db = db
        self.repo = DocumentRepository(db)

    def get_all_documents(self):
        return self.repo.get_all()

    def load_document(self, document):

        try:
            text = document_loader.load(
                document.storage_path
            )

        except ValueError:
            # Skip unsupported document types
            return None

        return {
            "id": document.id,
            "name": document.original_name,
            "type": document.file_type,
            "text": text,
        }

    def load_all(self):

        documents = []

        for doc in self.get_all_documents():

            loaded = self.load_document(doc)

            if loaded:
                documents.append(loaded)

        return documents


knowledge_base_service = KnowledgeBaseService