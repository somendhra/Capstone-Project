"""
FastAPI dependency injection.
Provides shared dependencies for route handlers.
"""

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.services.auth_service import AuthService
from app.services.essay_service import EssayService
from app.services.assessment_service import AssessmentService
from app.services.feedback_service import FeedbackService


async def get_auth_service(db: AsyncSession = Depends(get_db)) -> AuthService:
    """Provide AuthService instance."""
    return AuthService(db)


async def get_essay_service(db: AsyncSession = Depends(get_db)) -> EssayService:
    """Provide EssayService instance."""
    return EssayService(db)


async def get_assessment_service(db: AsyncSession = Depends(get_db)) -> AssessmentService:
    """Provide AssessmentService instance."""
    return AssessmentService(db)


async def get_feedback_service(db: AsyncSession = Depends(get_db)) -> FeedbackService:
    """Provide FeedbackService instance."""
    return FeedbackService(db)
