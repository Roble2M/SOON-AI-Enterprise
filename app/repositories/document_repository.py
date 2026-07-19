from sqlalchemy import func, or_
from sqlalchemy.orm import Session

from app.models.document import Document
from app.repositories.base_repository import BaseRepository


class DocumentRepository(BaseRepository[Document]):

    def __init__(self, db: Session):
        super().__init__(db, Document)

    def get_by_id(self, document_id: str):
        return (
            self.db.query(Document)
            .filter(Document.id == document_id)
            .first()
        )

    def search(
        self,
        search: str = "",
        skip: int = 0,
        limit: int = 20,
    ):
        query = self.db.query(Document)

        if search:
            query = query.filter(
                or_(
                    Document.filename.ilike(f"%{search}%"),
                    Document.original_name.ilike(f"%{search}%"),
                    Document.category.ilike(f"%{search}%"),
                )
            )

        total = query.count()

        documents = (
            query.order_by(Document.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

        return documents, total

    def total_storage(self):
        result = (
            self.db.query(func.sum(Document.file_size))
            .scalar()
        )
        return result or 0

    def total_categories(self):
        return (
            self.db.query(Document.category)
            .distinct()
            .count()
        )

    def recent_uploads(self, limit: int = 5):
        return (
            self.db.query(Document)
            .order_by(Document.created_at.desc())
            .limit(limit)
            .all()
        )