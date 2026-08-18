from fastapi import APIRouter, Depends

from app.auth.dependencies import get_current_user
from app.routes.dependencies import require_login
from app.services.dashboard_service import dashboard_service

router = APIRouter(
    prefix="/api/dashboard",
    tags=["Dashboard API"]
)


@router.get("/overview")
def dashboard_overview(
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):
    return dashboard_service.get_dashboard_data()