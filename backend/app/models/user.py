"""
User model - stores learner, teacher, and admin accounts.
"""

import enum

from sqlalchemy import Enum, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.base import TimestampMixin, generate_uuid


class UserRole(str, enum.Enum):
    """User roles for authorization."""
    LEARNER = "learner"
    TEACHER = "teacher"
    ADMIN = "admin"


class User(TimestampMixin, Base):
    """User account model."""

    __tablename__ = "users"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=generate_uuid
    )
    email: Mapped[str] = mapped_column(
        String(255), unique=True, nullable=False, index=True
    )
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[UserRole] = mapped_column(
        Enum(UserRole), nullable=False, default=UserRole.LEARNER
    )
    is_active: Mapped[bool] = mapped_column(default=True, nullable=False)

    # Relationships
    essays = relationship("Essay", back_populates="user", lazy="selectin")
    assessments = relationship("Assessment", back_populates="user", lazy="selectin")
    learner_metadata = relationship(
        "LearnerMetadata", back_populates="user", uselist=False, lazy="selectin"
    )

    def __repr__(self) -> str:
        return f"<User {self.email} ({self.role.value})>"
