from app.database.session import SessionLocal
from app.repositories.network_repository import NetworkRepository


class NetworkService:

    def get_network_dashboard(self):

        db = SessionLocal()

        try:

            repository = NetworkRepository(db)

            total_devices = repository.total_devices()
            online_devices = repository.online_devices()
            offline_devices = repository.offline_devices()
            unknown_devices = repository.unknown_devices()

            total_interfaces = repository.total_interfaces()
            online_interfaces = repository.online_interfaces()
            offline_interfaces = repository.offline_interfaces()

            total_links = repository.total_links()
            online_links = repository.online_links()
            offline_links = repository.offline_links()

            total_alerts = repository.total_alerts()
            open_alerts = repository.open_alerts()
            critical_alerts = repository.critical_alerts()

            recent_devices = repository.recent_devices()
            recent_alerts = repository.recent_alerts()

            return {

                # -------------------------
                # Device KPIs
                # -------------------------

                "total_devices": total_devices,
                "online_devices": online_devices,
                "offline_devices": offline_devices,
                "unknown_devices": unknown_devices,

                # -------------------------
                # Interface KPIs
                # -------------------------

                "total_interfaces": total_interfaces,
                "online_interfaces": online_interfaces,
                "offline_interfaces": offline_interfaces,

                # -------------------------
                # Link KPIs
                # -------------------------

                "total_links": total_links,
                "online_links": online_links,
                "offline_links": offline_links,

                # -------------------------
                # Alert KPIs
                # -------------------------

                "total_alerts": total_alerts,
                "open_alerts": open_alerts,
                "critical_alerts": critical_alerts,

                # -------------------------
                # Tables
                # -------------------------

                "recent_devices": recent_devices,
                "recent_alerts": recent_alerts,
            }

        finally:

            db.close()


network_service = NetworkService()