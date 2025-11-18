"""Jaro-Winkler similarity algorithm."""
from spell_checker.algorithms.base_algorithm import BaseSimilarityAlgorithm


class JaroWinklerAlgorithm(BaseSimilarityAlgorithm):
    """
    Jaro-Winkler similarity algorithm.

    Good for detecting typos and transpositions.
    Gives more weight to strings that match from the beginning.
    """

    def __init__(self, prefix_weight: float = 0.1):
        """
        Initialize Jaro-Winkler algorithm.

        Args:
            prefix_weight: Weight for common prefix (typically 0.1)
        """
        super().__init__()
        self.prefix_weight = prefix_weight

    def calculate_similarity(self, word1: str, word2: str) -> float:
        """Calculate Jaro-Winkler similarity."""
        if not word1 or not word2:
            return 0.0

        if word1 == word2:
            return 1.0

        # Calculate Jaro similarity
        jaro = self.jaro_similarity(word1, word2)

        # Find common prefix length (up to 4 chars)
        prefix_len = 0
        for i in range(min(len(word1), len(word2), 4)):
            if word1[i] == word2[i]:
                prefix_len += 1
            else:
                break

        # Apply Winkler modification
        jaro_winkler = jaro + (prefix_len * self.prefix_weight * (1 - jaro))

        return jaro_winkler

    @staticmethod
    def jaro_similarity(s1: str, s2: str) -> float:
        """
        Calculate Jaro similarity.

        Args:
            s1: First string
            s2: Second string

        Returns:
            Jaro similarity score (0-1)
        """
        if not s1 or not s2:
            return 0.0

        if s1 == s2:
            return 1.0

        len1, len2 = len(s1), len(s2)

        # Maximum distance for matching characters
        match_distance = max(len1, len2) // 2 - 1
        if match_distance < 0:
            match_distance = 0

        s1_matches = [False] * len1
        s2_matches = [False] * len2

        matches = 0
        transpositions = 0

        # Find matches
        for i in range(len1):
            start = max(0, i - match_distance)
            end = min(i + match_distance + 1, len2)

            for j in range(start, end):
                if s2_matches[j] or s1[i] != s2[j]:
                    continue
                s1_matches[i] = True
                s2_matches[j] = True
                matches += 1
                break

        if matches == 0:
            return 0.0

        # Find transpositions
        k = 0
        for i in range(len1):
            if not s1_matches[i]:
                continue
            while not s2_matches[k]:
                k += 1
            if s1[i] != s2[k]:
                transpositions += 1
            k += 1

        # Calculate Jaro similarity
        jaro = (matches / len1 + matches / len2 + (matches - transpositions / 2) / matches) / 3.0

        return jaro
