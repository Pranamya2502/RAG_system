from datetime import datetime

from sqlalchemy import DateTime, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base


class Document(Base):
    __tablename__ = "documents"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    filename: Mapped[str] = mapped_column(String(255), nullable=False)
    filetype: Mapped[str] = mapped_column(String(20), nullable=False)
    filepath: Mapped[str] = mapped_column(String(500), nullable=False)

    word_count: Mapped[int] = mapped_column(Integer, default=0)
    language: Mapped[str] = mapped_column(String(20), default="unknown")

    content: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    processed_content: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        default="",
    )

    uploaded_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )