"""
Assessment schemas.
"""

from datetime import datetime
from pydantic import BaseModel

from app.schemas.dimension import DimensionScoreResponse
from app.schemas.feedback import FeedbackItemResponse


class AssessmentCreateRequest(BaseModel):
    """Request to trigger assessment for an essay."""
    essay_id: str


class AssessmentResponse(BaseModel):
    """Full assessment response with dimension scores and feedback."""
    id: str
    essay_id: str
    user_id: str
    status: str
    latency_ms: float | None
    is_prototype: bool
    error_message: str | None
    created_at: datetime
    dimension_scores: list[DimensionScoreResponse] = []
    feedback_items: list[FeedbackItemResponse] = []

    model_config = {"from_attributes": True}


class AssessmentListItem(BaseModel):
    """Compact assessment for lists."""
    id: str
    essay_id: str
    status: str
    is_prototype: bool
    created_at: datetime
    dimension_count: int = 0

    model_config = {"from_attributes": True}
