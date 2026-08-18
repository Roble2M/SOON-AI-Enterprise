from app.database.session import SessionLocal
from app.models.network_device import NetworkDevice
from app.repositories.network_device_repository import (
    NetworkDeviceRepository,
)
from app.services.network_activity_service import (
    network_activity_service,
)


class NetworkDeviceService:

    # -------------------------------------------------
    # List Devices
    # -------------------------------------------------

    def get_all_devices(self):

        db = SessionLocal()

        try:

            repository = NetworkDeviceRepository(db)

            return repository.get_all()

        finally:

            db.close()

    # -------------------------------------------------
    # Get Device
    # -------------------------------------------------

    def get_device(self, device_id: int):

        db = SessionLocal()

        try:

            repository = NetworkDeviceRepository(db)

            return repository.get_by_id(device_id)

        finally:

            db.close()

    # -------------------------------------------------
    # Create Device
    # -------------------------------------------------

    def create_device(
        self,
        name: str,
        hostname: str | None,
        ip_address: str,
        vendor: str | None,
        model: str | None,
        device_type: str,
        location: str | None,
        status: str,
        monitoring_enabled: bool,
    ):

        db = SessionLocal()

        try:

            repository = NetworkDeviceRepository(db)

            device = NetworkDevice(
                name=name,
                hostname=hostname,
                ip_address=ip_address,
                vendor=vendor,
                model=model,
                device_type=device_type,
                location=location,
                status=status,
                monitoring_enabled=monitoring_enabled,
            )

            device = repository.create(device)

            # -----------------------------------------
            # Activity Log
            # -----------------------------------------

            network_activity_service.log(
                action="create",
                title=f"Created network device: {device.name}",
                description=(
                    f"Network device {device.name} "
                    f"({device.ip_address}) was created."
                ),
                entity_type="network_device",
                entity_id=device.id,
                status="success",
            )

            return device

        finally:

            db.close()

    # -------------------------------------------------
    # Update Device
    # -------------------------------------------------

    def update_device(
        self,
        device_id: int,
        name: str,
        hostname: str | None,
        ip_address: str,
        vendor: str | None,
        model: str | None,
        device_type: str,
        location: str | None,
        status: str,
        monitoring_enabled: bool,
    ):

        db = SessionLocal()

        try:

            repository = NetworkDeviceRepository(db)

            device = repository.get_by_id(device_id)

            if not device:
                return None

            device.name = name
            device.hostname = hostname
            device.ip_address = ip_address
            device.vendor = vendor
            device.model = model
            device.device_type = device_type
            device.location = location
            device.status = status
            device.monitoring_enabled = monitoring_enabled

            device = repository.update(device)

            # -----------------------------------------
            # Activity Log
            # -----------------------------------------

            network_activity_service.log(
                action="update",
                title=f"Updated network device: {device.name}",
                description=(
                    f"Network device {device.name} "
                    f"({device.ip_address}) was updated."
                ),
                entity_type="network_device",
                entity_id=device.id,
                status="success",
            )

            return device

        finally:

            db.close()

    # -------------------------------------------------
    # Delete Device
    # -------------------------------------------------

    def delete_device(self, device_id: int):

        db = SessionLocal()

        try:

            repository = NetworkDeviceRepository(db)

            device = repository.get_by_id(device_id)

            if not device:
                return False

            # -----------------------------------------
            # Save values before deletion
            # -----------------------------------------

            device_name = device.name
            device_ip = device.ip_address
            entity_id = device.id

            repository.delete(device)

            # -----------------------------------------
            # Activity Log
            # -----------------------------------------

            network_activity_service.log(
                action="delete",
                title=f"Deleted network device: {device_name}",
                description=(
                    f"Network device {device_name} "
                    f"({device_ip}) was deleted."
                ),
                entity_type="network_device",
                entity_id=entity_id,
                status="success",
            )

            return True

        finally:

            db.close()

    # -------------------------------------------------
    # Search
    # -------------------------------------------------

    def search_devices(self, query: str):

        db = SessionLocal()

        try:

            repository = NetworkDeviceRepository(db)

            return repository.search(query)

        finally:

            db.close()

    # -------------------------------------------------
    # Filter by Status
    # -------------------------------------------------

    def get_devices_by_status(self, status: str):

        db = SessionLocal()

        try:

            repository = NetworkDeviceRepository(db)

            return repository.get_by_status(status)

        finally:

            db.close()


network_device_service = NetworkDeviceService()