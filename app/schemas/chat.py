from pydantic import BaseModel


class CreateChatRequest(BaseModel):
    title: str = "New Chat"


class RenameChatRequest(BaseModel):
    title: str


class SendMessageRequest(BaseModel):
    prompt: str