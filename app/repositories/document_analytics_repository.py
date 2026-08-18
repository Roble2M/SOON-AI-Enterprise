from sqlalchemy import func

from sqlalchemy.orm import Session

from app.models.document import Document


class DocumentAnalyticsRepository:

    def __init__(self, db: Session):
        self.db = db

    # -------------------------------------------------
    # Total Documents
    # -------------------------------------------------

    def total_documents(self):

        return (
            self.db.query(Document)
            .count()
        )

    # -------------------------------------------------
    # Total Size
    # -------------------------------------------------

    def total_storage(self):

        size = (
            self.db.query(
                func.sum(Document.file_size)
            )
            .scalar()
        )

        return size or 0

    # -------------------------------------------------
    # Categories
    # -------------------------------------------------

    def total_categories(self):

        return (
            self.db.query(
                Document.file_type
            )
            .distinct()
            .count()
        )

    # -------------------------------------------------
    # Recent Documents
    # -------------------------------------------------

    def recent_documents(
        self,
        limit: int = 10,
    ):

        return (
            self.db.query(Document)
            .order_by(
                Document.created_at.desc()
            )
            .limit(limit)
            .all()
        )

    # -------------------------------------------------
    # Largest Files
    # -------------------------------------------------

    def largest_files(
        self,
        limit: int = 5,
    ):

        return (
            self.db.query(Document)
            .order_by(
                Document.file_size.desc()
            )
            .limit(limit)
            .all()
        )


    # -------------------------------------------------
    # Documents By Category
    # -------------------------------------------------

    def documents_by_category(self):

        return (
            self.db.query(
                Document.file_type.label("category"),
                func.count(Document.id).label("documents")
            )
            .group_by(Document.file_type)
            .order_by(func.count(Document.id).desc())
            .all()
        )