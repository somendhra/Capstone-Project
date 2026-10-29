"""
Expert rating model - stores human expert ratings for evaluation.
Used in O2 to validate predictions against expert judgments.
"""

from sqlalchemy import Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.base import TimestampMixin, generate_uuid


class ExpertRating(TimestampMixin, Base):
    """Expert-assigned score for a specific dimension of an essay."""

    __tablename__ = "expert_ratings"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=generate_uuid
    )
    essay_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("essays.id", ondelete="CASCADE"),
        nullable=False, index=True,
    )
    dimension_name: Mapped[str] = mapped_column(
        String(100), nullable=False, index=True
    )
    score: Mapped[float] = mapped_column(Float, nullable=False)
    rater_id: Mapped[str | None] = mapped_column(String(100), nullable=True)

    # Relationships
    essay = relationship("Essay", back_populates="expert_ratings")

    def __repr__(self) -> str:
        return (
            f"<ExpertRating essay={self.essay_id[:8]} "
            f"{self.dimension_name}={self.score:.1f}>"
        )
