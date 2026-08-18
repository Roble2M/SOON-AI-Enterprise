from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.api_key_service import ApiKeyService

router = APIRouter(
    prefix="/api/api-keys",
    tags=["API Keys"],
)


# -----------------------------------------
# Dashboard Statistics
# -----------------------------------------

@router.get("/stats")
def dashboard_stats(
    db: Session = Depends(get_db),
):
    return ApiKeyService(db).dashboard_stats()


# -----------------------------------------
# Get All API Keys
# -----------------------------------------

@router.get("")
def get_api_keys(
    db: Session = Depends(get_db),
):
    return ApiKeyService(db).get_all()


# -----------------------------------------
# Get One API Key
# -----------------------------------------

@router.get("/{api_key_id}")
def get_api_key(
    api_key_id: int,
    db: Session = Depends(get_db),
):
    return ApiKeyService(db).get(api_key_id)


# -----------------------------------------
# Create API Key
# -----------------------------------------

@router.post("")
def create_api_key(
    data: dict,
    db: Session = Depends(get_db),
):
    return ApiKeyService(db).create_api_key(
        provider=data.get("provider"),
        name=data.get("name"),
        api_key=data.get("api_key"),
        default_model=data.get("default_model"),
    )


# -----------------------------------------
# Update API Key
# -----------------------------------------

@router.put("/{api_key_id}")
def update_api_key(
    api_key_id: int,
    data: dict,
    db: Session = Depends(get_db),
):
    return ApiKeyService(db).update(
        api_key_id,
        **data,
    )


# -----------------------------------------
# Delete API Key
# -----------------------------------------

@router.delete("/{api_key_id}")
def delete_api_key(
    api_key_id: int,
    db: Session = Depends(get_db),
):
    return {
        "success": ApiKeyService(db).delete(api_key_id)
    }


# -----------------------------------------
# Active API Keys
# -----------------------------------------

@router.get("/active/list")
def active_api_keys(
    db: Session = Depends(get_db),
):
    return ApiKeyService(db).active_keys()


# -----------------------------------------
# Provider API Keys
# -----------------------------------------

@router.get("/provider/{provider}")
def provider_api_keys(
    provider: str,
    db: Session = Depends(get_db),
):
    return ApiKeyService(db).provider_keys(provider)