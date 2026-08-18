from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.session import get_db

from app.schemas.chat import (
    CreateChatRequest,
    RenameChatRequest,
    SendMessageRequest,
)

from app.services.chat_service import ChatService

from app.auth.permissions import require_roles
from app.models.user import User


router = APIRouter(
    prefix="/api/chat",
    tags=["Chat"],
)


# -------------------------------------------------------
# Create Chat
# -------------------------------------------------------

@router.post("")
def create_chat(
    payload: CreateChatRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "Administrator",
            "Manager",
            "Operator",
            "Viewer",
        )
    ),
):

    service = ChatService(db)

    if payload.title:

        return service.repo.create_session(
            payload.title
        )

    return service.new_chat()


# -------------------------------------------------------
# List Chats
# -------------------------------------------------------

@router.get("")
def list_chats(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "Administrator",
            "Manager",
            "Operator",
            "Viewer",
        )
    ),
):

    return ChatService(db).list_chats()


# -------------------------------------------------------
# Get Chat
# -------------------------------------------------------

@router.get("/{chat_id}")
def get_chat(
    chat_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "Administrator",
            "Manager",
            "Operator",
            "Viewer",
        )
    ),
):

    service = ChatService(db)

    chat = service.get_chat(chat_id)

    if not chat:

        raise HTTPException(
            status_code=404,
            detail="Chat not found",
        )

    return chat


# -------------------------------------------------------
# Chat History
# -------------------------------------------------------

@router.get("/{chat_id}/history")
def chat_history(
    chat_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "Administrator",
            "Manager",
            "Operator",
            "Viewer",
        )
    ),
):

    service = ChatService(db)

    chat = service.get_chat(chat_id)

    if not chat:

        raise HTTPException(
            status_code=404,
            detail="Chat not found",
        )

    return service.history(chat_id)


# -------------------------------------------------------
# Send Message
# -------------------------------------------------------

@router.post("/{chat_id}/message")
def send_message(
    chat_id: int,
    payload: SendMessageRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "Administrator",
            "Manager",
            "Operator",
            "Viewer",
        )
    ),
):

    service = ChatService(db)

    chat = service.get_chat(chat_id)

    if not chat:

        raise HTTPException(
            status_code=404,
            detail="Chat not found",
        )

    return service.ask(
        chat_id=chat_id,
        prompt=payload.prompt,
        document_id=payload.document_id,
    )


# -------------------------------------------------------
# Rename Chat
# -------------------------------------------------------

@router.put("/{chat_id}")
def rename_chat(
    chat_id: int,
    payload: RenameChatRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "Administrator",
            "Manager",
        )
    ),
):

    service = ChatService(db)

    chat = service.rename_chat(
        chat_id,
        payload.title,
    )

    if not chat:

        raise HTTPException(
            status_code=404,
            detail="Chat not found",
        )

    return chat


# -------------------------------------------------------
# Delete Chat
# -------------------------------------------------------

@router.delete("/{chat_id}")
def delete_chat(
    chat_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "Administrator",
            "Manager",
        )
    ),
):

    service = ChatService(db)

    deleted = service.delete_chat(chat_id)

    if not deleted:

        raise HTTPException(
            status_code=404,
            detail="Chat not found",
        )

    return {
        "success": True,
        "message": "Chat deleted successfully",
    }