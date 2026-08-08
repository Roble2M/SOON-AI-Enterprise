from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.config import settings
from app.database.init_db import init_db
from fastapi.responses import FileResponse

from app.routes.dashboard_page import router as dashboard_page_router
from app.routes.document import router as document_router
from app.routes.document_page import router as document_page_router
from app.routes.document_ai import router as document_ai_router
from app.routes.auth import router as auth_router
from app.routes.auth_page import router as auth_page_router
from app.routes.user import router as user_router
from app.routes.ai import router as ai_router
from app.routes.ai_api import router as ai_api_router
from app.core.logging import get_logger
from app.core.exceptions import register_exception_handlers
from app.routes.settings import router as settings_router
from app.routes.settings_api import router as settings_api_router
from app.routes.analytics import (
    router as analytics_router,
)


logger = get_logger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info("Starting SOON AI Enterprise")

    init_db()

    logger.info("Database initialized")

    yield

    logger.info("Stopping SOON AI Enterprise")


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    lifespan=lifespan,
)

register_exception_handlers(app)

app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static",
)

from fastapi.responses import FileResponse


@app.get("/favicon.ico", include_in_schema=False)
async def favicon():
    return FileResponse("app/static/images/favicon.ico")

# Routers
app.include_router(dashboard_page_router)
app.include_router(document_router)
app.include_router(document_page_router)
app.include_router(document_ai_router)
app.include_router(auth_router)
app.include_router(auth_page_router)
app.include_router(user_router)
app.include_router(ai_router)
app.include_router(ai_api_router)
app.include_router(settings_router)
app.include_router(settings_api_router)
app.include_router(analytics_router)



@app.get("/health")
async def health():
    return {
        "status": "ok",
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
    }
