from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter(tags=["AI"])

templates = Jinja2Templates(
    directory="app/templates"
)


@router.get(
    "/ai",
    response_class=HTMLResponse,
)
def ai_workspace(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="ai/workspace.html",
        context={
            "request": request,
            "title": "AI Workspace",
        },
    )