"""
Feedback generator - creates O4 dimension-specific actionable feedback.

For each dimension, generates:
  Assessment → Issue → Explanation → Actionable Recommendation

Feedback is:
  - Understandable
  - Specific
  - Actionable
  - Non-judgmental
  - Dimension-specific
"""

import logging
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class FeedbackEntry:
    """A single feedback entry for a dimension."""
    dimension_name: str
    category: str  # "strength" | "improvement" | "action"
    issue: str
    explanation: str
    recommendation: str
    priority: int  # 0 = highest priority


# ============================================================
# PROTOTYPE FEEDBACK TEMPLATES
# These templates are used with the prototype scorer.
# They will be replaced/refined when trained on real data.
# ============================================================

FEEDBACK_TEMPLATES = {
    "coherence": {
        "high": {
            "issue": "Strong organizational structure",
            "explanation": (
                "Your essay demonstrates clear logical flow between ideas. "
                "Paragraphs are well-connected and the reader can follow "
                "your argument easily."
            ),
            "recommendation": (
                "Continue using clear topic sentences and transition words. "
                "Consider experimenting with more complex organizational "
                "patterns to further strengthen your writing."
            ),
        },
        "mid": {
            "issue": "Organization could be strengthened",
            "explanation": (
                "While your essay has a basic structure, some transitions "
                "between ideas are abrupt or unclear. The reader may need "
                "to re-read certain sections to follow your reasoning."
            ),
            "recommendation": (
                "Try using transition phrases like 'furthermore', 'in contrast', "
                "or 'as a result' to connect your ideas. Ensure each paragraph "
                "has a clear main point that supports your thesis."
            ),
        },
        "low": {
            "issue": "Essay organization needs development",
            "explanation": (
                "The essay's ideas are presented without a clear logical "
                "order. The reader may struggle to understand how different "
                "points relate to each other."
            ),
            "recommendation": (
                "Before writing, create a brief outline with your main points "
                "in order. Start each paragraph with a topic sentence that "
                "introduces the paragraph's main idea. End each paragraph by "
                "connecting it to the next."
            ),
        },
    },
    "vocabulary": {
        "high": {
            "issue": "Rich and varied vocabulary",
            "explanation": (
                "Your writing uses a diverse range of words effectively, "
                "choosing precise terms that communicate your meaning clearly."
            ),
            "recommendation": (
                "Continue building your vocabulary through reading. "
                "Consider using more domain-specific terminology when "
                "writing about specialized topics."
            ),
        },
        "mid": {
            "issue": "Vocabulary range is adequate but could expand",
            "explanation": (
                "Your writing uses common vocabulary correctly, but tends to "
                "repeat certain words. More variety would strengthen the writing."
            ),
            "recommendation": (
                "When revising, identify repeated words and look for synonyms. "
                "Keep a vocabulary journal while reading to build your word bank. "
                "Practice using new words in context."
            ),
        },
        "low": {
            "issue": "Limited vocabulary range",
            "explanation": (
                "The essay relies on a small set of basic words, which may "
                "make it difficult to express complex ideas precisely."
            ),
            "recommendation": (
                "Start with reading texts at your level and noting new words. "
                "Try to use at least 2-3 new words in each essay. "
                "Use a thesaurus to find alternatives for your most-used words."
            ),
        },
    },
    "grammar": {
        "high": {
            "issue": "Strong grammatical control",
            "explanation": (
                "Your writing demonstrates accurate use of grammar with "
                "a variety of sentence structures."
            ),
            "recommendation": (
                "Challenge yourself with more complex sentence structures "
                "such as relative clauses, conditionals, and varied "
                "subordination patterns."
            ),
        },
        "mid": {
            "issue": "Some grammatical areas need attention",
            "explanation": (
                "Your writing is generally understandable, but contains "
                "recurring grammatical errors that may distract the reader."
            ),
            "recommendation": (
                "Review your common error patterns. Focus on one grammar "
                "area at a time (e.g., subject-verb agreement, tense "
                "consistency). Read your essay aloud to catch errors."
            ),
        },
        "low": {
            "issue": "Grammatical accuracy needs significant improvement",
            "explanation": (
                "Frequent grammatical errors make parts of the essay "
                "difficult to understand."
            ),
            "recommendation": (
                "Focus on mastering basic sentence patterns first. "
                "Write shorter, simpler sentences and gradually increase "
                "complexity. Consider working through grammar exercises "
                "focused on your specific error types."
            ),
        },
    },
    "argumentation": {
        "high": {
            "issue": "Well-developed arguments with supporting evidence",
            "explanation": (
                "Your essay presents clear claims backed by relevant "
                "evidence and reasoning. Counterarguments are acknowledged."
            ),
            "recommendation": (
                "Consider strengthening your arguments further by "
                "incorporating more specific examples, data, or expert "
                "opinions to support your claims."
            ),
        },
        "mid": {
            "issue": "Arguments present but need stronger support",
            "explanation": (
                "Your essay makes claims, but some lack sufficient "
                "evidence or detailed explanation to be fully convincing."
            ),
            "recommendation": (
                "For each main claim, ask yourself: 'What evidence supports "
                "this?' and 'Why should the reader believe this?' Add "
                "specific examples, facts, or reasoning for each point."
            ),
        },
        "low": {
            "issue": "Argumentation needs substantial development",
            "explanation": (
                "The essay makes statements without supporting them with "
                "evidence or reasoning. The reader is left wondering 'why?' "
                "or 'how do you know?'"
            ),
            "recommendation": (
                "Start by writing one clear claim, then write 2-3 sentences "
                "explaining WHY you believe it, using specific examples. "
                "Practice the 'claim → evidence → explanation' pattern."
            ),
        },
    },
}


