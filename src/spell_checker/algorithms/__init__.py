"""Similarity algorithms for spell checking."""
from spell_checker.algorithms.base_algorithm import BaseSimilarityAlgorithm
from spell_checker.algorithms.levenshtein import LevenshteinAlgorithm
from spell_checker.algorithms.br_soundex import BRSoundexAlgorithm
from spell_checker.algorithms.jaro_winkler import JaroWinklerAlgorithm
from spell_checker.algorithms.ngram_similarity import NGramAlgorithm
from spell_checker.algorithms.token_sort import TokenSortAlgorithm

__all__ = [
    'BaseSimilarityAlgorithm',
    'LevenshteinAlgorithm',
    'BRSoundexAlgorithm',
    'JaroWinklerAlgorithm',
    'NGramAlgorithm',
    'TokenSortAlgorithm',
]
