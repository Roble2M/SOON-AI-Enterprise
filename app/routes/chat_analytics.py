from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.session import get_db

from app.repositories.chat_analytics_repository import (
    ChatAnalyticsRepository,
)

from app.services.chat_analytics_service import (
    ChatAnalyticsService,
)


router = APIRouter(
    prefix="/api/chat-analytics",
    tags=["Chat Analytics"],
)


# ---------------------------------------------------------
# Dependency
# ---------------------------------------------------------

def get_chat_analytics_service(
    db: Session = Depends(get_db),
):

    repository = ChatAnalyticsRepository(
        db,
    )

    return ChatAnalyticsService(
        repository,
    )


# ---------------------------------------------------------
# Overview
# ---------------------------------------------------------

@router.get("/overview")
def overview(

    service: ChatAnalyticsService = Depends(
        get_chat_analytics_service,
    ),

):

    return service.overview()


# ---------------------------------------------------------
# Recent Chats
# ---------------------------------------------------------

@router.get("/recent-chats")
def recent_chats(

    service: ChatAnalyticsService = Depends(
        get_chat_analytics_service,
    ),

):

    return service.recent_chats()


# ---------------------------------------------------------
# Recent Messages
# ---------------------------------------------------------

@router.get("/recent-messages")
def recent_messages(

    service: ChatAnalyticsService = Depends(
        get_chat_analytics_service,
    ),

):

    return service.recent_messages()


# ---------------------------------------------------------
# Top Chats
# ---------------------------------------------------------

@router.get("/top-chats")
def top_chats(

    service: ChatAnalyticsService = Depends(
        get_chat_analytics_service,
    ),

):

    return service.top_chats()


# ---------------------------------------------------------
# Messages Per Chat
# ---------------------------------------------------------

@router.get("/messages-per-chat")
def messages_per_chat(

    service: ChatAnalyticsService = Depends(
        get_chat_analytics_service,
    ),

):

    return service.messages_per_chat()