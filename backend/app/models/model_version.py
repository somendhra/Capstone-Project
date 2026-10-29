"""
Model version - tracks ML model versions for reproducibility.
"""

import enum

from sqlalchemy import Enum, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.base import TimestampMixin, generate_uuid


class ModelStatus(str, enum.Enum):
    """Model lifecycle status."""
    TRAINING = "training"
    TRAINED = "trained"
    VALIDATED = "validated"
    DEPLOYED = "deployed"
    RETIRED = "retired"


class ModelVersion(TimestampMixin, Base):
    """Tracks a specific version of the ML model for reproducibility (O2)."""

    __tablename__ = "model_versions"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=generate_uuid
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    version: Mapped[str] = mapped_column(String(50), nullable=False)
    architecture: Mapped[str] = mapped_column(String(255), nullable=False)
    config: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    dataset_version: Mapped[str | None] = mapped_column(String(255), nullable=True)
    checkpoint_path: Mapped[str | None] = mapped_column(String(500), nullable=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[ModelStatus] = mapped_column(
        Enum(ModelStatus), nullable=False, default=ModelStatus.TRAINING
    )

    # Relationships
    assessments = relationship("Assessment", back_populates="model_version", lazy="selectin")
    experiments = relationship("Experiment", back_populates="model_version", lazy="selectin")

    def __repr__(self) -> str:
        return f"<ModelVersion {self.name} v{self.version} ({self.status.value})>"
