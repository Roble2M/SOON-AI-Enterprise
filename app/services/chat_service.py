from sqlalchemy.orm import Session

from app.repositories.chat_repository import ChatRepository
from app.services.ai_service import ai_service
from app.services.ai.document_context import DocumentContextService



class ChatService:

    def __init__(self, db: Session):
        self.db = db
        self.repo = ChatRepository(db)
        self.document_context = DocumentContextService(db)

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

    def history(self, chat_id: int):
        return self.repo.get_messages(chat_id)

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

        final_prompt = self.document_context.build_prompt(
            document_id,
            prompt,
        )

        answer = ai_service.ask(final_prompt)

        # Save assistant response
        self.repo.save_message(
            chat_id,
            "assistant",
            answer,
        )

        return answer

    