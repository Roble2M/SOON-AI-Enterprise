from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.session import get_db
from app.repositories.permission_repository import PermissionRepository
from app.services.permission_service import PermissionService

router = APIRouter(
    prefix="/api/permissions",
    tags=["Permissions"],
)


def get_service(
    db: Session = Depends(get_db),
):

    repository = PermissionRepository(db)

    return PermissionService(repository)


# -------------------------------------------------
# List Permissions
# -------------------------------------------------

@router.get("/")
def get_permissions(
    service: PermissionService = Depends(get_service),
):

    return service.get_permissions()


# -------------------------------------------------
# Get Permission
# -------------------------------------------------

@router.get("/{permission_id}")
def get_permission(
    permission_id: int,
    service: PermissionService = Depends(get_service),
):

    try:

        return service.get_permission(permission_id)

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e),
        )


# -------------------------------------------------
# Create Permission
# -------------------------------------------------

@router.post("/")
def create_permission(
    payload: dict,
    service: PermissionService = Depends(get_service),
):

    try:

        return service.create_permission(
            name=payload["name"],
            module=payload["module"],
            description=payload.get("description"),
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


# -------------------------------------------------
# Update Permission
# -------------------------------------------------

@router.put("/{permission_id}")
def update_permission(
    permission_id: int,
    payload: dict,
    service: PermissionService = Depends(get_service),
):

    try:

        return service.update_permission(
            permission_id,
            **payload,
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


# -------------------------------------------------
# Delete Permission
# -------------------------------------------------

@router.delete("/{permission_id}")
def delete_permission(
    permission_id: int,
    service: PermissionService = Depends(get_service),
):

    try:

        service.delete_permission(
            permission_id
        )

        return {
            "success": True,
            "message": "Permission deleted.",
        }

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


# -------------------------------------------------
# Count Permissions
# -------------------------------------------------

@router.get("/stats/count")
def count_permissions(
    service: PermissionService = Depends(get_service),
):

    return {

        "count": service.count_permissions()

    }


# -------------------------------------------------
# Search Permissions
# -------------------------------------------------

@router.get("/search/{keyword}")
def search_permissions(
    keyword: str,
    service: PermissionService = Depends(get_service),
):

    return service.search_permissions(keyword)