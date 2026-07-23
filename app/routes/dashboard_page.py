from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.services.dashboard_service import dashboard_service

router = APIRouter(tags=["Dashboard"])

templates = Jinja2Templates(directory="app/templates")


@router.get("/", response_class=HTMLResponse)
def dashboard(request: Request):

    data = dashboard_service.get_dashboard_data()

    context = {
        "request": request,
        **data,
    }

    # Debug (ku-meel-gaar)
    print(context.keys())

    return templates.TemplateResponse(
        request=request,
        name="dashboard/index.html",
        context=context,
    )

@router.get("/", response_class=HTMLResponse)
def dashboard(request: Request):

    data = dashboard_service.get_dashboard_data()

    print("===== DASHBOARD DATA =====")
    print(data)

    context = {
        "request": request,
        **data,
    }

    print("===== CONTEXT KEYS =====")
    print(context.keys())

    return templates.TemplateResponse(
        request=request,
        name="dashboard/index.html",
        context=context,
    )