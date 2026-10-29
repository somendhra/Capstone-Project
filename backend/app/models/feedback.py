"""
Feedback model - stores dimension-specific actionable feedback.
Implements O4: each feedback item is tied to a specific dimension
and contains issue, explanation, and recommendation.
"""

from sqlalchemy import ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.base import TimestampMixin, generate_uuid


class FeedbackItem(TimestampMixin, Base):
    """
    A single piece of dimension-specific feedback.
    Structure: Assessment → Issue → Explanation → Actionable Recommendation
    """

    __tablename__ = "feedback_items"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=generate_uuid
    )
    assessment_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("assessments.id", ondelete="CASCADE"),
        nullable=False, index=True,
    )
    dimension_name: Mapped[str] = mapped_column(String(100), nullable=False)
    category: Mapped[str] = mapped_column(
        String(50), nullable=False,
        comment="strength | improvement | action"
    )
    issue: Mapped[str] = mapped_column(Text, nullable=False)
    explanation: Mapped[str] = mapped_column(Text, nullable=False)
    recommendation: Mapped[str] = mapped_column(Text, nullable=False)
    priority: Mapped[int] = mapped_column(
        Integer, nullable=False, default=0,
        comment="Lower number = higher priority"
    )

    # Relationships
    assessment = relationship("Assessment", back_populates="feedback_items")

    def __repr__(self) -> str:
        return (
            f"<FeedbackItem {self.dimension_name} "
            f"category={self.category} priority={self.priority}>"
        )
