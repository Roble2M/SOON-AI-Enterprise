from fastapi import APIRouter
from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter(
    tags=["Admin Providers Page"],
)

templates = Jinja2Templates(
    directory="app/templates"
)


@router.get(
    "/admin/providers",
    response_class=HTMLResponse,
)
async def providers_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="admin/providers.html",
        context={
            "request": request,
        },
    )