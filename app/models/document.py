from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base_model import BaseModel


class Document(BaseModel):
    __tablename__ = "documents"

    filename: Mapped[str] = mapped_column(String(255))

    original_name: Mapped[str] = mapped_column(String(255))

    storage_path: Mapped[str] = mapped_column(String(500))

    category: Mapped[str] = mapped_column(
        String(100),
        default="general",
    )

    file_type: Mapped[str] = mapped_column(String(50))

    mime_type: Mapped[str] = mapped_column(String(100))

    file_size: Mapped[int] = mapped_column(Integer)

    checksum: Mapped[str] = mapped_column(String(64))

    uploaded_by: Mapped[str] = mapped_column(
        ForeignKey("users.id")
    )

    summary: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    summary_generated_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )