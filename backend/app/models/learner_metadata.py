"""
Learner metadata model - stores first-language and proficiency info.
Required for O3 fairness analysis across first-language groups.
"""

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.base import TimestampMixin, generate_uuid


class LearnerMetadata(TimestampMixin, Base):
    """Extended learner profile data used for fairness analysis."""

    __tablename__ = "learner_metadata"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=generate_uuid
    )
    user_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("users.id", ondelete="CASCADE"),
        unique=True, nullable=False, index=True,
    )
    first_language: Mapped[str | None] = mapped_column(
        String(100), nullable=True
    )
    proficiency_level: Mapped[str | None] = mapped_column(
        String(50), nullable=True
    )

    # Relationships
    user = relationship("User", back_populates="learner_metadata")

    def __repr__(self) -> str:
        return f"<LearnerMetadata user={self.user_id} L1={self.first_language}>"
