from sqlalchemy.orm import Session

from app.repositories.chat_repository import ChatRepository
from app.services.ai_service import ai_service
from app.services.ai.document_context import DocumentContextService
from app.services.ai.search_service import SearchService
from app.services.ai.prompt_builder import prompt_builder
from app.services.ai.source_service import SourceService
from app.services.ai.semantic_search_service import (
    semantic_search_service,
)
from app.services.ai.search_orchestrator import (
    SearchOrchestrator,
)

from app.services.ai.ranking_service import (
    ranking_service,
)


class ChatService:

    def __init__(self, db: Session):
        self.db = db
        self.repo = ChatRepository(db)

        self.document_context = DocumentContextService(db)
        self.search_service = SearchService(db)
        self.search = SearchOrchestrator(db)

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

        # Save attached document for this chat
        if document_id:
            self.repo.set_active_document(
                chat_id,
                document_id,
            )

        # Reuse previous document if user didn't attach one
        if document_id is None:
            document_id = self.repo.get_active_document(
                chat_id
            )

        # Build document context
        context = self.document_context.build_context(
            document_id
        )

        # Search knowledge base
        results = self.search.search(
              question=prompt,
              document_id=document_id,
        )

        # Build final prompt
        final_prompt = prompt_builder.build(
            user_prompt=prompt,
            document_context=context,
            search_results=results,
        )

        results = ranking_service.rank(results)

               # Ask AI
        answer = ai_service.ask(final_prompt)

        # Build citations
        sources = SourceService(self.db).build_sources(
            results
        )

        # Save assistant response
        self.repo.save_message(
            chat_id,
            "assistant",
            answer,
        )

        return {
            "answer": answer,
            "sources": sources,
        }