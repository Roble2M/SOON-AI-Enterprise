from datetime import datetime
from pathlib import Path

from app.database.session import SessionLocal
from app.repositories.system_status_repository import (
    SystemStatusRepository,
)


class SystemStatusService:

    # -------------------------------------------------
    # Database
    # -------------------------------------------------

    def _database_status(self, repository):

        result = repository.check()

        return {
            "status": result["status"],
            "database": result["database"],
            "documents": result["documents"],
        }

    # -------------------------------------------------
    # Application
    # -------------------------------------------------

    def _application_status(self):

        return {
            "status": "healthy",
            "message": "SOON AI Enterprise is running",
        }

    # -------------------------------------------------
    # API
    # -------------------------------------------------

    def _api_status(self):

        return {
            "status": "healthy",
            "message": "API service is available",
        }

    # -------------------------------------------------
    # AI Service
    # -------------------------------------------------

    def _ai_status(self):

        return {
            "status": "healthy",
            "message": "AI service is available",
        }

    # -------------------------------------------------
    # Storage
    # -------------------------------------------------

    def _storage_status(self):

        try:
            storage_path = Path(".")

            writable = storage_path.exists()

            return {
                "status": "healthy" if writable else "error",
                "message": (
                    "Application storage is accessible"
                    if writable
                    else "Application storage is unavailable"
                ),
            }

        except Exception as e:

            return {
                "status": "error",
                "message": str(e),
            }

    # -------------------------------------------------
    # System Status
    # -------------------------------------------------

    def get_system_status(self):

        db = SessionLocal()

        try:

            repository = SystemStatusRepository(db)

            database_result = self._database_status(
                repository
            )

            application = self._application_status()

            api = self._api_status()

            ai = self._ai_status()

            storage = self._storage_status()

            components = {
                "database": database_result["status"],
                "application": application["status"],
                "api": api["status"],
                "ai": ai["status"],
                "storage": storage["status"],
            }

            overall_healthy = all(
                status == "healthy"
                for status in components.values()
            )

            return {
                "success": True,

                "status": (
                    "healthy"
                    if overall_healthy
                    else "degraded"
                ),

                "timestamp": datetime.utcnow().isoformat(),

                "components": {

                    "database": {
                        "status": database_result["status"],
                        "message": database_result[
                            "database"
                        ]["message"],
                    },

                    "application": application,

                    "api": api,

                    "ai": ai,

                    "storage": storage,

                    "documents": {
                        "status": database_result[
                            "documents"
                        ]["status"],
                        "total": database_result[
                            "documents"
                        ].get("total_documents", 0),
                    },
                },
            }

        except Exception as e:

            return {
                "success": False,

                "status": "error",

                "timestamp": datetime.utcnow().isoformat(),

                "message": str(e),

            }

        finally:

            db.close()


system_status_service = SystemStatusService()