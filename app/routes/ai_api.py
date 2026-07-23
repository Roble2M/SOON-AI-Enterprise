from fastapi import APIRouter, HTTPException

from app.database.session import SessionLocal
from app.schemas.chat import (
    CreateChatRequest,
    RenameChatRequest,
    SendMessageRequest,
)
from app.services.ai_service import ai_service
from app.services.chat_service import ChatService

router = APIRouter(prefix="/api", tags=["AI API"])


# ---------------------------------------
# Legacy endpoint
# ---------------------------------------

@router.post("/chat")
async def chat(req: SendMessageRequest):
    return {
        "answer": ai_service.ask(req.prompt)
    }


# ---------------------------------------
# Chat Sessions
# ---------------------------------------

@router.post("/chats")
async def create_chat(req: CreateChatRequest):

    db = SessionLocal()

    try:
        service = ChatService(db)

        chat = service.new_chat(req.title)

        return {
            "id": chat.id,
            "title": chat.title,
        }

    finally:
        db.close()


@router.get("/chats")
async def list_chats():

    db = SessionLocal()

    try:
        service = ChatService(db)

        chats = service.list_chats()

        return [
            {
                "id": c.id,
                "title": c.title,
                "updated_at": c.updated_at,
            }
            for c in chats
        ]

    finally:
        db.close()


@router.get("/chats/{session_id}")
async def get_chat(session_id: int):

    db = SessionLocal()

    try:
        service = ChatService(db)

        chat = service.get_chat(session_id)

        if not chat:
            raise HTTPException(404, "Chat not found")

        messages = service.history(session_id)

        return {
            "id": chat.id,
            "title": chat.title,
            "messages": [
                {
                    "role": m.role,
                    "content": m.content,
                    "created_at": m.created_at,
                }
                for m in messages
            ],
        }

    finally:
        db.close()


@router.post("/chats/{session_id}/message")
async def send_message(
    session_id: int,
    req: SendMessageRequest,
):

    db = SessionLocal()

    try:
        service = ChatService(db)

        answer = service.ask(
            session_id,
            req.prompt,
        )

        return {
            "answer": answer
        }

    finally:
        db.close()


@router.put("/chats/{session_id}")
async def rename_chat(
    session_id: int,
    req: RenameChatRequest,
):

    db = SessionLocal()

    try:
        service = ChatService(db)

        chat = service.rename_chat(
            session_id,
            req.title,
        )

        if not chat:
            raise HTTPException(404, "Chat not found")

        return {
            "success": True
        }

    finally:
        db.close()


@router.delete("/chats/{session_id}")
async def delete_chat(session_id: int):

    db = SessionLocal()

    try:
        service = ChatService(db)

        ok = service.delete_chat(session_id)

        if not ok:
            raise HTTPException(404, "Chat not found")

        return {
            "success": True
        }

    finally:
        db.close()