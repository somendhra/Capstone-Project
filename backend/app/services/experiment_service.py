"""
Experiment service - O2 experiment tracking and retrieval.
"""

import logging

from sqlalchemy.ext.asyncio import AsyncSession

from app.errors.handlers import NotFoundError
from app.repositories.experiment_repo import ExperimentRepository
from app.schemas.experiment import ExperimentResponse, ExperimentListItem

logger = logging.getLogger(__name__)


class ExperimentService:
    """Manages O2 experiment tracking."""

    def __init__(self, session: AsyncSession):
        self.session = session
        self.experiment_repo = ExperimentRepository(session)

    async def get_experiment(self, experiment_id: str) -> ExperimentResponse:
        """Get experiment details."""
        exp = await self.experiment_repo.get_with_runs(experiment_id)
        if exp is None:
            raise NotFoundError("Experiment", experiment_id)
        return ExperimentResponse.model_validate(exp)

    async def list_experiments(self, limit: int = 20) -> list[ExperimentListItem]:
        """List recent experiments."""
        exps = await self.experiment_repo.get_recent(limit)
        return [ExperimentListItem.model_validate(e) for e in exps]
