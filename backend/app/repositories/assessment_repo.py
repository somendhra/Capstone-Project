"""
Assessment repository for database access.
"""

from typing import Sequence

from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.assessment import Assessment
from app.repositories.base import BaseRepository


class AssessmentRepository(BaseRepository[Assessment]):
    """Repository for Assessment operations."""

    def __init__(self, session: AsyncSession):
        super().__init__(Assessment, session)

    async def get_with_details(self, assessment_id: str) -> Assessment | None:
        """Get assessment with dimension scores and feedback loaded."""
        result = await self.session.execute(
            select(Assessment)
            .where(Assessment.id == assessment_id)
            .options(
                selectinload(Assessment.dimension_scores),
                selectinload(Assessment.feedback_items),
            )
        )
        return result.scalar_one_or_none()

    async def get_by_user(
        self, user_id: str, skip: int = 0, limit: int = 50
    ) -> Sequence[Assessment]:
        """Get all assessments for a specific user."""
        result = await self.session.execute(
            select(Assessment)
            .where(Assessment.user_id == user_id)
            .order_by(Assessment.created_at.desc())
            .offset(skip)
            .limit(limit)
        )
        return result.scalars().all()

    async def get_by_essay(self, essay_id: str) -> Sequence[Assessment]:
        """Get all assessments for a specific essay."""
        result = await self.session.execute(
            select(Assessment)
            .where(Assessment.essay_id == essay_id)
            .options(
                selectinload(Assessment.dimension_scores),
                selectinload(Assessment.feedback_items),
            )
            .order_by(Assessment.created_at.desc())
        )
        return result.scalars().all()
