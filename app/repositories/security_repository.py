from sqlalchemy.orm import Session

from app.models.security_event import SecurityEvent


class SecurityRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_recent_events(self, limit: int = 20):

        return (
            self.db.query(SecurityEvent)
            .order_by(
                SecurityEvent.created_at.desc()
            )
            .limit(limit)
            .all()
        )

    def count_events(self):

        return (
            self.db.query(SecurityEvent)
            .count()
        )

    def count_failed(self):

        return (
            self.db.query(SecurityEvent)
            .filter(
                SecurityEvent.severity == "High"
            )
            .count()
        )

    def get_status(self):

        return {
            "system": "Secure",
            "threat_level": "Low",
            "blocked_ips": 0,
            "active_alerts": self.count_failed(),
        }