from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.user_session_service import UserSessionService

router = APIRouter(
    prefix="/api/sessions",
    tags=["User Sessions"],
)


@router.get("")
def active_sessions(
    db: Session = Depends(get_db),
):
    service = UserSessionService(db)
    return service.get_active_sessions()


@router.get("/count")
def session_count(
    db: Session = Depends(get_db),
):
    service = UserSessionService(db)
    return {
        "count": service.count_active_sessions()
    }


@router.delete("/{session_id}")
def terminate_session(
    session_id: int,
    db: Session = Depends(get_db),
):
    service = UserSessionService(db)
    return service.terminate_session(session_id)