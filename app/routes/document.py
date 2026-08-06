from fastapi import APIRouter
from fastapi import Depends
from fastapi import File
from fastapi import HTTPException
from fastapi import UploadFile

from sqlalchemy.orm import Session

from app.database.session import get_db

from app.schemas.document import DocumentResponse

from app.services.document_service import DocumentService

from app.auth.dependencies import get_current_user
from app.models.user import User
from app.auth.permissions import require_roles


router = APIRouter(
    prefix="/api/documents",
    tags=["Documents"],
)


# ----------------------------------------
# Upload
# ----------------------------------------

@router.post(
    "",
    response_model=DocumentResponse,
)
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(
    require_roles(
        "Administrator",
        "Manager",
        "Operator",
    )
),

):
    service = DocumentService(db)

    return await service.upload(
        file=file,
    )


# ----------------------------------------
# List
# ----------------------------------------

@router.get(
    "",
    response_model=list[DocumentResponse],
)
def list_documents(
    db: Session = Depends(get_db),
    current_user: User = Depends(
    require_roles(
        "Administrator",
        "Manager",
        "Operator",
        "Viewer",
    )
),

):
    service = DocumentService(db)

    return service.list_documents()


# ----------------------------------------
# Get
# ----------------------------------------

@router.get(
    "/{document_id}",
    response_model=DocumentResponse,
)
def get_document(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "Administrator",
            "Manager",
            "Operator",
            "Viewer",
        )
    ),
):
    service = DocumentService(db)

    document = service.get_document(document_id)

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found",
        )

    return document

# ----------------------------------------
# Delete
# ----------------------------------------

@router.delete(
    "/{document_id}",
)
def delete_document(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
    require_roles(
        "Administrator",
        "Manager",
    )
),

):
    service = DocumentService(db)

    document = service.delete_document(document_id)

    if not document:

        raise HTTPException(
            status_code=404,
            detail="Document not found",
        )

    return {

        "message": "Document deleted"

    }