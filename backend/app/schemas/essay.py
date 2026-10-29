"""
Essay schemas for submission and retrieval.
"""

from datetime import datetime
from pydantic import BaseModel, Field


class EssaySubmitRequest(BaseModel):
    """Essay submission request with input validation."""
    title: str | None = Field(default=None, max_length=500)
    content: str = Field(
        min_length=50,
        max_length=50000,
        description="Essay text content (minimum 50 characters)",
    )


class EssayResponse(BaseModel):
    """Essay response."""
    id: str
    user_id: str
    title: str | None
    content: str
    word_count: int
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class EssayListItem(BaseModel):
    """Compact essay representation for lists."""
    id: str
    title: str | None
    word_count: int
    status: str
    created_at: datetime

    model_config = {"from_attributes": True}
