"""Aggregates results from multiple similarity algorithms."""
from typing import List, Dict, Any
from dataclasses import dataclass


@dataclass
class SimilarityScore:
    """Score from a single algorithm."""
    algorithm: str
    score: float
    word: str


class ResultAggregator:
    """Aggregates and ranks results from multiple algorithms."""

    def __init__(self, weights: Dict[str, float]):
        """
        Initialize aggregator.

        Args:
            weights: Dictionary of algorithm name -> weight
        """
        self.weights = weights

    def aggregate_scores(self, scores_by_algorithm: Dict[str, List[SimilarityScore]]) -> List[Dict[str, Any]]:
        """
        Aggregate scores from multiple algorithms.

        Args:
            scores_by_algorithm: Dict of algorithm_name -> list of scores

        Returns:
            List of aggregated suggestions sorted by confidence
        """
        # Group scores by word
        word_scores = {}

        for algorithm_name, scores in scores_by_algorithm.items():
            weight = self.weights.get(algorithm_name, 0)

            for score in scores:
                if score.word not in word_scores:
                    word_scores[score.word] = {
                        "word": score.word,
                        "scores": {},
                        "weighted_sum": 0.0,
                        "total_weight": 0.0
                    }

                word_scores[score.word]["scores"][algorithm_name] = score.score
                word_scores[score.word]["weighted_sum"] += score.score * weight
                word_scores[score.word]["total_weight"] += weight

        # Calculate final confidence for each word
        suggestions = []
        for word, data in word_scores.items():
            confidence = data["weighted_sum"] / data["total_weight"] if data["total_weight"] > 0 else 0

            suggestions.append({
                "word": word,
                "confidence": confidence,
                "scores": data["scores"]
            })

        # Sort by confidence (descending)
        suggestions.sort(key=lambda x: x["confidence"], reverse=True)

        return suggestions
