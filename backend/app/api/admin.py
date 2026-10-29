"""
Admin API routes - system management, experiments, fairness.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.permissions import require_admin
from app.database.session import get_db
from app.schemas.experiment import ExperimentResponse, ExperimentListItem
from app.schemas.fairness import FairnessReportResponse
from app.schemas.system import SystemStatusResponse, HealthResponse, SystemEventResponse
from app.services.experiment_service import ExperimentService
from app.services.fairness_service import FairnessService
from app.services.user_service import UserService
from app.repositories.assessment_repo import AssessmentRepository
from app.repositories.essay_repo import EssayRepository

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/system/status", response_model=SystemStatusResponse)
async def get_system_status(
    payload: dict = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
):
    """Get system status overview."""
    user_svc = UserService(db)
    essay_repo = EssayRepository(db)
    assessment_repo = AssessmentRepository(db)

    return SystemStatusResponse(
        health=HealthResponse(),
        total_users=await user_svc.get_total_users(),
        total_essays=await essay_repo.count(),
        total_assessments=await assessment_repo.count(),
        recent_events=[],
        dataset_status="NOT PROVIDED",
        model_status="NOT YET TRAINED",
    )


@router.get("/experiments", response_model=list[ExperimentListItem])
async def list_experiments(
    limit: int = 20,
    payload: dict = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
):
    """List recent experiments."""
    service = ExperimentService(db)
    return await service.list_experiments(limit)


@router.get("/experiments/{experiment_id}", response_model=ExperimentResponse)
async def get_experiment(
    experiment_id: str,
    payload: dict = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
):
    """Get experiment details."""
    service = ExperimentService(db)
    return await service.get_experiment(experiment_id)


@router.get("/fairness", response_model=FairnessReportResponse)
async def get_fairness_report(
    evaluation_run_id: str | None = None,
    payload: dict = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
):
    """Get fairness analysis report."""
    service = FairnessService(db)
    return await service.get_fairness_report(evaluation_run_id)
