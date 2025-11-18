"""Levenshtein distance algorithm."""
from spell_checker.algorithms.base_algorithm import BaseSimilarityAlgorithm


class LevenshteinAlgorithm(BaseSimilarityAlgorithm):
    """Levenshtein edit distance algorithm."""

    def calculate_similarity(self, word1: str, word2: str) -> float:
        """Calculate normalized Levenshtein similarity."""
        if not word1 or not word2:
            return 0.0

        if word1 == word2:
            return 1.0

        distance = self.levenshtein_distance(word1, word2)
        max_len = max(len(word1), len(word2))

        # Normalize to 0-1 range: similarity = 1 - (distance / max_length)
        return 1.0 - (distance / max_len)

    @staticmethod
    def levenshtein_distance(s1: str, s2: str) -> int:
        """
        Calculate Levenshtein distance between two strings.

        Args:
            s1: First string
            s2: Second string

        Returns:
            Edit distance (number of operations)
        """
        if len(s1) < len(s2):
            return LevenshteinAlgorithm.levenshtein_distance(s2, s1)

        if len(s2) == 0:
            return len(s1)

        # Use space-optimized version with two rows
        previous_row = range(len(s2) + 1)

        for i, c1 in enumerate(s1):
            current_row = [i + 1]
            for j, c2 in enumerate(s2):
                # Cost of insertions, deletions, or substitutions
                insertions = previous_row[j + 1] + 1
                deletions = current_row[j] + 1
                substitutions = previous_row[j] + (c1 != c2)
                current_row.append(min(insertions, deletions, substitutions))
            previous_row = current_row

        return previous_row[-1]
