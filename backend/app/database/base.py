"""
Database base model - provides the declarative base for all SQLAlchemy models.
"""

from sqlalchemy.orm import DeclarativeBase, MappedAsDataclass


class Base(DeclarativeBase):
    """Base class for all SQLAlchemy ORM models."""
    pass
