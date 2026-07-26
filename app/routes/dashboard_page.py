from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.services.dashboard_service import dashboard_service

router = APIRouter(tags=["Dashboard"])

templates = Jinja2Templates(directory="app/templates")


@router.get("/", response_class=HTMLResponse)
def dashboard(request: Request):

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