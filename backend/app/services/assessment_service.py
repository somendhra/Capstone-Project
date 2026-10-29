"""
Assessment service - orchestrates the essay assessment pipeline.

Pipeline:
  Essay → Preprocess → Score (prototype or ML) → Validate → Feedback → Store
"""

import logging
import time

from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.dimension_validator import DimensionValidator
from app.domain.feedback_generator import FeedbackGenerator
from app.domain.prototype_scorer import PrototypeScorer
from app.errors.handlers import NotFoundError, AssessmentError
from app.models.assessment import Assessment, AssessmentStatus
from app.models.dimension_score import DimensionScore
from app.models.essay import Essay, EssayStatus
from app.models.feedback import FeedbackItem
from app.repositories.assessment_repo import AssessmentRepository
from app.repositories.essay_repo import EssayRepository
from app.schemas.assessment import AssessmentResponse

logger = logging.getLogger(__name__)


class AssessmentService:
    """
    Orchestrates the complete assessment pipeline.
    Currently uses the prototype heuristic scorer.
    Will switch to the trained ML model after Phase 9.
    """

    def __init__(self, session: AsyncSession):
        self.session = session
        self.essay_repo = EssayRepository(session)
        self.assessment_repo = AssessmentRepository(session)
        self.scorer = PrototypeScorer()
        self.validator = DimensionValidator()
        self.feedback_gen = FeedbackGenerator()

    async def assess_essay(self, essay_id: str, user_id: str) -> AssessmentResponse:
        """
        Run the full assessment pipeline on an essay.

        Steps:
        1. Retrieve essay
        2. Create assessment record (PROCESSING)
        3. Generate dimension scores (prototype or ML)
        4. Validate scores (range, collapse detection)
        5. Generate feedback per dimension
        6. Store everything
        7. Return complete assessment
        """
        start_time = time.time()

        # Step 1: Retrieve essay
        essay = await self.essay_repo.get_by_id(essay_id)
        if essay is None:
            raise NotFoundError("Essay", essay_id)

        # Step 2: Create assessment record
        assessment = Assessment(
            essay_id=essay.id,
            user_id=user_id,
            status=AssessmentStatus.PROCESSING,
            is_prototype=True,  # Currently using prototype scorer
        )
        assessment = await self.assessment_repo.create(assessment)

        try:
            # Step 3: Generate scores
            # ⚠️ PROTOTYPE HEURISTIC RESULT — not ML prediction
            proto_scores = self.scorer.score(essay.content)

            # Step 4: Validate scores
            score_dicts = [
                {
                    "dimension_name": s.dimension_name,
                    "score": s.score,
                    "confidence": s.confidence,
                }
                for s in proto_scores
            ]
            validation = self.validator.validate_scores(score_dicts)

            if validation.warnings:
                for w in validation.warnings:
                    logger.warning("Assessment %s: %s", assessment.id[:8], w)

            # Step 5: Create dimension score records
            dimension_scores = []
            for ps in proto_scores:
                ds = DimensionScore(
                    assessment_id=assessment.id,
                    dimension_name=ps.dimension_name,
                    predicted_score=ps.score,
                    confidence=ps.confidence,
                    min_score=ps.min_score,
                    max_score=ps.max_score,
                    is_valid=validation.is_valid,
                    validation_notes="; ".join(validation.warnings) if validation.warnings else None,
                )
                self.session.add(ds)
                dimension_scores.append(ds)

            # Step 6: Generate feedback for each dimension
            feedback_items = []
            for ps in proto_scores:
                entries = self.feedback_gen.generate(
                    dimension_name=ps.dimension_name,
                    score=ps.score,
                    min_score=ps.min_score,
                    max_score=ps.max_score,
                )
                for entry in entries:
                    fi = FeedbackItem(
                        assessment_id=assessment.id,
                        dimension_name=entry.dimension_name,
                        category=entry.category,
                        issue=entry.issue,
                        explanation=entry.explanation,
                        recommendation=entry.recommendation,
                        priority=entry.priority,
                    )
                    self.session.add(fi)
                    feedback_items.append(fi)

            # Step 7: Update assessment status
            latency_ms = (time.time() - start_time) * 1000
            assessment.status = AssessmentStatus.COMPLETED
            assessment.latency_ms = latency_ms

            # Update essay status
            essay.status = EssayStatus.ASSESSED

            await self.session.flush()

            logger.info(
                "Assessment completed: id=%s essay=%s latency=%.0fms prototype=%s",
                assessment.id[:8], essay.id[:8], latency_ms, assessment.is_prototype,
            )

            # Refresh to load relationships
            await self.session.refresh(assessment)

            return AssessmentResponse.model_validate(assessment)

        except Exception as e:
            # Mark assessment as failed
            assessment.status = AssessmentStatus.FAILED
            assessment.error_message = str(e)[:1000]
            await self.session.flush()
            logger.error("Assessment failed: %s - %s", assessment.id[:8], str(e))
            raise AssessmentError(f"Assessment failed: {str(e)}")

    async def get_assessment(
        self, assessment_id: str, user_id: str | None = None
    ) -> AssessmentResponse:
        """Get assessment with all dimension scores and feedback."""
        assessment = await self.assessment_repo.get_with_details(assessment_id)
        if assessment is None:
            raise NotFoundError("Assessment", assessment_id)

        if user_id and assessment.user_id != user_id:
            raise NotFoundError("Assessment", assessment_id)

        return AssessmentResponse.model_validate(assessment)

    async def get_user_assessments(
        self, user_id: str, skip: int = 0, limit: int = 50
    ) -> list[AssessmentResponse]:
        """Get all assessments for a user."""
        assessments = await self.assessment_repo.get_by_user(user_id, skip, limit)
        return [AssessmentResponse.model_validate(a) for a in assessments]
