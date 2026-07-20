from datetime import datetime

from pydantic import BaseModel, ConfigDict


class UserCreate(BaseModel):
    full_name: str
    email: str
    password: str
    role: str = "staff"


class UserUpdate(BaseModel):
    full_name: str | None = None
    email: str | None = None
    password: str | None = None
    role: str | None = None
    is_active: bool | None = None


class UserRead(BaseModel):
    id: str
    full_name: str
    email: str
    role: str
    is_active: bool

    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
    )


class UserList(BaseModel):
    success: bool = True
    count: int
    data: list[UserRead]