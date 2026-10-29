"""
Experiment model - tracks ML experiments for reproducibility (O2).
Records seed, split, configuration, and links to evaluation runs.
"""

import enum

from sqlalchemy import Enum, ForeignKey, Integer, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.base import TimestampMixin, generate_uuid


class ExperimentStatus(str, enum.Enum):
    """Experiment lifecycle status."""
    CREATED = "created"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


class Experiment(TimestampMixin, Base):
    """Records a complete ML experiment with full reproducibility metadata."""

    __tablename__ = "experiments"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=generate_uuid
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    model_version_id: Mapped[str | None] = mapped_column(
        String(36), ForeignKey("model_versions.id", ondelete="SET NULL"),
        nullable=True,
    )
    config: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    seed: Mapped[int] = mapped_column(Integer, nullable=False, default=42)
    status: Mapped[ExperimentStatus] = mapped_column(
        Enum(ExperimentStatus), nullable=False, default=ExperimentStatus.CREATED
    )

    # Relationships
    model_version = relationship("ModelVersion", back_populates="experiments")
    evaluation_runs = relationship(
        "EvaluationRun", back_populates="experiment", lazy="selectin",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return f"<Experiment {self.name} seed={self.seed} ({self.status.value})>"
