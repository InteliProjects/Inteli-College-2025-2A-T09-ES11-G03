"""Token sort ratio algorithm."""
from spell_checker.algorithms.base_algorithm import BaseSimilarityAlgorithm


class TokenSortAlgorithm(BaseSimilarityAlgorithm):
    """
    Token sort ratio algorithm.

    Normalizes word order and uses fuzzy matching.
    Useful for phrases or compound words.
    """

    def calculate_similarity(self, word1: str, word2: str) -> float:
        """Calculate token-sorted fuzzy similarity."""
        if not word1 or not word2:
            return 0.0

        if word1 == word2:
            return 1.0

        # Tokenize both strings
        sorted1 = self.tokenize_and_sort(word1)
        sorted2 = self.tokenize_and_sort(word2)

        # Compare sorted strings using basic ratio
        return self.ratio(sorted1, sorted2)

    @staticmethod
    def tokenize_and_sort(text: str) -> str:
        """
        Tokenize and sort a string.

        Args:
            text: Input text

        Returns:
            Space-separated sorted tokens
        """
        # Split, clean, sort
        tokens = text.lower().split()
        tokens = [t.strip() for t in tokens if t.strip()]
        return ' '.join(sorted(tokens))

    @staticmethod
    def ratio(s1: str, s2: str) -> float:
        """
        Calculate basic similarity ratio using sequence matching.

        Args:
            s1: First string
            s2: Second string

        Returns:
            Similarity ratio (0-1)
        """
        if not s1 or not s2:
            return 0.0

        if s1 == s2:
            return 1.0

        # Use difflib-like approach: 2 * matches / total_length
        from difflib import SequenceMatcher
        matcher = SequenceMatcher(None, s1, s2)
        return matcher.ratio()
