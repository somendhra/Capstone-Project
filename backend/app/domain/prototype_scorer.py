"""
Prototype heuristic scorer.

============================================================
⚠️  PROTOTYPE HEURISTIC — NOT A TRAINED ML MODEL  ⚠️
============================================================

This module provides rule-based approximate scores for
demonstrating the application workflow BEFORE a real ML
model is trained. All results are labelled:

    PROTOTYPE HEURISTIC RESULT

These scores must NEVER be presented as:
  - AI prediction
  - ML prediction
  - Expert score
  - Validated result

This scorer will be replaced by the actual trained model
after Phase 9 (O2 reference system) is completed with
real data.
============================================================
"""

import re
import logging
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class PrototypeDimensionScore:
    """A single prototype dimension score."""
    dimension_name: str
    score: float
    min_score: float
    max_score: float
    confidence: float  # Always low for prototype
    is_prototype: bool = True


# ============================================================
# PROTOTYPE DIMENSIONS
# These are placeholder dimensions used ONLY for demonstrating
# the workflow. Actual dimensions come from the verified dataset.
# ============================================================
PROTOTYPE_DIMENSIONS = [
    {"name": "coherence", "description": "Logical flow and organization", "min": 1.0, "max": 6.0},
    {"name": "vocabulary", "description": "Range and accuracy of word choice", "min": 1.0, "max": 6.0},
    {"name": "grammar", "description": "Grammatical accuracy and complexity", "min": 1.0, "max": 6.0},
    {"name": "argumentation", "description": "Strength of reasoning and evidence", "min": 1.0, "max": 6.0},
]


class PrototypeScorer:
    """
    Rule-based heuristic scorer for prototype demonstration.

    ⚠️ PROTOTYPE HEURISTIC RESULT — NOT A TRAINED ML MODEL.

    Scores are based on simple text statistics (sentence length,
    vocabulary diversity, etc.) and do NOT reflect actual writing
    quality assessment. They exist solely to demonstrate the
    application workflow.
    """

    def score(self, text: str) -> list[PrototypeDimensionScore]:
        """
        Generate PROTOTYPE HEURISTIC scores for an essay.

        These are NOT real assessments. They use simple text
        statistics as rough proxies.
        """
        logger.info("Generating PROTOTYPE HEURISTIC scores (not ML prediction)")

        words = text.split()
        sentences = re.split(r"[.!?]+", text)
        sentences = [s.strip() for s in sentences if s.strip()]

        word_count = len(words)
        sentence_count = max(len(sentences), 1)
        unique_words = len(set(w.lower() for w in words))
        avg_sentence_length = word_count / sentence_count

        scores = []

        for dim in PROTOTYPE_DIMENSIONS:
            if dim["name"] == "coherence":
                # Proxy: sentence count and paragraph structure
                raw = min(sentence_count / 5.0, 1.0)
            elif dim["name"] == "vocabulary":
                # Proxy: type-token ratio
                raw = unique_words / max(word_count, 1)
            elif dim["name"] == "grammar":
                # Proxy: average sentence length (moderate is better)
                if avg_sentence_length < 5:
                    raw = 0.3
                elif avg_sentence_length > 35:
                    raw = 0.4
                else:
                    raw = min(avg_sentence_length / 20.0, 1.0)
            elif dim["name"] == "argumentation":
                # Proxy: essay length as rough proxy for development
                raw = min(word_count / 500.0, 1.0)
            else:
                raw = 0.5

            # Scale to dimension range
            score_range = dim["max"] - dim["min"]
            score = dim["min"] + (raw * score_range)
            # Clamp to valid range
            score = max(dim["min"], min(dim["max"], round(score, 1)))

            scores.append(PrototypeDimensionScore(
                dimension_name=dim["name"],
                score=score,
                min_score=dim["min"],
                max_score=dim["max"],
                confidence=0.1,  # Low confidence — this is a prototype
                is_prototype=True,
            ))

        return scores
