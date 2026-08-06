from fastapi import APIRouter
from fastapi import Depends
from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.auth.permissions import require_role

router = APIRouter(tags=["Settings"])

templates = Jinja2Templates(
    directory="app/templates",
)


@router.get(
    "/settings",
    response_class=HTMLResponse,
)
def settings_page(
    request: Request,
    current_user=Depends(
        require_role("Administrator")
    ),
):
    return templates.TemplateResponse(
        request=request,
        name="settings/index.html",
        context={
            "request": request,
            "title": "System Settings",
            "current_user": current_user,
        },
    )