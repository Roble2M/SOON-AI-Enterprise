from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Depends
from app.auth.dependencies import get_current_user
from app.routes.dependencies import require_login

from app.services.dashboard_service import dashboard_service

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"],
)

templates = Jinja2Templates(directory="app/templates")


@router.get("/", response_class=HTMLResponse)
def dashboard(
    request: Request,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    try:
        data = dashboard_service.get_dashboard_data()

        context = {
            "request": request,
            **data,
        }

        return templates.TemplateResponse(
            request=request,
            name="dashboard/index.html",
            context=context,
        )

    except Exception as e:
        import traceback

        traceback.print_exc()

        return HTMLResponse(
            f"<h2>Dashboard Error</h2><pre>{e}</pre>",
            status_code=500,
        )