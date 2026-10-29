"""
Health check API route.
"""

from fastapi import APIRouter

from app.schemas.system import HealthResponse

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("/", response_model=HealthResponse)
async def health_check():
    """Basic health check endpoint."""
    return HealthResponse(
        status="healthy",
        version="0.1.0",
        database="connected",
        ml_model="NOT YET TRAINED",
    )
