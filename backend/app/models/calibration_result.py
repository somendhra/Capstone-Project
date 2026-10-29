"""
Calibration result model - stores calibration analysis per dimension.
"""

from sqlalchemy import Float, ForeignKey, JSON, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.base import TimestampMixin, generate_uuid


class CalibrationResult(TimestampMixin, Base):
    """Stores calibration analysis results for a specific dimension."""

    __tablename__ = "calibration_results"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=generate_uuid
    )
    evaluation_run_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("evaluation_runs.id", ondelete="CASCADE"),
        nullable=False, index=True,
    )
    dimension_name: Mapped[str] = mapped_column(String(100), nullable=False)
    calibration_error: Mapped[float] = mapped_column(Float, nullable=False)
    reliability_data: Mapped[dict | None] = mapped_column(
        JSON, nullable=True,
        comment="Binned reliability diagram data"
    )

    # Relationships
    evaluation_run = relationship("EvaluationRun", back_populates="calibration_results")

    def __repr__(self) -> str:
        return (
            f"<CalibrationResult {self.dimension_name} "
            f"error={self.calibration_error:.4f}>"
        )
