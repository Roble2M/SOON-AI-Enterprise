from sqlalchemy.orm import Session

from app.models.network_interface import NetworkInterface


class NetworkInterfaceRepository:

    def __init__(self, db: Session):
        self.db = db

    # -------------------------------------------------
    # List
    # -------------------------------------------------

    def get_all(self):

        return (
            self.db.query(NetworkInterface)
            .order_by(NetworkInterface.name.asc())
            .all()
        )

    # -------------------------------------------------
    # Get by ID
    # -------------------------------------------------

    def get_by_id(self, interface_id: int):

        return (
            self.db.query(NetworkInterface)
            .filter(
                NetworkInterface.id == interface_id
            )
            .first()
        )

    # -------------------------------------------------
    # Get by Device
    # -------------------------------------------------

    def get_by_device(self, device_id: int):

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
    # Create
    # -------------------------------------------------

    def create(self, interface):

        self.db.add(interface)
        self.db.commit()
        self.db.refresh(interface)

        return interface

    # -------------------------------------------------
    # Update
    # -------------------------------------------------

    def update(self, interface):

        self.db.commit()
        self.db.refresh(interface)

        return interface

    # -------------------------------------------------
    # Delete
    # -------------------------------------------------

    def delete(self, interface):

        self.db.delete(interface)
        self.db.commit()

    # -------------------------------------------------
    # Search
    # -------------------------------------------------

    def search(self, query: str):

        search = f"%{query}%"

        return (
            self.db.query(NetworkInterface)
            .filter(
                (NetworkInterface.name.ilike(search))
                | (
                    NetworkInterface.description.ilike(search)
                )
                | (
                    NetworkInterface.interface_type.ilike(search)
                )
            )
            .order_by(
                NetworkInterface.name.asc()
            )
            .all()
        )

    # -------------------------------------------------
    # Status
    # -------------------------------------------------

    def get_by_status(self, status: str):

        return (
            self.db.query(NetworkInterface)
            .filter(
                NetworkInterface.status == status
            )
            .order_by(
                NetworkInterface.name.asc()
            )
            .all()
        )