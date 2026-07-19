from fastapi import APIRouter, Depends

from app.database.session import SessionLocal
from app.repositories.document_repository import DocumentRepository
from app.services.document_service import DocumentService

router = APIRouter(
    prefix="/documents",
    tags=["Documents"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/")
def list_documents(db=Depends(get_db)):
    repository = DocumentRepository(db)
    service = DocumentService(repository)

    documents = service.list_documents()

    return {
        "success": True,
        "count": len(documents),
        "data": documents,
    }