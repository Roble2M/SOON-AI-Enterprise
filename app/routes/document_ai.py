from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.session import get_db

from app.services.document_service import DocumentService
from app.services.ai.document import document_service
from app.services.ai.summary import summary_service


router = APIRouter(
    prefix="/api/document-ai",
    tags=["Document AI"],
)


# ----------------------------------------
# AI Summary
# ----------------------------------------

@router.get("/summary/{document_id}")
def generate_summary(

    document_id: int,

    db: Session = Depends(get_db),

):

    # ------------------------------------
    # Get document
    # ------------------------------------

    service = DocumentService(db)

    document = service.get_document(document_id)

    if not document:

        raise HTTPException(
            status_code=404,
            detail="Document not found",
        )

    # ------------------------------------
    # Extract text
    # ------------------------------------

    try:

        text = document_service.extract_text(
            document.storage_path
        )

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e),
        )

    # ------------------------------------
    # Generate AI Summary
    # ------------------------------------

    result = summary_service.summarize(text)

    if not result["success"]:

        raise HTTPException(
            status_code=500,
            detail=result["error"],
        )

    # ------------------------------------
    # Save AI Result
    # ------------------------------------

    document.ai_summary = result["summary"]

    document.ai_status = "completed"

    document.ai_model = result["model"]

    db.commit()

    db.refresh(document)

    # ------------------------------------
    # Response
    # ------------------------------------

    return {

        "success": True,

        "document_id": document.id,

        "summary": document.ai_summary,

        "model": document.ai_model,

        "status": document.ai_status,

    }