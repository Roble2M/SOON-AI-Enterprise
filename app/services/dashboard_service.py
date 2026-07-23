from collections import Counter
import os

from app.database.session import SessionLocal
from app.models.document import Document
from app.models.user import User


class DashboardService:

    def get_dashboard_data(self):
        db = SessionLocal()

        try:
            document_count = db.query(Document).count()
            user_count = db.query(User).count()

            recent_documents = (
                db.query(Document)
                .order_by(Document.created_at.desc())
                .limit(10)
                .all()
            )

            documents = db.query(Document).all()

            total_storage = (
                sum(doc.file_size for doc in documents)
                / (1024 * 1024)
            )

            extensions = [
                os.path.splitext(doc.original_name)[1].lower()
                for doc in documents
            ]

            counter = Counter(extensions)

            chart_labels = list(counter.keys())
            chart_values = list(counter.values())

            return {
                "title": "Dashboard",
                "document_count": document_count,
                "user_count": user_count,
                "recent_documents": recent_documents,
                "total_storage": round(total_storage, 2),
                "chart_labels": chart_labels,
                "chart_values": chart_values,
            }

        finally:
            db.close()


dashboard_service = DashboardService()