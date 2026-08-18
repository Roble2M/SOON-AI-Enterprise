from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.dashboard_home_service import DashboardHomeService

router = APIRouter(
    prefix="/api/dashboard",
    tags=["Dashboard Home"],
)


@router.get("/home")
def dashboard_home(
    db: Session = Depends(get_db),
):
    return DashboardHomeService(db).dashboard()