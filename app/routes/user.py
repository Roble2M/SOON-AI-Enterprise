from fastapi import APIRouter, Depends, HTTPException

from fastapi import Depends
from app.auth.permissions import require_role
from app.auth.dependencies import get_current_user
from app.database.session import SessionLocal
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.response import ApiListResponse
from app.schemas.user import (
    UserCreate,
    UserRead,
    UserUpdate,
)
from app.services.user_service import UserService
from app.utils.security import (
    hash_password,
    verify_password,
)

router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def require_admin(current_user: User = Depends(get_current_user)):
    if current_user.role.lower() != "admin":
        raise HTTPException(
            status_code=403,
            detail="Administrator access required.",
        )
    return current_user


@router.post("/", response_model=UserRead)
def create_user(
    payload: UserCreate,
    db=Depends(get_db),
    current_user: User = Depends(require_admin),
):
    repository = UserRepository(db)
    service = UserService(repository)

    existing = service.get_by_email(payload.email)

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Email already exists.",
        )

    user = service.create_user(
        full_name=payload.full_name,
        email=payload.email,
        password_hash=hash_password(payload.password),
        role=payload.role,
        is_active=True,
    )

    return UserRead.model_validate(user)


@router.get("/", response_model=ApiListResponse[UserRead])
def list_users(
    page: int = 1,
    page_size: int = 20,
    db=Depends(get_db),
    current_user: User = Depends(
        require_role("Administrator")
    ),
):
    repository = UserRepository(db)
    service = UserService(repository)

    users, total = service.list_users(
        page=page,
        page_size=page_size,
    )

    return ApiListResponse(
        count=total,
        data=[
            UserRead.model_validate(user)
            for user in users
        ],
    )

@router.get("/{user_id}", response_model=UserRead)
def get_user(
    user_id: str,
    db=Depends(get_db),
    current_user: User = Depends(require_admin),
):
    repository = UserRepository(db)
    service = UserService(repository)

    user = service.get_by_id(user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found.",
        )

    return UserRead.model_validate(user)


@router.put("/{user_id}", response_model=UserRead)
def update_user(
    user_id: str,
    payload: UserUpdate,
    db=Depends(get_db),
    current_user: User = Depends(require_admin),
):
    repository = UserRepository(db)
    service = UserService(repository)

    user = service.get_by_id(user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found.",
        )

    update_data = payload.model_dump(exclude_unset=True)

    if "email" in update_data:
        existing = service.get_by_email(update_data["email"])
        if existing and existing.id != user.id:
            raise HTTPException(
                status_code=400,
                detail="Email already exists.",
            )

    if "password" in update_data:
        user.password_hash = hash_password(
            update_data.pop("password")
        )

    for field, value in update_data.items():
        setattr(user, field, value)

    service.update_user(user)

    return UserRead.model_validate(user)


@router.delete("/{user_id}")
def delete_user(
    user_id: str,
    db=Depends(get_db),
    current_user: User = Depends(require_admin),
):
    repository = UserRepository(db)
    service = UserService(repository)

    if not service.delete_user(user_id):
        raise HTTPException(
            status_code=404,
            detail="User not found.",
        )

    return {
        "success": True,
        "message": "User deleted successfully.",
    }