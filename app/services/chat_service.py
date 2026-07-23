from sqlalchemy.orm import Session

from app.repositories.chat_repository import ChatRepository
from app.services.ai_service import ai_service


class ChatService:

    def __init__(self, db: Session):
        self.db = db
        self.repo = ChatRepository(db)

    # -------------------------
    # Chat Sessions
    # -------------------------

    def new_chat(self):
        return self.repo.create_session()

    def list_chats(self):
        return self.repo.get_sessions()

    def get_chat(self, session_id: int):
        return self.repo.get_session(session_id)

    def delete_chat(self, session_id: int):
        return self.repo.delete_session(session_id)

    def rename_chat(self, session_id: int, title: str):
        return self.repo.rename_session(session_id, title)

    # -------------------------
    # AI Conversation
    # -------------------------

    def ask(self, session_id: int, prompt: str):

        # Save user message
        self.repo.save_message(
            session_id,
            "user",
            prompt,
        )

        # TODO:
        # Sprint 3:
        # Load conversation history and send it to AI.

        answer = ai_service.ask(prompt)

        # Save assistant response
        self.repo.save_message(
            session_id,
            "assistant",
            answer,
        )

        return answer

    def history(self, session_id: int):
        return self.repo.get_messages(session_id)