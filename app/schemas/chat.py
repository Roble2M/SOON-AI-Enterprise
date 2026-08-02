from datetime import datetime

from pydantic import BaseModel


# -------------------------
# Requests
# -------------------------

class CreateChatRequest(BaseModel):
    title: str = "New Chat"


class RenameChatRequest(BaseModel):
    title: str


class SendMessageRequest(BaseModel):
    prompt: str
    document_id: int | None = None


# -------------------------
# Responses
# -------------------------

class MessageResponse(BaseModel):
    id: int
    role: str
    content: str
    created_at: datetime

    class Config:
        from_attributes = True


class ChatResponse(BaseModel):
    id: int
    title: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ChatDetailResponse(ChatResponse):
    messages: list[MessageResponse] = []