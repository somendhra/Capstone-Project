"""
Experiment repository for database access.
"""

from typing import Sequence

from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.experiment import Experiment
from app.models.evaluation_run import EvaluationRun
from app.repositories.base import BaseRepository


class ExperimentRepository(BaseRepository[Experiment]):
    """Repository for Experiment operations."""

    def __init__(self, session: AsyncSession):
        super().__init__(Experiment, session)

    async def get_with_runs(self, experiment_id: str) -> Experiment | None:
        """Get experiment with all evaluation runs loaded."""
        result = await self.session.execute(
            select(Experiment)
            .where(Experiment.id == experiment_id)
            .options(selectinload(Experiment.evaluation_runs))
        )
        return result.scalar_one_or_none()

    async def get_recent(self, limit: int = 20) -> Sequence[Experiment]:
        """Get most recent experiments."""
        result = await self.session.execute(
            select(Experiment)
            .order_by(Experiment.created_at.desc())
            .limit(limit)
        )
        return result.scalars().all()
