from fastapi import Depends
from fastapi import HTTPException
from fastapi import Request
from fastapi.security import HTTPAuthorizationCredentials
from fastapi.security import HTTPBearer

from app.auth.jwt import decode_access_token
from app.database.session import SessionLocal
from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService

security = HTTPBearer(
    auto_error=False,
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user(
    request: Request,
    credentials: HTTPAuthorizationCredentials | None = Depends(security),
    db=Depends(get_db),
):
    token = request.cookies.get("access_token")

    if token is None and credentials is not None:
        token = credentials.credentials

    if token is None:
        raise HTTPException(
            status_code=401,
            detail="Authentication required",
        )

    payload = decode_access_token(token)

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