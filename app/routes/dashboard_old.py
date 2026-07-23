from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/dashboard-old")
async def dashboard_old(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={
            "title": "SOON AI Enterprise",
            "user": "Roble Mohamed",
            "version": "2.0.0-alpha",
        },
    )