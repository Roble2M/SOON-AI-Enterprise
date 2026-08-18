from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.security_service import SecurityService

router = APIRouter(
    prefix="/api/security",
    tags=["Security"],
)


@router.get("/overview")
def overview(
    db: Session = Depends(get_db),
):
    return SecurityService(db).overview()


@router.get("/events")
def events(
    db: Session = Depends(get_db),
):
    return SecurityService(db).recent_events()


@router.get("/status")
def status(
    db: Session = Depends(get_db),
):
    return SecurityService(db).status()