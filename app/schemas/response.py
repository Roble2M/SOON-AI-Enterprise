from typing import Any, Generic, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    success: bool = True
    message: str = "Success"
    data: T | None = None


class ApiListResponse(BaseModel, Generic[T]):
    success: bool = True
    count: int
    data: list[T]


class ApiError(BaseModel):
    success: bool = False
    message: str