"""
SOON AI Enterprise
Global Exception Handlers
"""

from fastapi import FastAPI
from fastapi import Request
from fastapi import HTTPException
from fastapi.responses import JSONResponse

from app.core.logging import get_logger

logger = get_logger(__name__)


def register_exception_handlers(app: FastAPI):

    # ----------------------------------------
    # HTTP Exceptions
    # ----------------------------------------

    @app.exception_handler(HTTPException)
    async def http_exception_handler(
        request: Request,
        exc: HTTPException,
    ):

        logger.warning(
            "%s %s -> %s",
            request.method,
            request.url.path,
            exc.detail,
        )

        return JSONResponse(
            status_code=exc.status_code,
            content={
                "success": False,
                "error": exc.detail,
            },
        )

    # ----------------------------------------
    # Unexpected Exceptions
    # ----------------------------------------

    @app.exception_handler(Exception)
    async def general_exception_handler(
        request: Request,
        exc: Exception,
    ):

        logger.exception(
            "Unhandled exception while processing %s %s",
            request.method,
            request.url.path,
        )

        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "error": "Internal server error.",
            },
        )