from pathlib import Path

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from fastapi.responses import FileResponse
from app.ai.service import AIService
from datetime import datetime, UTC
from app.extractors.extractor import extract_text
from app.schemas.ai import SummaryResponse
from app.auth.dependencies import get_current_user
from app.models.user import User
from app.database.session import SessionLocal
from app.repositories.document_repository import DocumentRepository
from app.schemas.document import DocumentRead
from app.schemas.response import ApiListResponse
from app.services.document_service import DocumentService
from app.utils.checksum import calculate_checksum
from app.utils.file_storage import save_upload_file
from app.utils.file_validation import (
    validate_extension,
    validate_size,
)
from app.schemas.document_chat import (
    QuestionRequest,
    AnswerResponse,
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

@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db=Depends(get_db),
):
    # Validate file extension
    if not validate_extension(file.filename):
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type.",
        )

    content = await file.read()

    if not validate_size(len(content)):
        raise HTTPException(
            status_code=400,
            detail="File exceeds maximum size.",
        )

    file.file.seek(0)

    filename, storage_path = save_upload_file(file)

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
        uploaded_by=current_user.id,
    )

    return {
        "success": True,
        "message": "Document uploaded successfully.",
        "document_id": document.id,
    }


@router.get(
    "/",
    response_model=ApiListResponse[DocumentRead],
)
def list_documents(
    search: str = "",
    page: int = 1,
    page_size: int = 20,
    db=Depends(get_db),
):
    repository = DocumentRepository(db)
    service = DocumentService(repository)

    documents, total = service.search_documents(
        search=search,
        page=page,
        page_size=page_size,
    )

    return ApiListResponse(
        count=total,
        data=[
            DocumentRead.model_validate(doc)
            for doc in documents
        ],
    )


@router.get("/{document_id}/download")
def download_document(
    document_id: str,
    db=Depends(get_db),
):
    repository = DocumentRepository(db)
    service = DocumentService(repository)

    document = service.get_document(document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found",
        )

    file_path = Path(document.storage_path)

    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail="File not found on disk",
        )

    return FileResponse(
        path=file_path,
        filename=document.original_name,
        media_type=document.mime_type,
        headers={
            "Content-Disposition": f'attachment; filename="{document.original_name}"'
        },
    )

@router.get("/{document_id}/preview")
def preview_document(
    document_id: str,
    db=Depends(get_db),
):
    repository = DocumentRepository(db)
    service = DocumentService(repository)

    document = service.get_document(document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found",
        )

    file_path = Path(document.storage_path)

    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail="File not found on disk",
        )

    return FileResponse(
        path=file_path,
        media_type=document.mime_type,
        headers={
            "Content-Disposition": "inline"
        },
    )

@router.delete("/{document_id}")
def delete_document(
    document_id: str,
    db=Depends(get_db),
):
    repository = DocumentRepository(db)
    service = DocumentService(repository)

    document = service.get_document(document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found",
        )

    file_path = Path(document.storage_path)

    # Delete physical file if it exists
    if file_path.exists():
        file_path.unlink()

    # Delete database record
    service.delete_document(document_id)

    return {
        "success": True,
        "message": "Document deleted successfully.",
    }

@router.post(
    "/{document_id}/summarize",
    response_model=SummaryResponse,
)
def summarize_document(
    document_id: str,
    db=Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    repository = DocumentRepository(db)
    service = DocumentService(repository)

    document = service.get_document(document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found.",
        )

    # Return cached summary if available
    if document.summary:
        return SummaryResponse(
            summary=document.summary,
        )

    file_path = Path(document.storage_path)

    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Document file not found.",
        )

    try:
        document_text = extract_text(
            str(file_path)
        )
    except Exception as ex:
        raise HTTPException(
            status_code=400,
            detail=f"Unable to extract text: {ex}",
        )

    ai = AIService()

    summary = ai.summarize_document(
        document_text
    )

    document.summary = summary
    document.summary_generated_at = datetime.now(UTC)

    service.update_document(document)

    return SummaryResponse(
        summary=summary,
    )

@router.post(
    "/{document_id}/ask",
    response_model=AnswerResponse,
)
def ask_document(
    document_id: str,
    request: QuestionRequest,
    db=Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    repository = DocumentRepository(db)
    service = DocumentService(repository)

    document = service.get_document(document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found.",
        )

    file_path = Path(document.storage_path)

    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Document file not found.",
        )

    try:
        document_text = extract_text(str(file_path))
    except Exception as ex:
        raise HTTPException(
            status_code=400,
            detail=f"Unable to extract text: {ex}",
        )

    ai = AIService()

    answer = ai.ask_document(
        document_text=document_text,
        question=request.question,
    )

    return AnswerResponse(
        answer=answer,
    )

@router.get("/stats")
def document_statistics(
    db=Depends(get_db),
):
    repository = DocumentRepository(db)
    service = DocumentService(repository)

    return {
        "success": True,
        "data": service.dashboard_stats(),
    }