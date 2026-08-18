from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.session import get_db
from app.repositories.role_repository import RoleRepository
from app.services.role_service import RoleService

router = APIRouter(
    prefix="/api/roles",
    tags=["Roles"],
)


def get_service(db: Session = Depends(get_db)):

    repository = RoleRepository(db)

    return RoleService(repository)


# -------------------------------------------------
# List Roles
# -------------------------------------------------

@router.get("/")
def get_roles(
    service: RoleService = Depends(get_service),
):

    return service.get_roles()


# -------------------------------------------------
# Get Role
# -------------------------------------------------

@router.get("/{role_id}")
def get_role(
    role_id: int,
    service: RoleService = Depends(get_service),
):

    try:

        return service.get_role(role_id)

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e),
        )


# -------------------------------------------------
# Create Role
# -------------------------------------------------

@router.post("/")
def create_role(
    payload: dict,
    service: RoleService = Depends(get_service),
):

    try:

        return service.create_role(
            name=payload["name"],
            description=payload.get("description"),
            is_system=payload.get("is_system", False),
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


# -------------------------------------------------
# Update Role
# -------------------------------------------------

@router.put("/{role_id}")
def update_role(
    role_id: int,
    payload: dict,
    service: RoleService = Depends(get_service),
):

    try:

        return service.update_role(
            role_id,
            **payload,
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


# -------------------------------------------------
# Delete Role
# -------------------------------------------------

@router.delete("/{role_id}")
def delete_role(
    role_id: int,
    service: RoleService = Depends(get_service),
):

    try:

        service.delete_role(role_id)

        return {
            "success": True,
            "message": "Role deleted.",
        }

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


# -------------------------------------------------
# Count Roles
# -------------------------------------------------

@router.get("/stats/count")
def count_roles(
    service: RoleService = Depends(get_service),
):

    return {

        "count": service.count_roles()

    }