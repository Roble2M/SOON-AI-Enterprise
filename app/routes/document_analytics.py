from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.database.session import get_db

from app.repositories.document_analytics_repository import (
    DocumentAnalyticsRepository,
)

from app.services.document_analytics_service import (
    DocumentAnalyticsService,
)

router = APIRouter(
    prefix="/api/document-analytics",
    tags=["Document Analytics"],
)


def get_document_service(
    db: Session = Depends(get_db),
):

    repository = DocumentAnalyticsRepository(db)

    return DocumentAnalyticsService(repository)


@router.get("/overview")
def overview(

    service: DocumentAnalyticsService = Depends(
        get_document_service
    ),

):

    return service.overview()


@router.get("/recent")
def recent(

    service: DocumentAnalyticsService = Depends(
        get_document_service
    ),

):

    return service.recent()


@router.get("/largest-files")
def largest_files(

    service: DocumentAnalyticsService = Depends(
        get_document_service
    ),

):

    return service.largest_files()


@router.get("/categories")
def categories(

    service: DocumentAnalyticsService = Depends(
        get_document_service
    ),

):

    return service.categories()