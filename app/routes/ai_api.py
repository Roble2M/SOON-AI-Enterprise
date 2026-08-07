from fastapi import APIRouter, Depends, HTTPException

from app.database.session import SessionLocal
from app.schemas.chat import (
    CreateChatRequest,
    RenameChatRequest,
    SendMessageRequest,
)
from app.services.chat_service import ChatService
from app.schemas.chat_response import ChatResponse
from fastapi import Depends
from app.database.session import get_db
from app.repositories.system_setting_repository import SystemSettingRepository
from app.services.system_setting_service import SystemSettingService
from app.services.ai_settings_service import AISettingsService
from app.services.ai_service import AIService

router = APIRouter(prefix="/api", tags=["AI API"])


# --------------------------------
# Dependency
# --------------------------------

def get_chat_service():

    db = SessionLocal()

    try:
        yield ChatService(db)
    finally:
        db.close()


# --------------------------------
# Chat Sessions
# --------------------------------

@router.get("/chats")
async def list_chats(
    service: ChatService = Depends(get_chat_service),
):
    return service.list_chats()


@router.post("/chats")
async def create_chat(
    req: CreateChatRequest,
    service: ChatService = Depends(get_chat_service),
):
    chat = service.new_chat()

    if req.title.strip():
        chat = service.rename_chat(chat.id, req.title)

    return chat


@router.get("/chats/{chat_id}")
async def get_chat(
    chat_id: int,
    service: ChatService = Depends(get_chat_service),
):
    chat = service.get_chat(chat_id)

    if chat is None:
        raise HTTPException(
            status_code=404,
            detail="Chat not found",
        )

    return {
        "id": chat.id,
        "title": chat.title,
        "created_at": chat.created_at,
        "updated_at": chat.updated_at,
        "messages": service.history(chat_id),
    }


@router.put("/chats/{chat_id}")
async def rename_chat(
    chat_id: int,
    req: RenameChatRequest,
    service: ChatService = Depends(get_chat_service),
):
    chat = service.rename_chat(
        chat_id,
        req.title,
    )

    if chat is None:
        raise HTTPException(
            status_code=404,
            detail="Chat not found",
        )

    return chat


@router.delete("/chats/{chat_id}")
async def delete_chat(
    chat_id: int,
    service: ChatService = Depends(get_chat_service),
):
    ok = service.delete_chat(chat_id)

    if not ok:
        raise HTTPException(
            status_code=404,
            detail="Chat not found",
        )

    return {
        "success": True
    }

# --------------------------------
# Messages
# --------------------------------

@router.post(
    "/chats/{chat_id}/message",
    response_model=ChatResponse,
)
async def send_message(
    chat_id: int,
    req: SendMessageRequest,
    service: ChatService = Depends(get_chat_service),
):
    chat = service.get_chat(chat_id)

    if chat is None:
        raise HTTPException(
            status_code=404,
            detail="Chat not found",
        )

    response = service.ask(
        chat_id=chat_id,
        prompt=req.prompt,
        document_id=req.document_id,
    )

    return response


@router.post("/ai/test")
def test_ai_connection(
    db=Depends(get_db),
):

    repository = SystemSettingRepository(db)

    settings_service = SystemSettingService(repository)

    ai_settings = AISettingsService(settings_service)

    ai_service = AIService(ai_settings)

    return ai_service.test_connection()