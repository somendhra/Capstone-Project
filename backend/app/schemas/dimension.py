"""
Dimension score schemas.
"""

from pydantic import BaseModel


class DimensionScoreResponse(BaseModel):
    """Per-dimension score in an assessment."""
    id: str
    dimension_name: str
    predicted_score: float
    confidence: float | None
    min_score: float
    max_score: float
    normalized_score: float
    is_valid: bool
    validation_notes: str | None

    model_config = {"from_attributes": True}
