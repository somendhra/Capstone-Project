"""
Essay service - handles essay submission and retrieval.
"""

import logging

from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.text_preprocessor import TextPreprocessor
from app.errors.handlers import NotFoundError, AppException
from app.models.essay import Essay, EssayStatus
from app.repositories.essay_repo import EssayRepository
from app.schemas.essay import EssaySubmitRequest, EssayResponse, EssayListItem

logger = logging.getLogger(__name__)


class EssayService:
    """Handles essay submission, validation, and retrieval."""

    def __init__(self, session: AsyncSession):
        self.session = session
        self.essay_repo = EssayRepository(session)
        self.preprocessor = TextPreprocessor()

    async def submit_essay(
        self, request: EssaySubmitRequest, user_id: str
    ) -> EssayResponse:
        """
        Submit a new essay for assessment.
        Validates and preprocesses the text before storing.
        """
        # Preprocess and validate
        result = self.preprocessor.preprocess(request.content)

        if not result["is_valid"]:
            raise AppException(
                message=f"Essay validation failed: {'; '.join(result['validation_errors'])}",
                status_code=422,
            )

        # Create essay record
        essay = Essay(
            user_id=user_id,
            title=request.title,
            content=result["cleaned_text"],
            word_count=result["word_count"],
            status=EssayStatus.SUBMITTED,
        )
        essay = await self.essay_repo.create(essay)

        logger.info(
            "Essay submitted: id=%s user=%s words=%d",
            essay.id[:8], user_id[:8], essay.word_count,
        )

        return EssayResponse.model_validate(essay)

    async def get_essay(self, essay_id: str, user_id: str | None = None) -> EssayResponse:
        """
        Get a single essay by ID.
        If user_id is provided, verifies ownership.
        """
        essay = await self.essay_repo.get_by_id(essay_id)
        if essay is None:
            raise NotFoundError("Essay", essay_id)

        if user_id and essay.user_id != user_id:
            raise NotFoundError("Essay", essay_id)

        return EssayResponse.model_validate(essay)

    async def get_user_essays(
        self, user_id: str, skip: int = 0, limit: int = 50
    ) -> list[EssayListItem]:
        """Get all essays for a user."""
        essays = await self.essay_repo.get_by_user(user_id, skip, limit)
        return [EssayListItem.model_validate(e) for e in essays]

    async def get_all_essays(
        self, skip: int = 0, limit: int = 50
    ) -> list[EssayListItem]:
        """Get all essays (for teacher/admin review)."""
        essays = await self.essay_repo.get_all_for_review(skip, limit)
        return [EssayListItem.model_validate(e) for e in essays]
