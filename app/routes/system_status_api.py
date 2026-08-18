from fastapi import APIRouter, Depends

from app.auth.dependencies import get_current_user
from app.routes.dependencies import require_login

from app.services.system_status_service import (
    system_status_service,
)


router = APIRouter(
    prefix="/api/dashboard",
    tags=["Dashboard System Status"],
)


# -------------------------------------------------
# System Status
# -------------------------------------------------

@router.get("/system-status")
def system_status(
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    return system_status_service.get_system_status()