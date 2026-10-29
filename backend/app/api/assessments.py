"""
Assessments API routes.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.permissions import get_current_user_payload, require_learner
from app.database.session import get_db
from app.schemas.assessment import AssessmentCreateRequest, AssessmentResponse
from app.services.assessment_service import AssessmentService

router = APIRouter(prefix="/assessments", tags=["Assessments"])


@router.post("/", response_model=AssessmentResponse, status_code=201)
async def create_assessment(
    request: AssessmentCreateRequest,
    payload: dict = Depends(require_learner),
    db: AsyncSession = Depends(get_db),
):
    """Trigger assessment for an essay."""
    service = AssessmentService(db)
    return await service.assess_essay(request.essay_id, payload["sub"])


@router.get("/{assessment_id}", response_model=AssessmentResponse)
async def get_assessment(
    assessment_id: str,
    payload: dict = Depends(get_current_user_payload),
    db: AsyncSession = Depends(get_db),
):
    """Get assessment with dimension scores and feedback."""
    service = AssessmentService(db)
    return await service.get_assessment(assessment_id, payload["sub"])


@router.get("/", response_model=list[AssessmentResponse])
async def list_assessments(
    skip: int = 0,
    limit: int = 50,
    payload: dict = Depends(get_current_user_payload),
    db: AsyncSession = Depends(get_db),
):
    """List current user's assessments."""
    service = AssessmentService(db)
    return await service.get_user_assessments(payload["sub"], skip, limit)
