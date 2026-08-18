from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.audit_log_service import AuditLogService

router = APIRouter(
    prefix="/api/audit-logs",
    tags=["Audit Logs"],
)


# -------------------------------------------------
# Recent Logs
# -------------------------------------------------

@router.get("")
def get_logs(
    limit: int = 100,
    db: Session = Depends(get_db),
):

    service = AuditLogService(db)

    return service.get_logs(limit)


# -------------------------------------------------
# Total Count
# -------------------------------------------------

@router.get("/count")
def count_logs(
    db: Session = Depends(get_db),
):

    service = AuditLogService(db)

    return {
        "count": service.count_logs()
    }


# -------------------------------------------------
# Get Log
# -------------------------------------------------

@router.get("/{log_id}")
def get_log(
    log_id: int,
    db: Session = Depends(get_db),
):

    service = AuditLogService(db)

    return service.get_log(log_id)


# -------------------------------------------------
# Logs By User
# -------------------------------------------------

@router.get("/user/{user_id}")
def logs_by_user(
    user_id: int,
    limit: int = 100,
    db: Session = Depends(get_db),
):

    service = AuditLogService(db)

    return service.get_logs_by_user(
        user_id,
        limit,
    )


# -------------------------------------------------
# Logs By Module
# -------------------------------------------------

@router.get("/module/{module}")
def logs_by_module(
    module: str,
    limit: int = 100,
    db: Session = Depends(get_db),
):

    service = AuditLogService(db)

    return service.get_logs_by_module(
        module,
        limit,
    )


# -------------------------------------------------
# Logs By Action
# -------------------------------------------------

@router.get("/action/{action}")
def logs_by_action(
    action: str,
    limit: int = 100,
    db: Session = Depends(get_db),
):

    service = AuditLogService(db)

    return service.get_logs_by_action(
        action,
        limit,
    )


# -------------------------------------------------
# Failed Logs
# -------------------------------------------------

@router.get("/failed")
def failed_logs(
    limit: int = 100,
    db: Session = Depends(get_db),
):

    service = AuditLogService(db)

    return service.get_failed_logs(limit)


# -------------------------------------------------
# Delete
# -------------------------------------------------

@router.delete("/{log_id}")
def delete_log(
    log_id: int,
    db: Session = Depends(get_db),
):

    service = AuditLogService(db)

    return {
        "success": service.delete_log(log_id)
    }