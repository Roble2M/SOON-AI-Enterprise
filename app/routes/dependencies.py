from fastapi import Depends
from fastapi.responses import RedirectResponse

from app.auth.dependencies import get_current_user


def require_login(
    user=Depends(get_current_user),
):
    return user