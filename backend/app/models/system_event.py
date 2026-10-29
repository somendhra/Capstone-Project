"""
System event model - audit log for system operations.
"""

import enum

from sqlalchemy import Enum, JSON, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base
from app.models.base import TimestampMixin, generate_uuid


class EventSeverity(str, enum.Enum):
    """Event severity levels."""
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    CRITICAL = "critical"


class SystemEvent(TimestampMixin, Base):
    """
    System event log for auditing and monitoring.
    Records security events, errors, and operational events.
    """

    __tablename__ = "system_events"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=generate_uuid
    )
    event_type: Mapped[str] = mapped_column(
        String(100), nullable=False, index=True,
        comment="e.g., auth.login, assessment.completed, error.model_timeout"
    )
    severity: Mapped[EventSeverity] = mapped_column(
        Enum(EventSeverity), nullable=False, default=EventSeverity.INFO
    )
    details: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    user_id: Mapped[str | None] = mapped_column(String(36), nullable=True)
    ip_address: Mapped[str | None] = mapped_column(String(45), nullable=True)

    def __repr__(self) -> str:
        return f"<SystemEvent {self.event_type} ({self.severity.value})>"
