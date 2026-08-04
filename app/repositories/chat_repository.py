from datetime import datetime

from sqlalchemy.orm import Session

from app.models.chat import ChatSession, ChatMessage


class ChatRepository:

    def __init__(self, db: Session):
        self.db = db

    # ----------------------------
    # Chat Sessions
    # ----------------------------

    def create_session(self, title: str = "New Chat") -> ChatSession:
        session = ChatSession(title=title)

        self.db.add(session)
        self.db.commit()
        self.db.refresh(session)

        return session

    def get_sessions(self):
        return (
            self.db.query(ChatSession)
            .order_by(ChatSession.updated_at.desc())
            .all()
        )

    def get_session(self, session_id: int):
        return (
            self.db.query(ChatSession)
            .filter(ChatSession.id == session_id)
            .first()
        )

    def rename_session(self, session_id: int, title: str):
        session = self.get_session(session_id)

        if not session:
            return None

        session.title = title
        session.updated_at = datetime.utcnow()

        self.db.commit()
        self.db.refresh(session)

        return session

    def delete_session(self, session_id: int):
        session = self.get_session(session_id)

        if not session:
            return False

        self.db.delete(session)
        self.db.commit()

        return True

    # ----------------------------
    # Messages
    # ----------------------------

    def save_message(
        self,
        session_id: int,
        role: str,
        content: str,
    ) -> ChatMessage:

        message = ChatMessage(
            session_id=session_id,
            role=role,
            content=content,
        )

        session = self.get_session(session_id)

        if session:
            session.updated_at = datetime.utcnow()

        self.db.add(message)
        self.db.commit()
        self.db.refresh(message)

        return message

    def get_messages(self, session_id: int):
        return (
            self.db.query(ChatMessage)
            .filter(ChatMessage.session_id == session_id)
            .order_by(ChatMessage.created_at.asc())
            .all()
        )

    # ----------------------------
    # Active Document
    # ----------------------------

    def set_active_document(
        self,
        session_id: int,
        document_id: int | None,
    ):
        session = self.get_session(session_id)

        if not session:
            return None

        session.active_document_id = document_id
        session.updated_at = datetime.utcnow()

        self.db.commit()
        self.db.refresh(session)

        return session

    def get_active_document(
        self,
        session_id: int,
    ) -> int | None:

        session = self.get_session(session_id)

        if not session:
            return None

        return session.active_document_id