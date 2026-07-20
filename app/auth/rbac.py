from fastapi import Depends, HTTPException

from app.auth.dependencies import get_current_user
from app.models.user import User


def require_roles(*roles: str):
    def checker(
        current_user: User = Depends(get_current_user),
    ):
        user_role = current_user.role.lower()

        allowed_roles = [
            role.lower()
            for role in roles
        ]

        if user_role not in allowed_roles:
            raise HTTPException(
                status_code=403,
                detail="Permission denied.",
            )

        return current_user

    return checker