"""
Feedback API routes.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.permissions import get_current_user_payload
from app.database.session import get_db
from app.schemas.feedback import AssessmentFeedbackResponse
from app.services.feedback_service import FeedbackService

router = APIRouter(prefix="/feedback", tags=["Feedback"])


@router.get("/assessment/{assessment_id}", response_model=AssessmentFeedbackResponse)
async def get_assessment_feedback(
    assessment_id: str,
    payload: dict = Depends(get_current_user_payload),
    db: AsyncSession = Depends(get_db),
):
    """Get organized feedback for an assessment."""
    service = FeedbackService(db)
    return await service.get_feedback(assessment_id)
