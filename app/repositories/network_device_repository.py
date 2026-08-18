from sqlalchemy.orm import Session

from app.models.network_device import NetworkDevice


class NetworkDeviceRepository:

    def __init__(self, db: Session):
        self.db = db

    # -------------------------------------------------
    # List
    # -------------------------------------------------

    def get_all(self):

        return (
            self.db.query(NetworkDevice)
            .order_by(NetworkDevice.created_at.desc())
            .all()
        )

    # -------------------------------------------------
    # Get by ID
    # -------------------------------------------------

    def get_by_id(self, device_id: int):

        return (
            self.db.query(NetworkDevice)
            .filter(
                NetworkDevice.id == device_id
            )
            .first()
        )

    # -------------------------------------------------
    # Create
    # -------------------------------------------------

    def create(self, device):

        self.db.add(device)
        self.db.commit()
        self.db.refresh(device)

        return device

    # -------------------------------------------------
    # Update
    # -------------------------------------------------

    def update(self, device):

        self.db.commit()
        self.db.refresh(device)

        return device

    # -------------------------------------------------
    # Delete
    # -------------------------------------------------

    def delete(self, device):

        self.db.delete(device)
        self.db.commit()

    # -------------------------------------------------
    # Search
    # -------------------------------------------------

    def search(self, query: str):

        search = f"%{query}%"

        return (
            self.db.query(NetworkDevice)
            .filter(
                (NetworkDevice.name.ilike(search))
                | (
                    NetworkDevice.ip_address.ilike(
                        search
                    )
                )
                | (
                    NetworkDevice.vendor.ilike(
                        search
                    )
                )
            )
            .order_by(
                NetworkDevice.created_at.desc()
            )
            .all()
        )

    # -------------------------------------------------
    # Status
    # -------------------------------------------------

    def get_by_status(self, status: str):

        return (
            self.db.query(NetworkDevice)
            .filter(
                NetworkDevice.status == status
            )
            .order_by(
                NetworkDevice.name.asc()
            )
            .all()
        )