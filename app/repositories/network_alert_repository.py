from sqlalchemy.orm import Session

from app.models.network_alert import NetworkAlert


class NetworkAlertRepository:

    def __init__(self, db: Session):
        self.db = db

    # -------------------------------------------------
    # List Alerts
    # -------------------------------------------------

    def get_all(self):

        return (
            self.db.query(NetworkAlert)
            .order_by(NetworkAlert.created_at.desc())
            .all()
        )

    # -------------------------------------------------
    # Get by ID
    # -------------------------------------------------

    def get_by_id(self, alert_id: int):

        return (
            self.db.query(NetworkAlert)
            .filter(
                NetworkAlert.id == alert_id
            )
            .first()
        )

    # -------------------------------------------------
    # Create
    # -------------------------------------------------

    def create(self, alert):

        self.db.add(alert)
        self.db.commit()
        self.db.refresh(alert)

        return alert

    # -------------------------------------------------
    # Update
    # -------------------------------------------------

    def update(self, alert):

        self.db.commit()
        self.db.refresh(alert)

        return alert

    # -------------------------------------------------
    # Delete
    # -------------------------------------------------

    def delete(self, alert):

        self.db.delete(alert)
        self.db.commit()

    # -------------------------------------------------
    # Status
    # -------------------------------------------------

    def get_by_status(self, status: str):

        return (
            self.db.query(NetworkAlert)
            .filter(
                NetworkAlert.status == status
            )
            .order_by(
                NetworkAlert.created_at.desc()
            )
            .all()
        )

    # -------------------------------------------------
    # Severity
    # -------------------------------------------------

    def get_by_severity(self, severity: str):

        return (
            self.db.query(NetworkAlert)
            .filter(
                NetworkAlert.severity == severity
            )
            .order_by(
                NetworkAlert.created_at.desc()
            )
            .all()
        )

    # -------------------------------------------------
    # Open Alerts
    # -------------------------------------------------

    def get_open(self):

        return (
            self.db.query(NetworkAlert)
            .filter(
                NetworkAlert.status == "open"
            )
            .order_by(
                NetworkAlert.created_at.desc()
            )
            .all()
        )

    # -------------------------------------------------
    # Critical Alerts
    # -------------------------------------------------

    def get_critical(self):

        return (
            self.db.query(NetworkAlert)
            .filter(
                NetworkAlert.severity == "critical",
                NetworkAlert.status == "open",
            )
            .order_by(
                NetworkAlert.created_at.desc()
            )
            .all()
        )

    # -------------------------------------------------
    # Open Alert by Device
    # -------------------------------------------------

    def get_open_by_device(
        self,
        device_id: int,
        title: str | None = None,
    ):

        query = (
            self.db.query(NetworkAlert)
            .filter(
                NetworkAlert.device_id == device_id,
                NetworkAlert.status == "open",
            )
        )

        if title:
            query = query.filter(
                NetworkAlert.title == title
            )

        return (
            query
            .order_by(
                NetworkAlert.created_at.desc()
            )
            .first()
        )