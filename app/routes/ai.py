from fastapi import APIRouter
from fastapi import Depends
from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.auth.permissions import require_roles

router = APIRouter(tags=["AI"])

templates = Jinja2Templates(
    directory="app/templates"
)


@router.get(
    "/ai",
    response_class=HTMLResponse,
)
def ai_workspace(
    request: Request,
    current_user=Depends(
        require_roles(
            "Administrator",
            "Manager",
            "Operator",
        )
    ),
):
    return templates.TemplateResponse(
        request=request,
        name="ai/workspace.html",
        context={
            "request": request,
            "title": "AI Workspace",
            "current_user": current_user,
        },
    )