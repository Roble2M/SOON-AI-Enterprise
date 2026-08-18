from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.auth.dependencies import get_current_user
from app.routes.dependencies import require_login
from app.services.network_service import network_service


router = APIRouter(
    tags=["Network Pages"],
)

templates = Jinja2Templates(
    directory="app/templates"
)


@router.get(
    "/network",
    response_class=HTMLResponse,
)
def network_dashboard(
    request: Request,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    data = network_service.get_network_dashboard()

    return templates.TemplateResponse(
        request=request,
        name="network/index.html",
        context={
            "request": request,
            "title": "Network Operations Center",
            **data,
        },
    )