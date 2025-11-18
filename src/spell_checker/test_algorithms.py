"""Quick test script to verify all algorithms work."""
import sys
sys.path.insert(0, '/home/mister/code/2025-2A-T09-ES11-G03/src')

from spell_checker.algorithms import (
    LevenshteinAlgorithm,
    BRSoundexAlgorithm,
    JaroWinklerAlgorithm,
    NGramAlgorithm,
    TokenSortAlgorithm
)


def test_algorithms():
    """Test all similarity algorithms."""
    # Test cases: (word1, word2)
    test_cases = [
        ("queijo", "qeijo"),      # Missing 'u'
        ("banana", "bananna"),     # Extra 'n'
        ("cidade", "cidaade"),     # Extra 'a'
        ("test", "test"),          # Exact match
        ("hello", "world"),        # No match
    ]

    algorithms = [
        ("Levenshtein", LevenshteinAlgorithm()),
        ("BR-Soundex", BRSoundexAlgorithm()),
        ("Jaro-Winkler", JaroWinklerAlgorithm()),
        ("N-gram", NGramAlgorithm()),
        ("Token Sort", TokenSortAlgorithm()),
    ]

    print("=" * 80)
    print("ALGORITHM TEST RESULTS")
    print("=" * 80)
    print()

    for word1, word2 in test_cases:
        print(f"Comparing: '{word1}' vs '{word2}'")
        print("-" * 60)

        for name, algo in algorithms:
            try:
                score = algo.calculate_similarity(word1, word2)
                print(f"  {name:15s}: {score:.4f}")
            except Exception as e:
                print(f"  {name:15s}: ERROR - {e}")

        print()

    # Test BR-Soundex codes specifically
    print("=" * 80)
    print("BR-SOUNDEX PHONETIC CODES")
    print("=" * 80)
    print()

    words = ["queijo", "qeijo", "keijo", "cidade", "sidadi", "saúde"]
    soundex = BRSoundexAlgorithm()

    for word in words:
        code = soundex.br_soundex(word)
        print(f"  {word:15s} -> {code}")

    print()
    print("=" * 80)
    print("All algorithms loaded successfully!")
    print("=" * 80)


if __name__ == "__main__":
    test_algorithms()
