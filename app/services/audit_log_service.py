from typing import Optional

from sqlalchemy.orm import Session

from app.repositories.audit_log_repository import AuditLogRepository


class AuditLogService:

    def __init__(self, db: Session):
        self.repository = AuditLogRepository(db)

    # -------------------------------------------------
    # Create Audit Log
    # -------------------------------------------------

    def log(
        self,
        action: str,
        module: str,
        user_id: Optional[int] = None,
        username: Optional[str] = None,
        ip_address: Optional[str] = None,
        user_agent: Optional[str] = None,
        method: Optional[str] = None,
        endpoint: Optional[str] = None,
        status: str = "SUCCESS",
        details: Optional[str] = None,
    ):

        return self.repository.create_log(
            action=action,
            module=module,
            user_id=user_id,
            username=username,
            ip_address=ip_address,
            user_agent=user_agent,
            method=method,
            endpoint=endpoint,
            status=status,
            details=details,
        )

    # -------------------------------------------------
    # Recent Logs
    # -------------------------------------------------

    def get_logs(
        self,
        limit: int = 100,
    ):

        return self.repository.get_logs(limit)

    # -------------------------------------------------
    # Single Log
    # -------------------------------------------------

    def get_log(
        self,
        log_id: int,
    ):

        return self.repository.get_log(log_id)

    # -------------------------------------------------
    # User Logs
    # -------------------------------------------------

    def get_logs_by_user(
        self,
        user_id: int,
        limit: int = 100,
    ):

        return self.repository.get_logs_by_user(
            user_id,
            limit,
        )

    # -------------------------------------------------
    # Module Logs
    # -------------------------------------------------

    def get_logs_by_module(
        self,
        module: str,
        limit: int = 100,
    ):

        return self.repository.get_logs_by_module(
            module,
            limit,
        )

    # -------------------------------------------------
    # Action Logs
    # -------------------------------------------------

    def get_logs_by_action(
        self,
        action: str,
        limit: int = 100,
    ):

        return self.repository.get_logs_by_action(
            action,
            limit,
        )

    # -------------------------------------------------
    # Failed Logs
    # -------------------------------------------------

    def get_failed_logs(
        self,
        limit: int = 100,
    ):

        return self.repository.get_failed_logs(limit)

    # -------------------------------------------------
    # Statistics
    # -------------------------------------------------

    def count_logs(self):

        return self.repository.count_logs()

    # -------------------------------------------------
    # Delete
    # -------------------------------------------------

    def delete_log(
        self,
        log_id: int,
    ):

        return self.repository.delete_log(log_id)

    # -------------------------------------------------
    # Cleanup
    # -------------------------------------------------

    def clear_old_logs(
        self,
        limit: int = 1000,
    ):

        return self.repository.clear_old_logs(limit)