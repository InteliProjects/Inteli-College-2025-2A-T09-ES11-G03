"""Demo script showing CLI functionality without pandas dependency."""
import sys
sys.path.insert(0, '/home/mister/code/2025-2A-T09-ES11-G03/src')

from spell_checker.config import SpellCheckerConfig
from spell_checker.core.analyzer import SpellCheckAnalyzer, AnalysisResult
from spell_checker.algorithms import (
    LevenshteinAlgorithm,
    BRSoundexAlgorithm,
    JaroWinklerAlgorithm,
    NGramAlgorithm,
    TokenSortAlgorithm
)


def demo_cli():
    """Demonstrate CLI functionality."""
    print("=" * 80)
    print("SPELL CHECKER CLI - DEMONSTRATION")
    print("=" * 80)
    print()

    # Initialize analyzer
    config = SpellCheckerConfig(min_confidence=0.6)
    analyzer = SpellCheckAnalyzer(config)

    # Register algorithms
    analyzer.register_algorithm("levenshtein", LevenshteinAlgorithm())
    analyzer.register_algorithm("br_soundex", BRSoundexAlgorithm())
    analyzer.register_algorithm("jaro_winkler", JaroWinklerAlgorithm())
    analyzer.register_algorithm("ngram", NGramAlgorithm())
    analyzer.register_algorithm("token_sort", TokenSortAlgorithm())

    # Sample data (simulating a CSV column with typos)
    print("Sample Data - 'produto' column:")
    product_values = [
        "queijo", "qeijo", "queijo",  # typo: qeijo
        "manteiga", "mantega", "manteiga",  # typo: mantega
        "leite", "leite",
        "pão", "po", "pão"  # typo: po
    ]
    print(f"  Values: {product_values}")
    print(f"  Unique: {set(product_values)}")
    print()

    # Define a reference dictionary (correct product names)
    print("Reference Dictionary (correct values):")
    reference_dict = ["queijo", "manteiga", "leite", "pão", "arroz", "feijão"]
    print(f"  {reference_dict}")
    print()

    # Analyze column with dictionary
    print("Analyzing column against reference dictionary...")
    results = analyzer.analyze_column("produto", product_values, dictionary=reference_dict)
    print(f"✓ Found {len(results)} suspicious value(s)\n")

    # Display results
    if results:
        print("=" * 80)
        print("ANALYSIS RESULTS")
        print("=" * 80)
        print()

        for i, result in enumerate(results, 1):
            print(f"[{i}] Suspicious Value: '{result.original_value}'")
            print(f"    Column: {result.column}")
            print(f"    Occurrences: {result.occurrences}")
            print(f"    Top Confidence: {result.top_confidence:.1%}")
            print()

            if result.suggestions:
                print("    Suggestions:")
                for j, sugg in enumerate(result.suggestions[:3], 1):
                    word = sugg['word']
                    conf = sugg['confidence']
                    print(f"      {j}. '{word}' (confidence: {conf:.1%})")

                    # Show algorithm breakdown
                    scores = sugg.get('scores', {})
                    if scores:
                        score_parts = []
                        for alg, score in scores.items():
                            score_parts.append(f"{alg}: {score:.2f}")
                        print(f"         [{', '.join(score_parts)}]")
                print()

    # Demonstrate interactive flow
    print("=" * 80)
    print("INTERACTIVE MODE DEMONSTRATION")
    print("=" * 80)
    print()
    print("In interactive mode, for each suspicious value you would see:")
    print()
    print("  [1/3] Column: produto")
    print("  Suspicious value: 'qeijo' (2 occurrence(s))")
    print("  Top confidence: 85.3%")
    print()
    print("  Suggestions:")
    print("    1. 'queijo' (confidence: 85.3%)")
    print("       [lev:0.83, br_:1.00, jar:0.95, ngr:0.77, tok:0.91]")
    print()
    print("  Actions:")
    print("    1 - Replace with 'queijo'")
    print("    s - Skip (keep original)")
    print("    i - Ignore (mark as correct)")
    print("    e - Edit manually")
    print("    q - Quit interactive mode")
    print()
    print("  Your choice: _")
    print()

    print("=" * 80)
    print("CLI FEATURES")
    print("=" * 80)
    print()
    print("✓ Interactive mode for reviewing suggestions")
    print("✓ Non-interactive mode for automation")
    print("✓ Multiple output formats (JSON, CSV, text)")
    print("✓ Custom dictionaries")
    print("✓ Configurable confidence threshold")
    print("✓ Column-specific analysis")
    print("✓ Save corrections mapping")
    print("✓ Algorithm score breakdown")
    print()


if __name__ == "__main__":
    demo_cli()
