from sqlalchemy.orm import Session

from app.models.api_key import ApiKey
from app.models.audit_log import AuditLog
from app.models.notification import Notification
from app.models.security_event import SecurityEvent
from app.models.user import User
from app.models.user_session import UserSession


class DashboardHomeRepository:

    def __init__(self, db: Session):
        self.db = db

    # -------------------------------------
    # Dashboard
    # -------------------------------------

    def dashboard(self):
        return {
            "statistics": self.statistics(),
            "notifications": self.recent_notifications(),
            "audit_logs": self.recent_audit_logs(),
            "security_events": self.recent_security_events(),
            "sessions": self.active_sessions(),
            "api_keys": self.api_keys(),
            "users": self.users(),
        }

    # -------------------------------------
    # Statistics
    # -------------------------------------

    def statistics(self):
        return {
            "users": self.db.query(User).count(),
            "notifications": self.db.query(Notification).count(),
            "api_keys": self.db.query(ApiKey).count(),
            "audit_logs": self.db.query(AuditLog).count(),
            "security_events": self.db.query(SecurityEvent).count(),
            "active_sessions": (
                self.db.query(UserSession)
                .filter(UserSession.is_active.is_(True))
                .count()
            ),
        }

    # -------------------------------------
    # Recent Notifications
    # -------------------------------------

    def recent_notifications(self, limit=5):
        return (
            self.db.query(Notification)
            .order_by(Notification.created_at.desc())
            .limit(limit)
            .all()
        )

    # -------------------------------------
    # Recent Audit Logs
    # -------------------------------------

    def recent_audit_logs(self, limit=10):
        return (
            self.db.query(AuditLog)
            .order_by(AuditLog.created_at.desc())
            .limit(limit)
            .all()
        )

    # -------------------------------------
    # Recent Security Events
    # -------------------------------------

    def recent_security_events(self, limit=10):
        return (
            self.db.query(SecurityEvent)
            .order_by(SecurityEvent.created_at.desc())
            .limit(limit)
            .all()
        )

    # -------------------------------------
    # Active Sessions
    # -------------------------------------

    def active_sessions(self):
        return (
            self.db.query(UserSession)
            .filter(UserSession.is_active.is_(True))
            .all()
        )

    # -------------------------------------
    # API Keys
    # -------------------------------------

    def api_keys(self):
        return self.db.query(ApiKey).all()

    # -------------------------------------
    # Users
    # -------------------------------------

    def users(self, limit=10):
        return (
            self.db.query(User)
            .order_by(User.created_at.desc())
            .limit(limit)
            .all()
        )