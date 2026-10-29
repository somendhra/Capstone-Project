"""
Essay model - stores submitted learner essays.
"""

import enum

from sqlalchemy import Enum, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.base import TimestampMixin, generate_uuid


class EssayStatus(str, enum.Enum):
    """Essay processing status."""
    SUBMITTED = "submitted"
    PROCESSING = "processing"
    ASSESSED = "assessed"
    ERROR = "error"


class Essay(TimestampMixin, Base):
    """Learner essay submission."""

    __tablename__ = "essays"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=generate_uuid
    )
    user_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False, index=True,
    )
    title: Mapped[str | None] = mapped_column(String(500), nullable=True)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    word_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    status: Mapped[EssayStatus] = mapped_column(
        Enum(EssayStatus), nullable=False, default=EssayStatus.SUBMITTED
    )

    # Relationships
    user = relationship("User", back_populates="essays")
    assessments = relationship("Assessment", back_populates="essay", lazy="selectin")
    expert_ratings = relationship("ExpertRating", back_populates="essay", lazy="selectin")

    def __repr__(self) -> str:
        return f"<Essay {self.id[:8]} status={self.status.value} words={self.word_count}>"
