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

    def update_document(self, document):
        return self.repository.update(document)

        if document is None:
            return False

        self.repository.delete(document)
        return True

    def search_documents(
        self,
        search: str = "",
        page: int = 1,
        page_size: int = 20,
    ):
        skip = (page - 1) * page_size

        return self.repository.search(
            search=search,
            skip=skip,
            limit=page_size,
        )

    def dashboard_stats(self):
        return {
            "total_documents": self.repository.count(),
            "total_storage": self.repository.total_storage(),
            "categories": self.repository.total_categories(),
            "recent_uploads": len(
                self.repository.recent_uploads()
            ),
        }