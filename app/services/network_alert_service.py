from datetime import datetime

from app.database.session import SessionLocal
from app.models.network_alert import NetworkAlert
from app.repositories.network_alert_repository import (
    NetworkAlertRepository,
)
from app.services.network_activity_service import (
    network_activity_service,
)


class NetworkAlertService:

    # -------------------------------------------------
    # List Alerts
    # -------------------------------------------------

    def get_all_alerts(self):

        db = SessionLocal()

        try:

            repository = NetworkAlertRepository(db)

            return repository.get_all()

        finally:

            db.close()

    # -------------------------------------------------
    # Get Alert
    # -------------------------------------------------

    def get_alert(self, alert_id: int):

        db = SessionLocal()

        try:

            repository = NetworkAlertRepository(db)

            return repository.get_by_id(alert_id)

        finally:

            db.close()

    # -------------------------------------------------
    # Create Alert
    # -------------------------------------------------

    def create_alert(
        self,
        title: str,
        message: str | None = None,
        severity: str = "info",
        status: str = "open",
        device_id: int | None = None,
        interface_id: int | None = None,
    ):

        db = SessionLocal()

        try:

            repository = NetworkAlertRepository(db)

            alert = NetworkAlert(
                device_id=device_id,
                interface_id=interface_id,
                severity=severity,
                title=title,
                message=message,
                status=status,
            )

            alert = repository.create(alert)

            # -----------------------------------------
            # Activity Log
            # -----------------------------------------

            network_activity_service.log(
                action="create",
                title=f"Created network alert: {alert.title}",
                description=(
                    f"Network alert '{alert.title}' "
                    f"was created with severity "
                    f"{alert.severity}."
                ),
                entity_type="network_alert",
                entity_id=alert.id,
                status="success",
            )

            return alert

        finally:

            db.close()

    # -------------------------------------------------
    # Update Alert
    # -------------------------------------------------

    def update_alert(
        self,
        alert_id: int,
        title: str,
        message: str | None = None,
        severity: str = "info",
        status: str = "open",
        device_id: int | None = None,
        interface_id: int | None = None,
    ):

        db = SessionLocal()

        try:

            repository = NetworkAlertRepository(db)

            alert = repository.get_by_id(alert_id)

            if not alert:
                return None

            alert.device_id = device_id
            alert.interface_id = interface_id
            alert.severity = severity
            alert.title = title
            alert.message = message
            alert.status = status

            if status == "resolved":

                if alert.resolved_at is None:
                    alert.resolved_at = datetime.utcnow()

            else:

                alert.resolved_at = None

            alert = repository.update(alert)

            # -----------------------------------------
            # Activity Log
            # -----------------------------------------

            network_activity_service.log(
                action="update",
                title=f"Updated network alert: {alert.title}",
                description=(
                    f"Network alert '{alert.title}' "
                    f"was updated. Severity: "
                    f"{alert.severity}, Status: "
                    f"{alert.status}."
                ),
                entity_type="network_alert",
                entity_id=alert.id,
                status="success",
            )

            return alert

        finally:

            db.close()

    # -------------------------------------------------
    # Resolve Alert
    # -------------------------------------------------

    def resolve_alert(self, alert_id: int):

        db = SessionLocal()

        try:

            repository = NetworkAlertRepository(db)

            alert = repository.get_by_id(alert_id)

            if not alert:
                return None

            alert.status = "resolved"
            alert.resolved_at = datetime.utcnow()

            alert = repository.update(alert)

            # -----------------------------------------
            # Activity Log
            # -----------------------------------------

            network_activity_service.log(
                action="resolve",
                title=f"Resolved network alert: {alert.title}",
                description=(
                    f"Network alert '{alert.title}' "
                    f"was resolved."
                ),
                entity_type="network_alert",
                entity_id=alert.id,
                status="success",
            )

            return alert

        finally:

            db.close()

    # -------------------------------------------------
    # Delete Alert
    # -------------------------------------------------

    def delete_alert(self, alert_id: int):

        db = SessionLocal()

        try:

            repository = NetworkAlertRepository(db)

            alert = repository.get_by_id(alert_id)

            if not alert:
                return False

            # -----------------------------------------
            # Save values before deletion
            # -----------------------------------------

            alert_title = alert.title
            entity_id = alert.id

            repository.delete(alert)

            # -----------------------------------------
            # Activity Log
            # -----------------------------------------

            network_activity_service.log(
                action="delete",
                title=f"Deleted network alert: {alert_title}",
                description=(
                    f"Network alert '{alert_title}' "
                    f"was deleted."
                ),
                entity_type="network_alert",
                entity_id=entity_id,
                status="success",
            )

            return True

        finally:

            db.close()

    # -------------------------------------------------
    # Filter by Status
    # -------------------------------------------------

    def get_alerts_by_status(self, status: str):

        db = SessionLocal()

        try:

            repository = NetworkAlertRepository(db)

            return repository.get_by_status(status)

        finally:

            db.close()

    # -------------------------------------------------
    # Filter by Severity
    # -------------------------------------------------

    def get_alerts_by_severity(self, severity: str):

        db = SessionLocal()

        try:

            repository = NetworkAlertRepository(db)

            return repository.get_by_severity(severity)

        finally:

            db.close()

    # -------------------------------------------------
    # Open Alerts
    # -------------------------------------------------

    def get_open_alerts(self):

        db = SessionLocal()

        try:

            repository = NetworkAlertRepository(db)

            return repository.get_open()

        finally:

            db.close()

    # -------------------------------------------------
    # Critical Alerts
    # -------------------------------------------------

    def get_critical_alerts(self):

        db = SessionLocal()

        try:

            repository = NetworkAlertRepository(db)

            return repository.get_critical()

        finally:

            db.close()


network_alert_service = NetworkAlertService()