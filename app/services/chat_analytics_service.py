from app.repositories.chat_analytics_repository import (
    ChatAnalyticsRepository,
)


class ChatAnalyticsService:

    def __init__(
        self,
        repository: ChatAnalyticsRepository,
    ):
        self.repository = repository

    # -------------------------------------------------
    # Dashboard Overview
    # -------------------------------------------------

    def overview(self):

        return {

            "total_chats":
                self.repository.total_chats(),

            "total_messages":
                self.repository.total_messages(),

            "user_messages":
                self.repository.total_user_messages(),

            "ai_messages":
                self.repository.total_ai_messages(),

            "average_messages_per_chat":
                self.repository.average_messages_per_chat(),

        }

    # -------------------------------------------------
    # Recent Chats
    # -------------------------------------------------

    def recent_chats(self):

        return self.repository.recent_chats()

    # -------------------------------------------------
    # Recent Messages
    # -------------------------------------------------

    def recent_messages(self):

        return self.repository.recent_messages()

    # -------------------------------------------------
    # Messages Per Chat
    # -------------------------------------------------

    def messages_per_chat(self):

        rows = self.repository.messages_per_chat()

        return [

            {

                "chat_id": row.id,

                "title": row.title,

                "messages": row.messages,

            }

            for row in rows

        ]

    # -------------------------------------------------
    # Top Chats
    # -------------------------------------------------

    def top_chats(self):

        rows = self.repository.top_chats()

        return [

            {

                "chat_id": row.id,

                "title": row.title,

                "messages": row.messages,

            }

            for row in rows

        ]