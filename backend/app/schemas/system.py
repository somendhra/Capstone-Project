"""
System schemas for health checks and event logs.
"""

from datetime import datetime
from pydantic import BaseModel


class HealthResponse(BaseModel):
    """Health check response."""
    status: str = "healthy"
    version: str = "0.1.0"
    environment: str = "development"
    database: str = "connected"
    ml_model: str = "NOT YET TRAINED"


class SystemEventResponse(BaseModel):
    """System event log entry."""
    id: str
    event_type: str
    severity: str
    details: dict | None
    user_id: str | None
    created_at: datetime

    model_config = {"from_attributes": True}


class SystemStatusResponse(BaseModel):
    """System status overview for admin dashboard."""
    health: HealthResponse
    total_users: int = 0
    total_essays: int = 0
    total_assessments: int = 0
    recent_events: list[SystemEventResponse] = []
    dataset_status: str = "NOT PROVIDED"
    model_status: str = "NOT YET TRAINED"
