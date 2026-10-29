"""
Dimension score model - stores per-dimension predicted scores.
"""

from sqlalchemy import Boolean, Float, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.base import TimestampMixin, generate_uuid


class DimensionScore(TimestampMixin, Base):
    """
    A single dimension's predicted score within an assessment.
    Dimension names are NOT hardcoded — they come from the dataset.
    """

    __tablename__ = "dimension_scores"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=generate_uuid
    )
    assessment_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("assessments.id", ondelete="CASCADE"),
        nullable=False, index=True,
    )
    dimension_name: Mapped[str] = mapped_column(
        String(100), nullable=False, index=True
    )
    predicted_score: Mapped[float] = mapped_column(Float, nullable=False)
    confidence: Mapped[float | None] = mapped_column(Float, nullable=True)
    min_score: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    max_score: Mapped[float] = mapped_column(Float, nullable=False, default=10.0)
    is_valid: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    validation_notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Relationships
    assessment = relationship("Assessment", back_populates="dimension_scores")

    @property
    def normalized_score(self) -> float:
        """Score normalized to 0-1 range."""
        score_range = self.max_score - self.min_score
        if score_range == 0:
            return 0.0
        return (self.predicted_score - self.min_score) / score_range

    def __repr__(self) -> str:
        return (
            f"<DimensionScore {self.dimension_name}="
            f"{self.predicted_score:.2f} valid={self.is_valid}>"
        )
