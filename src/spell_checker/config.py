"""Configuration for spell checker."""
from dataclasses import dataclass, field
from typing import Dict


@dataclass
class SpellCheckerConfig:
    """Configuration for spell checker analysis."""

    # Algorithm weights (must sum to 1.0)
    algorithm_weights: Dict[str, float] = field(default_factory=lambda: {
        "levenshtein": 0.25,
        "br_soundex": 0.25,
        "jaro_winkler": 0.20,
        "ngram": 0.15,
        "token_sort": 0.15
    })

    # Minimum confidence threshold to report a suggestion
    min_confidence: float = 0.6

    # Maximum number of suggestions per word
    max_suggestions: int = 5

    # N-gram size for n-gram similarity
    ngram_size: int = 2

    # Minimum word length to analyze (skip very short words)
    min_word_length: int = 3

    def validate(self):
        """Validate configuration."""
        total_weight = sum(self.algorithm_weights.values())
        if not (0.99 <= total_weight <= 1.01):  # Allow small floating point errors
            raise ValueError(f"Algorithm weights must sum to 1.0, got {total_weight}")

        if not 0 <= self.min_confidence <= 1:
            raise ValueError("min_confidence must be between 0 and 1")


# Default configuration
DEFAULT_CONFIG = SpellCheckerConfig()
