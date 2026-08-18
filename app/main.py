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
from app.routes.admin_ai_provider_page import (
    router as admin_ai_provider_page_router,
)

from app.routes.admin_ai_provider import (
    router as admin_ai_provider_router,
)
from app.routes.chat import router as chat_router
from app.routes.chat_analytics import (
    router as chat_analytics_router,
)
from app.routes.chat_page import router as chat_page_router
from app.routes.document_analytics import (
    router as document_analytics_router,
)
from app.routes.dashboard_api import (
    router as dashboard_api_router,
)
from app.routes.activity_api import (
    router as activity_api_router,
)
from app.routes.system_status_api import (
    router as system_status_api_router,
)
from app.routes.notification_api import router as notification_router
from app.routes.audit_log_api import router as audit_log_router
from app.routes.dashboard_home_api import router as dashboard_home_router
from app.routes.permission_api import router as permission_router
from app.routes.network_page import router as network_page_router
from app.routes.network_api import router as network_api_router
import asyncio

from app.workers.network_monitor_worker import (
    network_monitor_worker,
)


logger = get_logger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info("Starting SOON AI Enterprise")

    init_db()

    logger.info("Database initialized")

    monitor_task = asyncio.create_task(
        network_monitor_worker.run()
    )

    logger.info(
        "Network monitoring worker started"
    )

    try:

        yield

    finally:

        logger.info(
            "Stopping network monitoring worker"
        )

        network_monitor_worker.stop()

        monitor_task.cancel()

        try:
            await monitor_task
        except asyncio.CancelledError:
            pass

        logger.info(
            "Stopping SOON AI Enterprise"
        )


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

from fastapi.responses import FileResponse, RedirectResponse


@app.get("/", include_in_schema=False)
async def root():
    return RedirectResponse(url="/dashboard/")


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
app.include_router(chat_router)
app.include_router(chat_analytics_router)
app.include_router(chat_page_router)
app.include_router(
    document_analytics_router
)
app.include_router(dashboard_api_router)
app.include_router(
    activity_api_router
)
app.include_router(system_status_api_router)
app.include_router(notification_router)
app.include_router(audit_log_router)
app.include_router(dashboard_home_router)
app.include_router(permission_router)
app.include_router(network_page_router)
app.include_router(network_api_router)

# Admin
app.include_router(admin_ai_provider_page_router)
app.include_router(admin_ai_provider_router)


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
    }
from app.routes.permission_api import router as permission_router
