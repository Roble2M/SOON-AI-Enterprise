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

    def ask(
    self,
    chat_id: int,
    prompt: str,
    document_id: int | None = None,
):

        # Save user message
        self.repo.save_message(
            chat_id,
            "user",
            prompt,
        )

        # TODO:
        # Sprint 3:
        # Load conversation history and send it to AI.

        answer = ai_service.ask(prompt)

        # Save assistant response
        self.repo.save_message(
            chat_id,
            "assistant",
            answer,
        )

        return answer

    def history(self, chat_id: int):
        return self.repo.get_messages(chat_id)