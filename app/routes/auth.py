from fastapi import APIRouter, Depends, HTTPException

from app.auth.jwt import create_access_token
from app.database.session import SessionLocal
from app.repositories.user_repository import UserRepository
from app.schemas.auth import LoginRequest, LoginResponse
from app.services.user_service import UserService
from app.utils.security import verify_password
from fastapi import Response
from app.config import settings
from fastapi.responses import JSONResponse

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post(
    "/login",
    response_model=LoginResponse,
)
def login(
    credentials: LoginRequest,
    response: Response,
    db=Depends(get_db),
):
    repository = UserRepository(db)
    service = UserService(repository)

    user = service.get_by_email(credentials.email)

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
        )

    if not verify_password(
        credentials.password,
        user.password_hash,
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
        )

    access_token = create_access_token(
        {
            "sub": user.id,
            "email": user.email,
            "role": user.role,
        }
    )

    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
    )

    return LoginResponse(
        access_token=access_token,
    )

@router.post("/logout")
def logout(response: Response):
    response.delete_cookie("access_token")

    return JSONResponse(
        content={
            "success": True,
            "message": "Logged out successfully",
        }
    )