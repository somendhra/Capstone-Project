"""
Teacher API routes - essay review and comparison.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.permissions import require_teacher
from app.database.session import get_db
from app.schemas.essay import EssayResponse, EssayListItem
from app.schemas.assessment import AssessmentResponse
from app.services.essay_service import EssayService
from app.services.assessment_service import AssessmentService

router = APIRouter(prefix="/teacher", tags=["Teacher"])


@router.get("/essays", response_model=list[EssayListItem])
async def list_all_essays(
    skip: int = 0,
    limit: int = 50,
    payload: dict = Depends(require_teacher),
    db: AsyncSession = Depends(get_db),
):
    """List all essays for teacher review."""
    service = EssayService(db)
    return await service.get_all_essays(skip, limit)


@router.get("/essays/{essay_id}", response_model=EssayResponse)
async def review_essay(
    essay_id: str,
    payload: dict = Depends(require_teacher),
    db: AsyncSession = Depends(get_db),
):
    """Review a specific essay (no ownership check for teachers)."""
    service = EssayService(db)
    return await service.get_essay(essay_id)


@router.get("/essays/{essay_id}/assessments", response_model=list[AssessmentResponse])
async def get_essay_assessments(
    essay_id: str,
    payload: dict = Depends(require_teacher),
    db: AsyncSession = Depends(get_db),
):
    """Get all assessments for a specific essay."""
    service = AssessmentService(db)
    from app.repositories.assessment_repo import AssessmentRepository
    repo = AssessmentRepository(db)
    assessments = await repo.get_by_essay(essay_id)
    return [AssessmentResponse.model_validate(a) for a in assessments]
