"""
Fairness result model - stores O3 per-group fairness metrics.
"""

from sqlalchemy import Float, ForeignKey, Integer, JSON, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.base import TimestampMixin, generate_uuid


class FairnessResult(TimestampMixin, Base):
    """
    Stores fairness analysis results for a specific dimension and
    first-language group. Implements O3 bias analysis.
    """

    __tablename__ = "fairness_results"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=generate_uuid
    )
    evaluation_run_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("evaluation_runs.id", ondelete="CASCADE"),
        nullable=False, index=True,
    )
    dimension_name: Mapped[str] = mapped_column(String(100), nullable=False)
    group_attribute: Mapped[str] = mapped_column(
        String(100), nullable=False, comment="e.g., first_language"
    )
    group_value: Mapped[str] = mapped_column(
        String(100), nullable=False, comment="e.g., Spanish, Mandarin"
    )
    sample_count: Mapped[int] = mapped_column(Integer, nullable=False)
    mae: Mapped[float] = mapped_column(Float, nullable=False)
    rmse: Mapped[float] = mapped_column(Float, nullable=False)
    error_distribution: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    ci_lower: Mapped[float | None] = mapped_column(Float, nullable=True)
    ci_upper: Mapped[float | None] = mapped_column(Float, nullable=True)

    # Relationships
    evaluation_run = relationship("EvaluationRun", back_populates="fairness_results")

    def __repr__(self) -> str:
        return (
            f"<FairnessResult {self.dimension_name} "
            f"{self.group_attribute}={self.group_value} "
            f"MAE={self.mae:.3f} n={self.sample_count}>"
        )
