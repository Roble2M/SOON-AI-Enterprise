from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.config import settings
from app.routes.dashboard import router as dashboard_router
from app.routes.document import router as document_router
from app.database.init_db import init_db
from app.routes.document_page import router as document_page_router
from app.routes.auth import router as auth_router
from app.routes.user import router as user_router

from contextlib import asynccontextmanager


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
    StaticFiles(directory="static"),
    name="static",
)

app.include_router(dashboard_router)
app.include_router(document_router)
app.include_router(document_page_router)
app.include_router(auth_router)
app.include_router(user_router)

@app.get("/health")
async def health():
    return {
        "status": "ok",
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
    }