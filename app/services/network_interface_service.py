from datetime import datetime

from app.database.session import SessionLocal
from app.models.network_interface import NetworkInterface
from app.repositories.network_interface_repository import (
    NetworkInterfaceRepository,
)
from app.repositories.network_device_repository import (
    NetworkDeviceRepository,
)
from app.services.network_activity_service import (
    network_activity_service,
)


class NetworkInterfaceService:

    # -------------------------------------------------
    # List
    # -------------------------------------------------

    def get_all_interfaces(self):

        db = SessionLocal()

        try:
            repository = NetworkInterfaceRepository(db)

            return repository.get_all()

        finally:
            db.close()

    # -------------------------------------------------
    # Get by ID
    # -------------------------------------------------

    def get_interface(self, interface_id: int):

        db = SessionLocal()

        try:
            repository = NetworkInterfaceRepository(db)

            return repository.get_by_id(interface_id)

        finally:
            db.close()

    # -------------------------------------------------
    # Get by Device
    # -------------------------------------------------

    def get_device_interfaces(self, device_id: int):

        db = SessionLocal()

        try:
            device_repository = NetworkDeviceRepository(db)

            device = device_repository.get_by_id(device_id)

            if not device:
                return None

            repository = NetworkInterfaceRepository(db)

            return repository.get_by_device(device_id)

        finally:
            db.close()

    # -------------------------------------------------
    # Create
    # -------------------------------------------------

    def create_interface(
        self,
        device_id: int,
        name: str,
        description: str | None = None,
        interface_type: str | None = None,
        status: str = "unknown",
        rx_rate: float = 0,
        tx_rate: float = 0,
        last_seen=None,
    ):

        db = SessionLocal()

        try:

            device_repository = NetworkDeviceRepository(db)

            device = device_repository.get_by_id(device_id)

            if not device:
                raise ValueError(
                    "Network device not found"
                )

            interface = NetworkInterface(
                device_id=device_id,
                name=name,
                description=description,
                interface_type=interface_type,
                status=status,
                rx_rate=rx_rate,
                tx_rate=tx_rate,
                last_seen=last_seen,
            )

            repository = NetworkInterfaceRepository(db)

            interface = repository.create(interface)

            # -----------------------------------------
            # Activity Log
            # -----------------------------------------

            network_activity_service.log(
                action="create",
                title=(
                    f"Created network interface: "
                    f"{interface.name}"
                ),
                description=(
                    f"Interface {interface.name} "
                    f"was created on device "
                    f"{device.name}."
                ),
                entity_type="network_interface",
                entity_id=interface.id,
                status="success",
            )

            return interface

        finally:
            db.close()

    # -------------------------------------------------
    # Update
    # -------------------------------------------------

    def update_interface(
        self,
        interface_id: int,
        device_id: int,
        name: str,
        description: str | None = None,
        interface_type: str | None = None,
        status: str = "unknown",
        rx_rate: float = 0,
        tx_rate: float = 0,
        last_seen=None,
    ):

        db = SessionLocal()

        try:

            repository = NetworkInterfaceRepository(db)

            interface = repository.get_by_id(
                interface_id
            )

            if not interface:
                return None

            device_repository = NetworkDeviceRepository(db)

            device = device_repository.get_by_id(
                device_id
            )

            if not device:
                raise ValueError(
                    "Network device not found"
                )

            interface.device_id = device_id
            interface.name = name
            interface.description = description
            interface.interface_type = interface_type
            interface.status = status
            interface.rx_rate = rx_rate
            interface.tx_rate = tx_rate
            interface.last_seen = last_seen
            interface.updated_at = datetime.utcnow()

            interface = repository.update(interface)

            # -----------------------------------------
            # Activity Log
            # -----------------------------------------

            network_activity_service.log(
                action="update",
                title=(
                    f"Updated network interface: "
                    f"{interface.name}"
                ),
                description=(
                    f"Interface {interface.name} "
                    f"on device {device.name} "
                    f"was updated."
                ),
                entity_type="network_interface",
                entity_id=interface.id,
                status="success",
            )

            return interface

        finally:
            db.close()

    # -------------------------------------------------
    # Delete
    # -------------------------------------------------

    def delete_interface(self, interface_id: int):

        db = SessionLocal()

        try:

            repository = NetworkInterfaceRepository(db)

            interface = repository.get_by_id(
                interface_id
            )

            if not interface:
                return False

            # -----------------------------------------
            # Save values before deletion
            # -----------------------------------------

            interface_name = interface.name
            entity_id = interface.id
            device_id = interface.device_id

            device_repository = NetworkDeviceRepository(db)

            device = device_repository.get_by_id(
                device_id
            )

            device_name = (
                device.name
                if device
                else f"Device #{device_id}"
            )

            repository.delete(interface)

            # -----------------------------------------
            # Activity Log
            # -----------------------------------------

            network_activity_service.log(
                action="delete",
                title=(
                    f"Deleted network interface: "
                    f"{interface_name}"
                ),
                description=(
                    f"Interface {interface_name} "
                    f"was deleted from device "
                    f"{device_name}."
                ),
                entity_type="network_interface",
                entity_id=entity_id,
                status="success",
            )

            return True

        finally:
            db.close()

    # -------------------------------------------------
    # Search
    # -------------------------------------------------

    def search_interfaces(self, query: str):

        db = SessionLocal()

        try:
            repository = NetworkInterfaceRepository(db)

            return repository.search(query)

        finally:
            db.close()

    # -------------------------------------------------
    # Status
    # -------------------------------------------------

    def get_interfaces_by_status(self, status: str):

        db = SessionLocal()

        try:
            repository = NetworkInterfaceRepository(db)

            return repository.get_by_status(status)

        finally:
            db.close()


network_interface_service = NetworkInterfaceService()