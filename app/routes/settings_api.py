from sqlalchemy.orm import Session

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from app.database.session import get_db
from app.auth.permissions import require_role

from app.repositories.system_setting_repository import (
    SystemSettingRepository,
)

from app.services.system_setting_service import (
    SystemSettingService,
)

from app.schemas.system_setting import (
    SystemSettingRead,
    SystemSettingUpdate,
)

router = APIRouter(
    prefix="/api/settings",
    tags=["System Settings"],
)


# --------------------------------------------------
# Dependency
# --------------------------------------------------

def get_service(
    db: Session = Depends(get_db),
):
    repository = SystemSettingRepository(db)
    return SystemSettingService(repository)


# --------------------------------------------------
# List All Settings
# GET /api/settings
# --------------------------------------------------

@router.get(
    "",
    response_model=list[SystemSettingRead],
)
def list_settings(
    service: SystemSettingService = Depends(get_service),
    current_user=Depends(require_role("Administrator")),
):
    return service.list_settings()


# --------------------------------------------------
# Dictionary
# GET /api/settings/dictionary
# --------------------------------------------------

@router.get("/dictionary")
def get_settings_dictionary(
    service: SystemSettingService = Depends(get_service),
    current_user=Depends(require_role("Administrator")),
):
    settings = service.list_settings()

    return {
        item.key: item.value
        for item in settings
    }


# --------------------------------------------------
# Get One Setting
# GET /api/settings/{key}
# --------------------------------------------------

@router.get(
    "/{key}",
    response_model=SystemSettingRead,
)
def get_setting(
    key: str,
    service: SystemSettingService = Depends(get_service),
    current_user=Depends(require_role("Administrator")),
):
    setting = service.get_setting(key)

    if setting is None:
        raise HTTPException(
            status_code=404,
            detail="Setting not found",
        )

    return setting


# --------------------------------------------------
# Save / Update Setting
# PUT /api/settings/{key}
# --------------------------------------------------

@router.put(
    "/{key}",
    response_model=SystemSettingRead,
)
def save_setting(
    key: str,
    payload: SystemSettingUpdate,
    service: SystemSettingService = Depends(get_service),
    current_user=Depends(require_role("Administrator")),
):
    return service.save_setting(
        key=key,
        value=payload.value,
    )


# --------------------------------------------------
# Delete Setting
# DELETE /api/settings/{key}
# --------------------------------------------------

@router.delete("/{key}")
def delete_setting(
    key: str,
    service: SystemSettingService = Depends(get_service),
    current_user=Depends(require_role("Administrator")),
):
    deleted = service.delete_setting(key)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Setting not found",
        )

    return {
        "success": True,
        "message": "Setting deleted",
    }