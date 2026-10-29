"""
Feedback schemas for O4 dimension-specific feedback.
"""

from pydantic import BaseModel


class FeedbackItemResponse(BaseModel):
    """Single feedback item for a dimension."""
    id: str
    dimension_name: str
    category: str  # strength | improvement | action
    issue: str
    explanation: str
    recommendation: str
    priority: int

    model_config = {"from_attributes": True}


class DimensionFeedback(BaseModel):
    """All feedback for a single dimension, grouped by category."""
    dimension_name: str
    strengths: list[FeedbackItemResponse] = []
    improvements: list[FeedbackItemResponse] = []
    actions: list[FeedbackItemResponse] = []


class AssessmentFeedbackResponse(BaseModel):
    """Complete feedback for an assessment, organized by dimension."""
    assessment_id: str
    is_prototype: bool
    dimensions: list[DimensionFeedback] = []
