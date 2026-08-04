from pydantic import BaseModel


class ChatSource(BaseModel):
    document_id: int
    document_name: str
    chunk_id: int


class ChatResponse(BaseModel):
    answer: str
    sources: list[ChatSource]