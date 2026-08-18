from app.repositories.document_analytics_repository import (
    DocumentAnalyticsRepository,
)


class DocumentAnalyticsService:

    def __init__(
        self,
        repository: DocumentAnalyticsRepository,
    ):
        self.repository = repository

    # -------------------------------------------------

    def overview(self):

        return {

            "total_documents":
                self.repository.total_documents(),

            "total_storage":
                self.repository.total_storage(),

            "total_categories":
                self.repository.total_categories(),

        }

    # -------------------------------------------------

    def recent(self):

        return self.repository.recent_documents()

    # -------------------------------------------------

    def largest_files(self):

        return self.repository.largest_files()

    # -------------------------------------------------

    def categories(self):

        rows = self.repository.documents_by_category()

        return [

            {
                "category": row.category,
                "documents": row.documents,
            }

            for row in rows

        ]