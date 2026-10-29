"""
Fairness schemas for O3 bias analysis reports.
"""

from pydantic import BaseModel


class GroupFairnessResponse(BaseModel):
    """Fairness metrics for one group within one dimension."""
    dimension_name: str
    group_attribute: str
    group_value: str
    sample_count: int
    mae: float
    rmse: float
    ci_lower: float | None
    ci_upper: float | None

    model_config = {"from_attributes": True}


class FairnessReportResponse(BaseModel):
    """Complete fairness report across all dimensions and groups."""
    evaluation_run_id: str
    groups: list[GroupFairnessResponse] = []
    summary: dict = {}  # Contains aggregate fairness metrics
