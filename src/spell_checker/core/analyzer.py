"""Main analysis orchestrator for spell checking."""
from typing import List, Dict, Any, Optional, Set
from dataclasses import dataclass, field
from spell_checker.config import DEFAULT_CONFIG
from spell_checker.core.result_aggregator import ResultAggregator, SimilarityScore


@dataclass
class AnalysisResult:
    """Result of spell check analysis."""
    column: str
    original_value: str
    suggestions: List[Dict[str, Any]]
    top_confidence: float
    occurrences: int = 1


class SpellCheckAnalyzer:
    """Orchestrates spell checking analysis across multiple algorithms."""

    def __init__(self, config=None):
        """Initialize analyzer with configuration."""
        self.config = config or DEFAULT_CONFIG
        self.config.validate()
        self.algorithms = {}  # name -> algorithm instance
        self.aggregator = ResultAggregator(self.config.algorithm_weights)

    def register_algorithm(self, name: str, algorithm):
        """Register a similarity algorithm."""
        self.algorithms[name] = algorithm

    def analyze_value(self, value: str, dictionary: List[str]) -> Optional[AnalysisResult]:
        """
        Analyze a single value against a dictionary.

        Args:
            value: The word to check
            dictionary: List of reference words

        Returns:
            AnalysisResult with suggestions, or None if no issues found
        """
        if not value or len(value) < self.config.min_word_length:
            return None

        # If value is already in dictionary (exact match), skip
        if value.lower() in [d.lower() for d in dictionary]:
            return None

        # Collect scores from all algorithms
        scores_by_algorithm = {}

        for algo_name, algorithm in self.algorithms.items():
            # Find similar words using this algorithm
            similar_words = algorithm.find_similar_words(
                value,
                dictionary,
                top_k=self.config.max_suggestions
            )

            # Convert to SimilarityScore objects
            scores = [
                SimilarityScore(
                    algorithm=algo_name,
                    score=score,
                    word=word
                )
                for word, score in similar_words
            ]

            scores_by_algorithm[algo_name] = scores

        # Aggregate results
        suggestions = self.aggregator.aggregate_scores(scores_by_algorithm)

        # Filter by confidence threshold
        suggestions = [
            s for s in suggestions
            if s['confidence'] >= self.config.min_confidence
        ]

        if not suggestions:
            return None

        # Create result
        result = AnalysisResult(
            column="",  # Will be set by caller
            original_value=value,
            suggestions=suggestions[:self.config.max_suggestions],
            top_confidence=suggestions[0]['confidence'] if suggestions else 0.0
        )

        return result

    def analyze_column(self, column_name: str, values: List[str],
                      dictionary: Optional[List[str]] = None) -> List[AnalysisResult]:
        """
        Analyze all unique values in a column.

        Args:
            column_name: Name of the column
            values: List of values from the column
            dictionary: Optional reference dictionary

        Returns:
            List of AnalysisResults for suspicious values
        """
        # Count occurrences
        value_counts = {}
        for v in values:
            if v and str(v).strip():
                clean_v = str(v).strip()
                value_counts[clean_v] = value_counts.get(clean_v, 0) + 1

        # Smart auto-detect mode without dictionary
        if dictionary is None:
            # Instead of using all values as dictionary, find potential typos
            # by comparing each value against ALL other values
            results = []

            unique_values = list(value_counts.keys())

            for value in unique_values:
                # Compare against all OTHER values (not itself)
                other_values = [v for v in unique_values if v.lower() != value.lower()]

                if not other_values:
                    continue

                # Find similar values
                result = self.analyze_value(value, other_values)

                if result and result.suggestions:
                    # Check if this might be a typo of a more common value
                    top_suggestion = result.suggestions[0]['word']

                    # If the suggestion appears more frequently, this is likely a typo
                    # OR if confidence is very high, show it anyway
                    suggestion_count = value_counts.get(top_suggestion, 0)
                    current_count = value_counts[value]

                    # Show if: suggestion is more common OR confidence is high (>80%)
                    if suggestion_count > current_count or result.top_confidence >= 0.8:
                        result.column = column_name
                        result.occurrences = current_count
                        results.append(result)

            # Sort by confidence (descending)
            results.sort(key=lambda r: r.top_confidence, reverse=True)
            return results

        # Dictionary mode: validate against provided reference
        results = []
        for value, count in value_counts.items():
            result = self.analyze_value(value, dictionary)
            if result:
                result.column = column_name
                result.occurrences = count
                results.append(result)

        # Sort by confidence (descending)
        results.sort(key=lambda r: r.top_confidence, reverse=True)

        return results
