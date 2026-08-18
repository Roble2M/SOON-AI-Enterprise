from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.network_device import NetworkDevice
from app.models.network_interface import NetworkInterface
from app.models.network_link import NetworkLink
from app.models.network_alert import NetworkAlert


class NetworkRepository:

    def __init__(self, db: Session):
        self.db = db

    # -------------------------------------------------
    # Devices
    # -------------------------------------------------

    def total_devices(self):
        return self.db.query(NetworkDevice).count()

    def online_devices(self):
        return (
            self.db.query(NetworkDevice)
            .filter(NetworkDevice.status == "online")
            .count()
        )

    def offline_devices(self):
        return (
            self.db.query(NetworkDevice)
            .filter(NetworkDevice.status == "offline")
            .count()
        )

    def unknown_devices(self):
        return (
            self.db.query(NetworkDevice)
            .filter(NetworkDevice.status == "unknown")
            .count()
        )

    def recent_devices(self, limit: int = 10):

        return (
            self.db.query(NetworkDevice)
            .order_by(
                NetworkDevice.created_at.desc()
            )
            .limit(limit)
            .all()
        )

    def get_devices(self):

        return (
            self.db.query(NetworkDevice)
            .order_by(
                NetworkDevice.name.asc()
            )
            .all()
        )

    def get_device(self, device_id: int):

        return (
            self.db.query(NetworkDevice)
            .filter(
                NetworkDevice.id == device_id
            )
            .first()
        )

    # -------------------------------------------------
    # Interfaces
    # -------------------------------------------------

    def total_interfaces(self):

        return self.db.query(NetworkInterface).count()

    def online_interfaces(self):

        return (
            self.db.query(NetworkInterface)
            .filter(NetworkInterface.status == "up")
            .count()
        )

    def offline_interfaces(self):

        return (
            self.db.query(NetworkInterface)
            .filter(NetworkInterface.status == "down")
            .count()
        )

    def get_interfaces(self):

        return (
            self.db.query(NetworkInterface)
            .order_by(
                NetworkInterface.name.asc()
            )
            .all()
        )

    def get_device_interfaces(
        self,
        device_id: int,
    ):

        return (
            self.db.query(NetworkInterface)
            .filter(
                NetworkInterface.device_id == device_id
            )
            .order_by(
                NetworkInterface.name.asc()
            )
            .all()
        )

    # -------------------------------------------------
    # Links
    # -------------------------------------------------

    def total_links(self):

        return self.db.query(NetworkLink).count()

    def online_links(self):

        return (
            self.db.query(NetworkLink)
            .filter(NetworkLink.status == "up")
            .count()
        )

    def offline_links(self):

        return (
            self.db.query(NetworkLink)
            .filter(NetworkLink.status == "down")
            .count()
        )

    def get_links(self):

        return (
            self.db.query(NetworkLink)
            .order_by(
                NetworkLink.created_at.desc()
            )
            .all()
        )

    # -------------------------------------------------
    # Alerts
    # -------------------------------------------------

    def total_alerts(self):

        return self.db.query(NetworkAlert).count()

    def open_alerts(self):

        return (
            self.db.query(NetworkAlert)
            .filter(NetworkAlert.status == "open")
            .count()
        )

    def critical_alerts(self):

        return (
            self.db.query(NetworkAlert)
            .filter(
                NetworkAlert.severity == "critical",
                NetworkAlert.status == "open",
            )
            .count()
        )

    def recent_alerts(self, limit: int = 10):

        return (
            self.db.query(NetworkAlert)
            .order_by(
                NetworkAlert.created_at.desc()
            )
            .limit(limit)
            .all()
        )