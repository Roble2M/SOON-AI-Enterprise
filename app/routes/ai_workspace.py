from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter(tags=["AI"])

templates = Jinja2Templates(directory="app/templates")


@router.get("/ai/workspace", response_class=HTMLResponse)
def workspace(request: Request):

    return templates.TemplateResponse(
        "ai/workspace.html",
        {
            "request": request,
            "title": "AI Workspace",
        },
    )