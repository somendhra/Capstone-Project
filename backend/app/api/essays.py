"""
Essays API routes.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.permissions import get_current_user_payload, require_learner
from app.database.session import get_db
from app.schemas.essay import EssaySubmitRequest, EssayResponse, EssayListItem
from app.services.essay_service import EssayService

router = APIRouter(prefix="/essays", tags=["Essays"])


@router.post("/", response_model=EssayResponse, status_code=201)
async def submit_essay(
    request: EssaySubmitRequest,
    payload: dict = Depends(require_learner),
    db: AsyncSession = Depends(get_db),
):
    """Submit a new essay for assessment."""
    service = EssayService(db)
    return await service.submit_essay(request, payload["sub"])


@router.get("/{essay_id}", response_model=EssayResponse)
async def get_essay(
    essay_id: str,
    payload: dict = Depends(get_current_user_payload),
    db: AsyncSession = Depends(get_db),
):
    """Get a specific essay by ID."""
    service = EssayService(db)
    return await service.get_essay(essay_id, payload["sub"])


@router.get("/", response_model=list[EssayListItem])
async def list_essays(
    skip: int = 0,
    limit: int = 50,
    payload: dict = Depends(get_current_user_payload),
    db: AsyncSession = Depends(get_db),
):
    """List current user's essays."""
    service = EssayService(db)
    return await service.get_user_essays(payload["sub"], skip, limit)
