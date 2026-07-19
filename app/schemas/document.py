from pydantic import BaseModel, ConfigDict


class DocumentCreate(BaseModel):
    filename: str
    original_name: str
    file_type: str
    file_size: int
    uploaded_by: str


class DocumentRead(BaseModel):
    id: str
    filename: str
    original_name: str
    file_type: str
    file_size: int
    uploaded_by: str

    model_config = ConfigDict(from_attributes=True)


class DocumentList(BaseModel):
    success: bool
    count: int
    data: list[DocumentRead]