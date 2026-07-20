from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.auth.jwt import decode_access_token
from app.database.session import SessionLocal
from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService

security = HTTPBearer()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db=Depends(get_db),
):
    payload = decode_access_token(credentials.credentials)

    if payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token",
        )

    repository = UserRepository(db)
    service = UserService(repository)

    user = service.get_by_id(payload["sub"])

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="User not found",
        )

    return user