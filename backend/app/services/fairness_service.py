"""
Fairness service - O3 bias analysis reporting.
Status: Reports will be populated after dataset and model training (Phase 11).
"""

import logging

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.fairness_result import FairnessResult
from app.schemas.fairness import FairnessReportResponse, GroupFairnessResponse

logger = logging.getLogger(__name__)


class FairnessService:
    """
    Provides O3 fairness analysis reports.
    Reports are populated after model training and evaluation.
    """

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_fairness_report(
        self, evaluation_run_id: str | None = None
    ) -> FairnessReportResponse:
        """
        Get fairness report for a specific evaluation run.
        Returns empty report if no fairness analysis has been run.
        """
        query = select(FairnessResult)
        if evaluation_run_id:
            query = query.where(
                FairnessResult.evaluation_run_id == evaluation_run_id
            )
        query = query.order_by(
            FairnessResult.dimension_name,
            FairnessResult.group_value,
        )

        result = await self.session.execute(query)
        results = result.scalars().all()

        if not results:
            return FairnessReportResponse(
                evaluation_run_id=evaluation_run_id or "none",
                groups=[],
                summary={"status": "NOT YET MEASURED", "note": "Fairness analysis requires trained model and dataset"},
            )

        groups = [GroupFairnessResponse.model_validate(r) for r in results]

        return FairnessReportResponse(
            evaluation_run_id=evaluation_run_id or results[0].evaluation_run_id,
            groups=groups,
            summary={"status": "completed", "total_groups": len(groups)},
        )