class FeedbackGenerator:
    """
    Generates dimension-specific, actionable feedback based on
    assessment scores.

    Feedback follows the O4 pattern:
      Assessment → Issue → Explanation → Actionable Recommendation
    """

    def generate(
        self, dimension_name: str, score: float, min_score: float, max_score: float
    ) -> list[FeedbackEntry]:
        """
        Generate feedback entries for a single dimension.

        Args:
            dimension_name: Name of the writing dimension.
            score: The predicted score.
            min_score: Minimum possible score.
            max_score: Maximum possible score.

        Returns:
            List of FeedbackEntry items (strengths, improvements, actions).
        """
        # Determine level (high/mid/low) based on score range
        score_range = max_score - min_score
        if score_range == 0:
            level = "mid"
        else:
            normalized = (score - min_score) / score_range
            if normalized >= 0.7:
                level = "high"
            elif normalized >= 0.4:
                level = "mid"
            else:
                level = "low"

        # Get template for this dimension
        templates = FEEDBACK_TEMPLATES.get(dimension_name, {})
        template = templates.get(level)

        if not template:
            # Fallback for unknown dimensions
            return [FeedbackEntry(
                dimension_name=dimension_name,
                category="improvement",
                issue=f"Assessment of {dimension_name}",
                explanation=f"Your score for {dimension_name} is {score:.1f} out of {max_score:.1f}.",
                recommendation="Review the assessment details for specific guidance.",
                priority=1,
            )]

        entries = []

        if level == "high":
            entries.append(FeedbackEntry(
                dimension_name=dimension_name,
                category="strength",
                issue=template["issue"],
                explanation=template["explanation"],
                recommendation=template["recommendation"],
                priority=2,
            ))
        elif level == "mid":
            entries.append(FeedbackEntry(
                dimension_name=dimension_name,
                category="improvement",
                issue=template["issue"],
                explanation=template["explanation"],
                recommendation=template["recommendation"],
                priority=1,
            ))
        else:
            entries.append(FeedbackEntry(
                dimension_name=dimension_name,
                category="improvement",
                issue=template["issue"],
                explanation=template["explanation"],
                recommendation=template["recommendation"],
                priority=0,  # Highest priority
            ))

        return entries
