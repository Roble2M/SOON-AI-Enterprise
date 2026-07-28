from datetime import datetime

from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text

from app.database.base import Base


class AIAnalysis(Base):

    __tablename__ = "ai_analysis"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    document_id = Column(
        Integer,
        ForeignKey("documents.id"),
        nullable=False
    )

    analysis_type = Column(
        String(50),
        nullable=False
    )

    result = Column(
        Text,
        nullable=False
    )

    model = Column(
        String(100),
        nullable=False
    )

    prompt_name = Column(
        String(100),
        nullable=True
    )

    status = Column(
        String(30),
        default="completed"
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )