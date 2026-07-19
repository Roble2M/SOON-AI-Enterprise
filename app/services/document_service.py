from app.repositories.document_repository import DocumentRepository


class DocumentService:

    def __init__(self, repository: DocumentRepository):
        self.repository = repository

    def list_documents(self):
        return self.repository.list()

    def get_document(self, document_id: str):
        return self.repository.get_by_id(document_id)

    def count_documents(self):
        return self.repository.count()

    def create_document(self, **kwargs):
        return self.repository.create(**kwargs)

    def delete_document(self, document_id: str):
        document = self.repository.get_by_id(document_id)

        if document is None:
            return False

        self.repository.delete(document)

        return True