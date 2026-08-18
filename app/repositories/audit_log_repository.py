from typing import Optional

from sqlalchemy.orm import Session

from app.models.audit_log import AuditLog


class AuditLogRepository:

    def __init__(self, db: Session):
        self.db = db

    # -------------------------------------------------
    # Create Log
    # -------------------------------------------------

    def create_log(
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

        log = AuditLog(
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

        self.db.add(log)
        self.db.commit()
        self.db.refresh(log)

        return log

    # -------------------------------------------------
    # Recent Logs
    # -------------------------------------------------

    def get_logs(
        self,
        limit: int = 100,
    ):

        return (
            self.db.query(AuditLog)
            .order_by(AuditLog.created_at.desc())
            .limit(limit)
            .all()
        )

    # -------------------------------------------------
    # Get By ID
    # -------------------------------------------------

    def get_log(
        self,
        log_id: int,
    ):

        return (
            self.db.query(AuditLog)
            .filter(AuditLog.id == log_id)
            .first()
        )

    # -------------------------------------------------
    # User Logs
    # -------------------------------------------------

    def get_logs_by_user(
        self,
        user_id: int,
        limit: int = 100,
    ):

        return (
            self.db.query(AuditLog)
            .filter(AuditLog.user_id == user_id)
            .order_by(AuditLog.created_at.desc())
            .limit(limit)
            .all()
        )

    # -------------------------------------------------
    # Module Logs
    # -------------------------------------------------

    def get_logs_by_module(
        self,
        module: str,
        limit: int = 100,
    ):

        return (
            self.db.query(AuditLog)
            .filter(AuditLog.module == module)
            .order_by(AuditLog.created_at.desc())
            .limit(limit)
            .all()
        )

    # -------------------------------------------------
    # Action Logs
    # -------------------------------------------------

    def get_logs_by_action(
        self,
        action: str,
        limit: int = 100,
    ):

        return (
            self.db.query(AuditLog)
            .filter(AuditLog.action == action)
            .order_by(AuditLog.created_at.desc())
            .limit(limit)
            .all()
        )

    # -------------------------------------------------
    # Failed Logs
    # -------------------------------------------------

    def get_failed_logs(
        self,
        limit: int = 100,
    ):

        return (
            self.db.query(AuditLog)
            .filter(AuditLog.status == "FAILED")
            .order_by(AuditLog.created_at.desc())
            .limit(limit)
            .all()
        )

    # -------------------------------------------------
    # Count
    # -------------------------------------------------

    def count_logs(self):

        return (
            self.db.query(AuditLog)
            .count()
        )

    # -------------------------------------------------
    # Delete
    # -------------------------------------------------

    def delete_log(
        self,
        log_id: int,
    ):

        log = self.get_log(log_id)

        if not log:
            return False

        self.db.delete(log)
        self.db.commit()

        return True

    # -------------------------------------------------
    # Clear Old Logs
    # -------------------------------------------------

    def clear_old_logs(
        self,
        limit: int = 1000,
    ):

        logs = (
            self.db.query(AuditLog)
            .order_by(AuditLog.created_at.asc())
            .limit(limit)
            .all()
        )

        if not logs:
            return 0

        count = len(logs)

        for log in logs:
            self.db.delete(log)

        self.db.commit()

        return count