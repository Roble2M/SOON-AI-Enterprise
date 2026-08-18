from sqlalchemy import text
from sqlalchemy.orm import Session

from app.models.document import Document


class SystemStatusRepository:

    def __init__(self, db: Session):
        self.db = db

    # -------------------------------------------------
    # Database Health
    # -------------------------------------------------

    def check_database(self):
        try:
            self.db.execute(text("SELECT 1"))

            return {
                "status": "healthy",
                "message": "Database connection is healthy",
            }

        except Exception as e:
            return {
                "status": "error",
                "message": str(e),
            }

    # -------------------------------------------------
    # Document Storage
    # -------------------------------------------------

    def check_documents(self):
        try:
            total_documents = (
                self.db.query(Document)
                .count()
            )

            return {
                "status": "healthy",
                "message": "Document storage is accessible",
                "total_documents": total_documents,
            }

        except Exception as e:
            return {
                "status": "error",
                "message": str(e),
                "total_documents": 0,
            }

    # -------------------------------------------------
    # Overall Database Check
    # -------------------------------------------------

    def check(self):

        database = self.check_database()
        documents = self.check_documents()

        healthy = (
            database["status"] == "healthy"
            and documents["status"] == "healthy"
        )

        return {
            "status": "healthy" if healthy else "error",
            "database": database,
            "documents": documents,
        }