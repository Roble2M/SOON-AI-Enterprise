from sqlalchemy.orm import Session

from app.repositories.chat_repository import ChatRepository
from app.services.ai_service import ai_service

from app.services.ai.document_context import (
    DocumentContextService,
)

from app.services.ai.search_service import SearchService

from app.services.ai.prompt_builder import (
    prompt_builder,
)

from app.services.ai.source_service import (
    SourceService,
)

from app.services.ai.search_orchestrator import (
    SearchOrchestrator,
)

from app.services.ai.ranking_service import (
    ranking_service,
)

from app.core.logging import get_logger


logger = get_logger(__name__)


class ChatService:

    def __init__(self, db: Session):

        self.db = db

        self.repo = ChatRepository(db)

        self.document_context = DocumentContextService(db)

        self.search_service = SearchService(db)

        self.search = SearchOrchestrator(db)

    # -----------------------------------------
    # Chat Sessions
    # -----------------------------------------

    def new_chat(self):
        return self.repo.create_session()

    def list_chats(self):
        return self.repo.get_sessions()

    def get_chat(self, session_id: int):
        return self.repo.get_session(session_id)

    def delete_chat(self, session_id: int):
        return self.repo.delete_session(session_id)

    def rename_chat(
        self,
        session_id: int,
        title: str,
    ):
        return self.repo.rename_session(
            session_id,
            title,
        )

    def history(
        self,
        chat_id: int,
    ):
        return self.repo.get_messages(chat_id)

    # -----------------------------------------
    # Ask AI
    # -----------------------------------------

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

        # Save active document

        if document_id:

            self.repo.set_active_document(
                chat_id,
                document_id,
            )

        if document_id is None:

            document_id = self.repo.get_active_document(
                chat_id,
            )

        # Build context

        context = self.document_context.build_context(
            document_id,
        )

        # Semantic Search

        results = self.search.search(
            question=prompt,
            document_id=document_id,
        )

        results = ranking_service.rank(
            results,
        )

        # Prompt

        final_prompt = prompt_builder.build(
            user_prompt=prompt,
            document_context=context,
            search_results=results,
        )

        # AI

        response = ai_service.ask(
            final_prompt,
        )

        logger.info(
             "AI Provider=%s Model=%s Tokens=%s Latency=%.3fs",
            response.provider,
            response.model,
            response.usage.total_tokens,
            response.usage.latency,

        )

        answer = response.answer

        # Save assistant message

        self.repo.save_message(
            chat_id,
            "assistant",
            answer,
        )

        # Citations

        sources = SourceService(
            self.db,
        ).build_sources(
            results,
        )

        return {
           "answer": answer,
           "provider": response.provider,
           "model": response.model,
           "tokens": response.usage.total_tokens,
           "latency": response.usage.latency,
           "estimated_cost": response.usage.estimated_cost,
           "sources": sources,

        }