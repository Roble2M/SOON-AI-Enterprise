from pathlib import Path

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile

from app.database.session import SessionLocal
from app.repositories.document_repository import DocumentRepository
from app.services.document_service import DocumentService

from app.utils.checksum import calculate_checksum
from app.utils.file_storage import save_upload_file
from app.utils.file_validation import (
    validate_extension,
    validate_size,
)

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


@router.post("/upload")
async def upload_document(
    uploaded_by: str,
    file: UploadFile = File(...),
    db=Depends(get_db),
):
    # Validate file extension
    if not validate_extension(file.filename):
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type.",
        )

    # Read file to determine size
    content = await file.read()

    if not validate_size(len(content)):
        raise HTTPException(
            status_code=400,
            detail="File exceeds maximum size.",
        )

    # Reset stream before saving
    file.file.seek(0)

    # Save file
    filename, storage_path = save_upload_file(file)

    # Generate checksum
    checksum = calculate_checksum(storage_path)

    repository = DocumentRepository(db)
    service = DocumentService(repository)

    document = service.create_document(
        filename=filename,
        original_name=file.filename,
        storage_path=storage_path,
        category="general",
        file_type=Path(file.filename).suffix.lower(),
        mime_type=file.content_type or "application/octet-stream",
        file_size=len(content),
        checksum=checksum,
        uploaded_by=uploaded_by,
    )

    return {
        "success": True,
        "message": "Document uploaded successfully.",
        "document_id": document.id,
    }