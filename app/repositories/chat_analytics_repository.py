from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.chat import ChatSession, ChatMessage


class ChatAnalyticsRepository:

    def __init__(self, db: Session):
        self.db = db

    # -------------------------------------------------
    # Total Chats
    # -------------------------------------------------

    def total_chats(self):

        return (
            self.db.query(ChatSession)
            .count()
        )

    # -------------------------------------------------
    # Total Messages
    # -------------------------------------------------

    def total_messages(self):

        return (
            self.db.query(ChatMessage)
            .count()
        )

    # -------------------------------------------------
    # User Messages
    # -------------------------------------------------

    def total_user_messages(self):

        return (
            self.db.query(ChatMessage)
            .filter(ChatMessage.role == "user")
            .count()
        )

    # -------------------------------------------------
    # AI Messages
    # -------------------------------------------------

    def total_ai_messages(self):

        return (
            self.db.query(ChatMessage)
            .filter(ChatMessage.role == "assistant")
            .count()
        )

    # -------------------------------------------------
    # Recent Chats
    # -------------------------------------------------

    def recent_chats(
        self,
        limit: int = 10,
    ):

        return (
            self.db.query(ChatSession)
            .order_by(
                ChatSession.updated_at.desc()
            )
            .limit(limit)
            .all()
        )

    # -------------------------------------------------
    # Recent Messages
    # -------------------------------------------------

    def recent_messages(
        self,
        limit: int = 10,
    ):

        return (
            self.db.query(ChatMessage)
            .order_by(
                ChatMessage.created_at.desc()
            )
            .limit(limit)
            .all()
        )

    # -------------------------------------------------
    # Messages Per Chat
    # -------------------------------------------------

    def messages_per_chat(self):

        return (
            self.db.query(

                ChatSession.id,

                ChatSession.title,

                func.count(
                    ChatMessage.id
                ).label("messages")

            )
            .outerjoin(

                ChatMessage,

                ChatMessage.session_id == ChatSession.id,

            )
            .group_by(

                ChatSession.id,

                ChatSession.title,

            )
            .order_by(

                func.count(
                    ChatMessage.id
                ).desc()

            )
            .all()
        )

    # -------------------------------------------------
    # Most Active Chats
    # -------------------------------------------------

    def top_chats(
        self,
        limit: int = 5,
    ):

        return (
            self.db.query(

                ChatSession.id,

                ChatSession.title,

                func.count(
                    ChatMessage.id
                ).label("messages")

            )
            .outerjoin(

                ChatMessage,

                ChatMessage.session_id == ChatSession.id,

            )
            .group_by(

                ChatSession.id,

                ChatSession.title,

            )
            .order_by(

                func.count(
                    ChatMessage.id
                ).desc()

            )
            .limit(limit)
            .all()
        )

    # -------------------------------------------------
    # Average Messages Per Chat
    # -------------------------------------------------

    def average_messages_per_chat(self):

        total_chats = self.total_chats()

        if total_chats == 0:

            return 0

        return round(

            self.total_messages() / total_chats,

            2,

        )