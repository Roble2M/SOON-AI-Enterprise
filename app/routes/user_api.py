from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.user_service import UserService

router = APIRouter(
    prefix="/api/users",
    tags=["Users"],
)


# ---------------------------------------------------------
# Get All Users
# ---------------------------------------------------------

@router.get("")
def get_users(db: Session = Depends(get_db)):

    service = UserService(db)

    return service.get_all_users()


# ---------------------------------------------------------
# Get User
# ---------------------------------------------------------

@router.get("/{user_id}")
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
):

    service = UserService(db)

    user = service.get_user(user_id)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found",
        )

    return user


# ---------------------------------------------------------
# Create User
# ---------------------------------------------------------

@router.post("")
def create_user(
    payload: dict,
    db: Session = Depends(get_db),
):

    service = UserService(db)

    return service.create_user(
        name=payload.get("name"),
        email=payload.get("email"),
        password=payload.get("password"),
        role=payload.get("role", "User"),
    )


# ---------------------------------------------------------
# Update User
# ---------------------------------------------------------

@router.put("/{user_id}")
def update_user(
    user_id: int,
    payload: dict,
    db: Session = Depends(get_db),
):

    service = UserService(db)

    return service.update_user(
        user_id=user_id,
        data=payload,
    )


# ---------------------------------------------------------
# Delete User
# ---------------------------------------------------------

@router.delete("/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
):

    service = UserService(db)

    return {
        "deleted": service.delete_user(user_id)
    }


# ---------------------------------------------------------
# Statistics
# ---------------------------------------------------------

@router.get("/stats/overview")
def statistics(
    db: Session = Depends(get_db),
):

    service = UserService(db)

    return {

        "total_users": service.count_users(),

        "active_users": service.count_active_users(),

        "admins": service.count_admins(),

        "online_users": service.count_online_users(),

    }


# ---------------------------------------------------------
# Recent Users
# ---------------------------------------------------------

@router.get("/recent/list")
def recent_users(
    limit: int = 10,
    db: Session = Depends(get_db),
):

    service = UserService(db)

    return service.get_recent_users(limit)


# ---------------------------------------------------------
# Search
# ---------------------------------------------------------

@router.get("/search/query")
def search_users(
    q: str,
    db: Session = Depends(get_db),
):

    service = UserService(db)

    return service.search_users(q)


# ---------------------------------------------------------
# Online Users
# ---------------------------------------------------------

@router.get("/online/list")
def online_users(
    db: Session = Depends(get_db),
):

    service = UserService(db)

    return service.get_online_users()