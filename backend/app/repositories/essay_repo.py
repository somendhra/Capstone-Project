"""
Essay repository for database access.
"""

from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.essay import Essay
from app.repositories.base import BaseRepository


class EssayRepository(BaseRepository[Essay]):
    """Repository for Essay operations."""

    def __init__(self, session: AsyncSession):
        super().__init__(Essay, session)

    async def get_by_user(
        self, user_id: str, skip: int = 0, limit: int = 50
    ) -> Sequence[Essay]:
        """Get all essays for a specific user."""
        result = await self.session.execute(
            select(Essay)
            .where(Essay.user_id == user_id)
            .order_by(Essay.created_at.desc())
            .offset(skip)
            .limit(limit)
        )
        return result.scalars().all()

    async def get_all_for_review(
        self, skip: int = 0, limit: int = 50
    ) -> Sequence[Essay]:
        """Get all essays for teacher review (most recent first)."""
        result = await self.session.execute(
            select(Essay)
            .order_by(Essay.created_at.desc())
            .offset(skip)
            .limit(limit)
        )
        return result.scalars().all()
