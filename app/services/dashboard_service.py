from app.database.session import SessionLocal
from app.repositories.dashboard_repository import DashboardRepository


class DashboardService:

    def get_dashboard_data(self):

        db = SessionLocal()

        try:

            repository = DashboardRepository(db)

            total_users = repository.total_users()
            total_chats = repository.total_chats()
            total_messages = repository.total_messages()
            total_documents = repository.total_documents()
            total_storage = repository.total_storage()

            recent_documents = repository.recent_documents()
            largest_files = repository.largest_files()
            recent_activities = repository.recent_activities()

            categories = repository.documents_by_type()

            # -------------------------
            # Network Monitoring
            # -------------------------

            network_total_devices = (
                repository.network_total_devices()
            )

            network_online_devices = (
                repository.network_online_devices()
            )

            network_offline_devices = (
                repository.network_offline_devices()
            )

            network_open_alerts = (
                repository.network_open_alerts()
            )

            network_critical_alerts = (
                repository.network_critical_alerts()
            )

            network_last_activity = (
                repository.network_last_activity()
            )

            average_messages = (
                total_messages / total_chats
                if total_chats > 0
                else 0
            )

            chart_labels = [
                row.category
                for row in categories
            ]

            chart_values = [
                row.documents
                for row in categories
            ]

            return {

                # -------------------------
                # Network Monitoring
                # -------------------------

                "network_total_devices":
                    network_total_devices,

                "network_online_devices":
                    network_online_devices,

                "network_offline_devices":
                    network_offline_devices,

                "network_open_alerts":
                    network_open_alerts,

                "network_critical_alerts":
                    network_critical_alerts,

                "network_last_activity":
                    (
                        network_last_activity.created_at.isoformat()
                        if network_last_activity
                        and network_last_activity.created_at
                        else None
                    ),

                # -------------------------
                # KPIs
                # -------------------------

                "total_users": total_users,
                "total_chats": total_chats,
                "total_messages": total_messages,
                "total_documents": total_documents,
                "total_storage": total_storage,
                "average_messages": round(
                    average_messages,
                    2,
                ),

                # -------------------------
                # Tables
                # -------------------------

                "recent_documents": recent_documents,
                "largest_files": largest_files,
                "recent_activities": recent_activities,

                # -------------------------
                # Charts
                # -------------------------

                "chart_labels": chart_labels,
                "chart_values": chart_values,

            }

        finally:

            db.close()


dashboard_service = DashboardService()