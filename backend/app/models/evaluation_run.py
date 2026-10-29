"""
Evaluation run model - stores metrics from evaluating a model on a data split.
"""

import enum

from sqlalchemy import Enum, ForeignKey, JSON, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.base import TimestampMixin, generate_uuid


class EvaluationStatus(str, enum.Enum):
    """Evaluation run status."""
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


class EvaluationRun(TimestampMixin, Base):
    """Records metrics from evaluating a model on a specific data split."""

    __tablename__ = "evaluation_runs"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=generate_uuid
    )
    experiment_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("experiments.id", ondelete="CASCADE"),
        nullable=False, index=True,
    )
    split: Mapped[str] = mapped_column(
        String(20), nullable=False, comment="train, val, or test"
    )
    metrics: Mapped[dict | None] = mapped_column(
        JSON, nullable=True, comment="Per-dimension and aggregate metrics"
    )
    status: Mapped[EvaluationStatus] = mapped_column(
        Enum(EvaluationStatus), nullable=False, default=EvaluationStatus.RUNNING
    )

    # Relationships
    experiment = relationship("Experiment", back_populates="evaluation_runs")
    fairness_results = relationship(
        "FairnessResult", back_populates="evaluation_run", lazy="selectin",
        cascade="all, delete-orphan",
    )
    calibration_results = relationship(
        "CalibrationResult", back_populates="evaluation_run", lazy="selectin",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return f"<EvaluationRun split={self.split} ({self.status.value})>"
