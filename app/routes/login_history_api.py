from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.login_history_service import LoginHistoryService

router = APIRouter(
    prefix="/api/login-history",
    tags=["Login History"],
)


@router.get("")
def get_login_history(
    limit: int = 50,
    db: Session = Depends(get_db),
):
    service = LoginHistoryService(db)
    return service.get_login_history(limit)


@router.get("/today")
def today_logins(
    db: Session = Depends(get_db),
):
    service = LoginHistoryService(db)
    return service.today_logins()


@router.get("/successful")
def successful_logins(
    db: Session = Depends(get_db),
):
    service = LoginHistoryService(db)
    return service.successful_logins()


@router.get("/failed")
def failed_logins(
    db: Session = Depends(get_db),
):
    service = LoginHistoryService(db)
    return service.failed_logins()