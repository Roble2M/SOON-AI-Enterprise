from datetime import datetime

from pydantic import BaseModel, ConfigDict


class DocumentCreate(BaseModel):
    filename: str
    original_name: str
    storage_path: str
    category: str = "general"
    file_type: str
    mime_type: str
    file_size: int
    checksum: str
    uploaded_by: str


class DocumentRead(BaseModel):
    id: str
    filename: str
    original_name: str
    storage_path: str
    category: str
    file_type: str
    mime_type: str
    file_size: int
    checksum: str
    uploaded_by: str

    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class DocumentList(BaseModel):
    success: bool
    count: int
    data: list[DocumentRead]