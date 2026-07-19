from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base_model import BaseModel


class Document(BaseModel):
    __tablename__ = "documents"

    filename: Mapped[str] = mapped_column(String(255))

    original_name: Mapped[str] = mapped_column(String(255))

    file_type: Mapped[str] = mapped_column(String(50))

    file_size: Mapped[int] = mapped_column(Integer)

    uploaded_by: Mapped[str] = mapped_column(
        ForeignKey("users.id")
    )

    upload_date: Mapped[str] = mapped_column(String(50))