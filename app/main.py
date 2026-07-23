from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.config import settings
from app.database.init_db import init_db

from app.routes.dashboard_page import router as dashboard_page_router
from app.routes.document import router as document_router
from app.routes.document_page import router as document_page_router
from app.routes.auth import router as auth_router
from app.routes.user import router as user_router
from app.routes.ai import router as ai_router
from app.routes.ai_api import router as ai_api_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    lifespan=lifespan,
)

app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static",
)

# Routers
app.include_router(dashboard_page_router)
app.include_router(document_router)
app.include_router(document_page_router)
app.include_router(auth_router)
app.include_router(user_router)
app.include_router(ai_router)
app.include_router(ai_api_router)


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
    }