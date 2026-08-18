from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.session import SessionLocal

from app.schemas.ai_provider import (
    AIProviderCreate,
    AIProviderUpdate,
)

from app.repositories.ai_provider_repository import (
    AIProviderRepository,
)

from app.services.ai_provider_service import (
    AIProviderService,
)

router = APIRouter(
    prefix="/admin/api/providers",
    tags=["AI Providers"],
)


# ---------------------------------------------------
# Database Dependency
# ---------------------------------------------------

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# ---------------------------------------------------
# List Providers
# ---------------------------------------------------

@router.get("")
def list_providers(
    db: Session = Depends(get_db),
):

    service = AIProviderService(
        AIProviderRepository(db)
    )

    return service.get_all()


# ---------------------------------------------------
# Get Provider
# ---------------------------------------------------

@router.get("/{provider_id}")
def get_provider(
    provider_id: str,
    db: Session = Depends(get_db),
):

    service = AIProviderService(
        AIProviderRepository(db)
    )

    provider = service.get_by_id(provider_id)

    if provider is None:

        raise HTTPException(
            status_code=404,
            detail="Provider not found",
        )

    return provider

# ---------------------------------------------------
# Create Provider
# ---------------------------------------------------

@router.post("")
def create_provider(
    payload: AIProviderCreate,
    db: Session = Depends(get_db),
):

    service = AIProviderService(
        AIProviderRepository(db)
    )

    try:

        return service.create(payload)

    except ValueError as exc:

        raise HTTPException(
            status_code=409,
            detail=str(exc),
        )
# ---------------------------------------------------
# Update Provider
# ---------------------------------------------------

@router.put("/{provider_id}")
def update_provider(
    provider_id: str,
    payload: AIProviderUpdate,
    db: Session = Depends(get_db),
):

    service = AIProviderService(
        AIProviderRepository(db)
    )

    try:

        provider = service.update(
            provider_id,
            payload,
        )

    except ValueError as exc:

        raise HTTPException(
            status_code=409,
            detail=str(exc),
        )

    if provider is None:

        raise HTTPException(
            status_code=404,
            detail="Provider not found",
        )

    return provider

# ---------------------------------------------------
# Test Provider
# ---------------------------------------------------

@router.post("/{provider_id}/test")
def test_provider(
    provider_id: str,
    db: Session = Depends(get_db),
):

    service = AIProviderService(
        AIProviderRepository(db)
    )

    return service.test(provider_id)
# ---------------------------------------------------
# Delete Provider
# ---------------------------------------------------

@router.delete("/{provider_id}")
def delete_provider(
    provider_id: str,
    db: Session = Depends(get_db),
):

    service = AIProviderService(
        AIProviderRepository(db)
    )

    deleted = service.delete(provider_id)

    if not deleted:

        raise HTTPException(
            status_code=404,
            detail="Provider not found",
        )

    return {
        "success": True,
        "message": "Provider deleted successfully",
    }

