"""
Experiment schemas for O2 reproducibility tracking.
"""

from datetime import datetime
from pydantic import BaseModel


class ExperimentResponse(BaseModel):
    """Experiment detail response."""
    id: str
    name: str
    description: str | None
    model_version_id: str | None
    config: dict | None
    seed: int
    status: str
    created_at: datetime

    model_config = {"from_attributes": True}


class ExperimentListItem(BaseModel):
    """Compact experiment for lists."""
    id: str
    name: str
    status: str
    seed: int
    created_at: datetime

    model_config = {"from_attributes": True}


class EvaluationRunResponse(BaseModel):
    """Evaluation run with metrics."""
    id: str
    experiment_id: str
    split: str
    metrics: dict | None
    status: str
    created_at: datetime

    model_config = {"from_attributes": True}
