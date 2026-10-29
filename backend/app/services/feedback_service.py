"""
Feedback service - retrieves and organizes O4 feedback for assessments.
"""

import logging
from collections import defaultdict

from sqlalchemy.ext.asyncio import AsyncSession

from app.errors.handlers import NotFoundError
from app.repositories.assessment_repo import AssessmentRepository
from app.schemas.feedback import (
    AssessmentFeedbackResponse,
    DimensionFeedback,
    FeedbackItemResponse,
)

logger = logging.getLogger(__name__)


class FeedbackService:
    """Retrieves and organizes dimension-specific feedback."""

    def __init__(self, session: AsyncSession):
        self.session = session
        self.assessment_repo = AssessmentRepository(session)

    async def get_feedback(self, assessment_id: str) -> AssessmentFeedbackResponse:
        """
        Get organized feedback for an assessment.
        Groups feedback by dimension and category.
        """
        assessment = await self.assessment_repo.get_with_details(assessment_id)
        if assessment is None:
            raise NotFoundError("Assessment", assessment_id)

        # Group feedback items by dimension
        by_dimension: dict[str, dict[str, list]] = defaultdict(
            lambda: {"strengths": [], "improvements": [], "actions": []}
        )

        for item in assessment.feedback_items:
            response = FeedbackItemResponse.model_validate(item)
            category = item.category
            dim = item.dimension_name

            if category == "strength":
                by_dimension[dim]["strengths"].append(response)
            elif category == "action":
                by_dimension[dim]["actions"].append(response)
            else:
                by_dimension[dim]["improvements"].append(response)

        # Build dimension feedback list
        dimensions = []
        for dim_name, categories in by_dimension.items():
            dimensions.append(DimensionFeedback(
                dimension_name=dim_name,
                strengths=categories["strengths"],
                improvements=sorted(categories["improvements"], key=lambda x: x.priority),
                actions=categories["actions"],
            ))

        return AssessmentFeedbackResponse(
            assessment_id=assessment.id,
            is_prototype=assessment.is_prototype,
            dimensions=dimensions,
        )
