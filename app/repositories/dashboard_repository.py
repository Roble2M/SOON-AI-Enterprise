from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.user import User
from app.models.chat import ChatSession, ChatMessage
from app.models.document import Document
from app.models.network_device import NetworkDevice
from app.models.network_alert import NetworkAlert
from app.models.activity import Activity


class DashboardRepository:

    def __init__(self, db: Session):
        self.db = db

    # -------------------------------------------------
    # Users
    # -------------------------------------------------

    def total_users(self):
        return self.db.query(User).count()

    # -------------------------------------------------
    # Chat Sessions
    # -------------------------------------------------

    def total_chats(self):
        return self.db.query(ChatSession).count()

    # -------------------------------------------------
    # Messages
    # -------------------------------------------------

    def total_messages(self):
        return self.db.query(ChatMessage).count()

    # -------------------------------------------------
    # Documents
    # -------------------------------------------------

    def total_documents(self):
        return self.db.query(Document).count()

    # -------------------------------------------------
    # Storage
    # -------------------------------------------------

    def total_storage(self):
        return (
            self.db.query(
                func.sum(Document.file_size)
            ).scalar()
            or 0
        )

    # -------------------------------------------------
    # Recent Documents
    # -------------------------------------------------

    def recent_documents(self, limit: int = 5):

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

    def largest_files(self, limit: int = 5):

        return (
            self.db.query(Document)
            .order_by(
                Document.file_size.desc()
            )
            .limit(limit)
            .all()
        )

    # -------------------------------------------------
    # Documents By Type
    # -------------------------------------------------

    def documents_by_type(self):

        return (
            self.db.query(
                Document.file_type.label("category"),
                func.count(Document.id).label("documents")
            )
            .group_by(
                Document.file_type
            )
            .order_by(
                func.count(Document.id).desc()
            )
            .all()
        )

    # -------------------------------------------------
    # Recent Activities
    # -------------------------------------------------

    def recent_activities(self, limit: int = 10):

        from app.models.activity import Activity

        return (
            self.db.query(Activity)
            .order_by(
                Activity.created_at.desc()
            )
            .limit(limit)
            .all()
        )

    # -------------------------------------------------
    # Network Monitoring
    # -------------------------------------------------

    def network_total_devices(self):

        return (
            self.db.query(NetworkDevice)
            .count()
        )

    def network_online_devices(self):

        return (
            self.db.query(NetworkDevice)
            .filter(
                NetworkDevice.status == "online"
            )
            .count()
        )

    def network_offline_devices(self):

        return (
            self.db.query(NetworkDevice)
            .filter(
                NetworkDevice.status == "offline"
            )
            .count()
        )

    def network_open_alerts(self):

        return (
            self.db.query(NetworkAlert)
            .filter(
                NetworkAlert.status == "open"
            )
            .count()
        )

    def network_critical_alerts(self):

        return (
            self.db.query(NetworkAlert)
            .filter(
                NetworkAlert.status == "open",
                NetworkAlert.severity == "critical",
            )
            .count()
        )

    def network_last_activity(self):

        return (
            self.db.query(Activity)
            .filter(
                Activity.activity_type == "network"
            )
            .order_by(
                Activity.created_at.desc()
            )
            .first()
        )