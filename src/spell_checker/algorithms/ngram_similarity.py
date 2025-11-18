"""N-gram similarity algorithm."""
from typing import Set
from spell_checker.algorithms.base_algorithm import BaseSimilarityAlgorithm


class NGramAlgorithm(BaseSimilarityAlgorithm):
    """
    N-gram character overlap similarity.

    Good for handling missing or extra characters.
    """

    def __init__(self, n: int = 2):
        """
        Initialize N-gram algorithm.

        Args:
            n: Size of n-grams (default: 2 for bigrams)
        """
        super().__init__()
        self.n = n

    def calculate_similarity(self, word1: str, word2: str) -> float:
        """Calculate n-gram similarity using Dice coefficient."""
        ngrams1 = self._get_ngrams(word1)
        ngrams2 = self._get_ngrams(word2)

        if not ngrams1 or not ngrams2:
            return 0.0

        # Dice coefficient: 2 * |intersection| / (|set1| + |set2|)
        intersection = ngrams1.intersection(ngrams2)
        return 2.0 * len(intersection) / (len(ngrams1) + len(ngrams2))

    def _get_ngrams(self, word: str) -> Set[str]:
        """
        Extract n-grams from a word.

        Args:
            word: Input word

        Returns:
            Set of n-grams
        """
        # Add padding to capture start/end
        padded = f"_{word}_"

        ngrams = set()
        for i in range(len(padded) - self.n + 1):
            ngrams.add(padded[i:i + self.n])

        return ngrams
