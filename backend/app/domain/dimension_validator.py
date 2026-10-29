"""
Dimension validator - validates per-dimension predictions.

Implements checks for:
- Score range validation
- Confidence thresholds
- NT-3: Dimension collapse detection (all dimensions correlating > 0.95)
"""

import logging
from dataclasses import dataclass

logger = logging.getLogger(__name__)

# NT-3 threshold: if all dimension scores are within this range of each other,
# they may have collapsed into a single signal.
COLLAPSE_THRESHOLD = 0.05  # 5% of score range


@dataclass
class ValidationResult:
    """Result of validating dimension scores."""
    is_valid: bool
    warnings: list[str]
    errors: list[str]


class DimensionValidator:
    """
    Validates per-dimension predictions.
    Checks range validity, confidence, and dimension collapse (NT-3).
    """

    def validate_scores(
        self, scores: list[dict], min_score: float = 1.0, max_score: float = 6.0
    ) -> ValidationResult:
        """
        Validate a set of dimension scores.

        Args:
            scores: List of dicts with 'dimension_name', 'score', 'confidence'.
            min_score: Minimum valid score.
            max_score: Maximum valid score.

        Returns:
            ValidationResult with is_valid, warnings, and errors.
        """
        warnings = []
        errors = []

        if not scores:
            errors.append("No dimension scores provided")
            return ValidationResult(is_valid=False, warnings=warnings, errors=errors)

        # Check individual score validity
        for s in scores:
            name = s.get("dimension_name", "unknown")
            score = s.get("score", 0)

            if score < min_score or score > max_score:
                errors.append(
                    f"Score for '{name}' out of range: {score} "
                    f"(expected {min_score}-{max_score})"
                )

            confidence = s.get("confidence")
            if confidence is not None and confidence < 0.2:
                warnings.append(
                    f"Low confidence for '{name}': {confidence:.2f}"
                )

        # NT-3: Check for dimension collapse
        if len(scores) > 1:
            score_values = [s.get("score", 0) for s in scores]
            score_range = max(score_values) - min(score_values)
            total_range = max_score - min_score

            if total_range > 0 and (score_range / total_range) < COLLAPSE_THRESHOLD:
                warnings.append(
                    f"NT-3 WARNING: Possible dimension collapse detected. "
                    f"All {len(scores)} dimension scores are within "
                    f"{score_range:.2f} of each other (threshold: "
                    f"{COLLAPSE_THRESHOLD * total_range:.2f}). "
                    f"The multidimensional assessment may be producing "
                    f"effectively identical scores."
                )

        is_valid = len(errors) == 0
        return ValidationResult(is_valid=is_valid, warnings=warnings, errors=errors)
