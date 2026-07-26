from sqlalchemy.orm import Session

from app.models.document import Document


class DocumentRepository:

    def __init__(self, db: Session):
        self.db = db

    # ----------------------------------------
    # Create
    # ----------------------------------------

    def create(self, document: Document):

        self.db.add(document)

        self.db.commit()

        self.db.refresh(document)

        return document

    # ----------------------------------------
    # List
    # ----------------------------------------

    def get_all(self):

        return (

            self.db.query(Document)

            .order_by(Document.created_at.desc())

            .all()

        )

    # ----------------------------------------
    # Get One
    # ----------------------------------------

    def get(self, document_id: int):

        return (

            self.db.query(Document)

            .filter(Document.id == document_id)

            .first()

        )

    # ----------------------------------------
    # Delete
    # ----------------------------------------

    def delete(self, document_id: int):

        document = self.get(document_id)

        if not document:

            return None

        self.db.delete(document)

        self.db.commit()

        return document

    # ----------------------------------------
    # Update Status
    # ----------------------------------------

    def update_status(
        self,
        document_id: int,
        status: str,
    ):

        document = self.get(document_id)

        if not document:

            return None

        document.status = status

        self.db.commit()

        self.db.refresh(document)

        return document