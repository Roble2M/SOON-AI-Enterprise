import platform
import subprocess

from app.database.session import SessionLocal
from app.models.network_device import NetworkDevice
from app.repositories.network_alert_repository import (
    NetworkAlertRepository,
)
from app.services.network_activity_service import (
    network_activity_service,
)


class NetworkMonitoringService:

    # -------------------------------------------------
    # Reachability Check
    # -------------------------------------------------

    def check_reachability(
        self,
        ip_address: str,
        timeout: int = 2,
    ) -> bool:

        system = platform.system().lower()

        if system == "windows":

            command = [
                "ping",
                "-n",
                "1",
                "-w",
                str(timeout * 1000),
                ip_address,
            ]

        else:

            command = [
                "ping",
                "-c",
                "1",
                "-W",
                str(timeout),
                ip_address,
            ]

        try:

            result = subprocess.run(
                command,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=timeout + 2,
            )

            return result.returncode == 0

        except (
            subprocess.TimeoutExpired,
            OSError,
        ):

            return False

    # -------------------------------------------------
    # Check Single Device
    # -------------------------------------------------

    def check_device(
        self,
        device_id: int,
        timeout: int = 2,
        force_reachable: bool | None = None,
    ):

        db = SessionLocal()

        try:

            device = (
                db.query(NetworkDevice)
                .filter(
                    NetworkDevice.id == device_id
                )
                .first()
            )

            if not device:
                return None

            if not device.monitoring_enabled:

                return {
                    "device_id": device.id,
                    "status": device.status,
                    "monitoring": False,
                    "changed": False,
                }

            old_status = device.status

            if force_reachable is None:
                reachable = self.check_reachability(
                    device.ip_address,
                    timeout=timeout,
                )

            else:
                reachable = force_reachable

            new_status = (
                "online"
                if reachable
                else "offline"
            )

            status_changed = (
                old_status != new_status
            )

            device.status = new_status

            db.commit()
            db.refresh(device)

            alert_repository = (
                NetworkAlertRepository(db)
            )

            offline_title = (
                f"Network device offline: "
                f"{device.name}"
            )

            open_alert = (
                alert_repository
                .get_open_by_device(
                    device.id,
                    title=offline_title,
                )
            )

            # -----------------------------------------
            # Device Became Offline
            # -----------------------------------------

            if new_status == "offline":

                if not open_alert:

                    from app.models.network_alert import (
                        NetworkAlert,
                    )

                    alert = NetworkAlert(
                        device_id=device.id,
                        severity="critical",
                        title=offline_title,
                        message=(
                            f"Device {device.name} "
                            f"({device.ip_address}) "
                            f"is unreachable."
                        ),
                        status="open",
                    )

                    alert_repository.create(
                        alert
                    )

                if status_changed:

                    network_activity_service.log(
                        action="device_offline",
                        title=(
                            f"Device offline: "
                            f"{device.name}"
                        ),
                        description=(
                            f"{device.name} "
                            f"({device.ip_address}) "
                            f"is unreachable."
                        ),
                        entity_type="network_device",
                        entity_id=device.id,
                        status="success",
                    )

            # -----------------------------------------
            # Device Recovered
            # -----------------------------------------

            elif new_status == "online":

                if open_alert:

                    open_alert.status = (
                        "resolved"
                    )

                    from datetime import datetime

                    open_alert.resolved_at = (
                        datetime.utcnow()
                    )

                    alert_repository.update(
                        open_alert
                    )

                if status_changed:

                    network_activity_service.log(
                        action="device_online",
                        title=(
                            f"Device online: "
                            f"{device.name}"
                        ),
                        description=(
                            f"{device.name} "
                            f"({device.ip_address}) "
                            f"is reachable again."
                        ),
                        entity_type="network_device",
                        entity_id=device.id,
                        status="success",
                    )

            return {
                "device_id": device.id,
                "name": device.name,
                "ip_address": device.ip_address,
                "status": new_status,
                "previous_status": old_status,
                "monitoring": True,
                "reachable": reachable,
                "changed": status_changed,
            }

        finally:

            db.close()

    # -------------------------------------------------
    # Check All Monitored Devices
    # -------------------------------------------------

    def check_all_devices(
        self,
        timeout: int = 2,
    ):

        db = SessionLocal()

        try:

            devices = (
                db.query(NetworkDevice)
                .filter(
                    NetworkDevice.monitoring_enabled
                    == True
                )
                .all()
            )

            device_ids = [
                device.id
                for device in devices
            ]

        finally:

            db.close()

        results = []

        for device_id in device_ids:

            result = self.check_device(
                device_id=device_id,
                timeout=timeout,
            )

            if result:

                results.append(result)

        return {
            "total": len(results),
            "results": results,
        }


# -------------------------------------------------
# Global Instance
# -------------------------------------------------

network_monitoring_service = (
    NetworkMonitoringService()
)