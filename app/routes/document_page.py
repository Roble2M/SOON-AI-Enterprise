from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter(tags=["Document Pages"])

templates = Jinja2Templates(
    directory="app/templates"
)

@router.get(
    "/documents",
    response_class=HTMLResponse,
)
def documents_dashboard(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="documents/index.html",
        context={
            "request": request,
            "title": "Document Center",
        },
    )