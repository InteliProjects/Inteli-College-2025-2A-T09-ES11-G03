"""Base class for similarity algorithms."""
from abc import ABC, abstractmethod
from typing import List, Tuple


class BaseSimilarityAlgorithm(ABC):
    """Abstract base class for similarity algorithms."""

    def __init__(self):
        """Initialize algorithm."""
        self.name = self.__class__.__name__

    @abstractmethod
    def calculate_similarity(self, word1: str, word2: str) -> float:
        """
        Calculate similarity between two words.

        Args:
            word1: First word
            word2: Second word

        Returns:
            Similarity score between 0.0 (no match) and 1.0 (perfect match)
        """
        pass

    def find_similar_words(self, word: str, dictionary: List[str],
                          top_k: int = 5) -> List[Tuple[str, float]]:
        """
        Find most similar words from dictionary.

        Args:
            word: Word to match
            dictionary: List of reference words
            top_k: Number of top matches to return

        Returns:
            List of (word, score) tuples sorted by score descending
        """
        scores = []

        for dict_word in dictionary:
            if dict_word.lower() == word.lower():
                # Skip exact matches
                continue

            score = self.calculate_similarity(word.lower(), dict_word.lower())
            scores.append((dict_word, score))

        # Sort by score descending and return top k
        scores.sort(key=lambda x: x[1], reverse=True)
        return scores[:top_k]
