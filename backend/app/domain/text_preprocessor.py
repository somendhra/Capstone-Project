"""
Text preprocessor for essay content.
Handles cleaning, normalization, and basic validation.
"""

import re
import unicodedata
import logging

logger = logging.getLogger(__name__)


class TextPreprocessor:
    """
    Preprocesses essay text for assessment.
    Operations: encoding normalization, whitespace cleanup,
    basic validation checks.
    """

    # Minimum word count for a valid essay
    MIN_WORD_COUNT = 10
    # Maximum word count
    MAX_WORD_COUNT = 10000

    def preprocess(self, text: str) -> dict:
        """
        Run the full preprocessing pipeline on essay text.

        Returns:
            dict with keys: cleaned_text, word_count, sentence_count,
                           is_valid, validation_errors
        """
        validation_errors = []

        # Step 1: Normalize unicode
        text = self._normalize_unicode(text)

        # Step 2: Clean whitespace
        text = self._clean_whitespace(text)

        # Step 3: Basic validation
        if not text or not text.strip():
            validation_errors.append("Essay text is empty")
            return {
                "cleaned_text": "",
                "word_count": 0,
                "sentence_count": 0,
                "is_valid": False,
                "validation_errors": validation_errors,
            }

        # Step 4: Compute statistics
        word_count = self._count_words(text)
        sentence_count = self._count_sentences(text)

        # Step 5: Validate constraints
        if word_count < self.MIN_WORD_COUNT:
            validation_errors.append(
                f"Essay too short: {word_count} words (minimum {self.MIN_WORD_COUNT})"
            )
        if word_count > self.MAX_WORD_COUNT:
            validation_errors.append(
                f"Essay too long: {word_count} words (maximum {self.MAX_WORD_COUNT})"
            )

        is_valid = len(validation_errors) == 0

        return {
            "cleaned_text": text,
            "word_count": word_count,
            "sentence_count": sentence_count,
            "is_valid": is_valid,
            "validation_errors": validation_errors,
        }

    def _normalize_unicode(self, text: str) -> str:
        """Normalize unicode characters to NFC form."""
        return unicodedata.normalize("NFC", text)

    def _clean_whitespace(self, text: str) -> str:
        """Normalize whitespace: collapse multiple spaces, trim."""
        # Replace tabs and multiple spaces with single space
        text = re.sub(r"[ \t]+", " ", text)
        # Normalize line breaks
        text = re.sub(r"\r\n", "\n", text)
        text = re.sub(r"\r", "\n", text)
        # Collapse multiple newlines to double
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip()

    def _count_words(self, text: str) -> int:
        """Count words in text."""
        words = text.split()
        return len(words)

    def _count_sentences(self, text: str) -> int:
        """Approximate sentence count using punctuation."""
        # Split on sentence-ending punctuation
        sentences = re.split(r"[.!?]+", text)
        # Filter empty strings
        sentences = [s.strip() for s in sentences if s.strip()]
        return max(len(sentences), 1)
