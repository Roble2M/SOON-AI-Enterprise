from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter(
    tags=["Document Pages"],
)

templates = Jinja2Templates(directory="templates")


@router.get("/documents/dashboard")
def documents_dashboard(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="documents/index.html",
        context={
            "request": request,
            "title": "Document Center",
        },
    )