from fastapi import Depends
from fastapi import HTTPException

from app.auth.dependencies import get_current_user


def require_role(role: str):
    """
    Allow access to a single role.
    """

    def checker(
        current_user=Depends(get_current_user),
    ):

        if current_user.role != role:
            raise HTTPException(
                status_code=403,
                detail="You do not have permission to access this resource.",
            )

        return current_user

    return checker


def require_roles(*roles: str):
    """
    Allow access to multiple roles.
    Example:
        Depends(require_roles("Administrator", "Manager"))
    """

    def checker(
        current_user=Depends(get_current_user),
    ):

        if current_user.role not in roles:
            raise HTTPException(
                status_code=403,
                detail="You do not have permission to access this resource.",
            )

        return current_user

    return checker