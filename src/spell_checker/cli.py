"""Command-line interface for spell checker."""
import argparse
import sys
import json
from pathlib import Path
from typing import Optional, List, Dict, Any

from spell_checker.config import SpellCheckerConfig
from spell_checker.core.analyzer import SpellCheckAnalyzer, AnalysisResult
from spell_checker.core.dictionary_manager import DictionaryManager
from spell_checker.io.excel_reader import ExcelReader
from spell_checker.io.reporter import Reporter
from spell_checker.algorithms import (
    LevenshteinAlgorithm,
    BRSoundexAlgorithm,
    JaroWinklerAlgorithm,
    NGramAlgorithm,
    TokenSortAlgorithm
)


class InteractiveCLI:
    """Interactive CLI for spell checking."""

    def __init__(self):
        """Initialize interactive CLI."""
        self.corrections = {}  # original -> corrected mapping
        self.ignored = set()   # values to ignore

    def display_header(self):
        """Display header."""
        print("\n" + "=" * 80)
        print("  SPELL CHECKER - Interactive Analysis")
        print("=" * 80)
        print()

    def display_result(self, result: AnalysisResult, index: int, total: int):
        """Display a single result interactively."""
        print(f"\n[{index}/{total}] Column: {result.column}")
        print(f"Suspicious value: '{result.original_value}' ({result.occurrences} occurrence(s))")
        print(f"Top confidence: {result.top_confidence:.1%}")
        print()

        if result.suggestions:
            print("Suggestions:")
            for i, sugg in enumerate(result.suggestions, 1):
                word = sugg['word']
                conf = sugg['confidence']
                print(f"  {i}. '{word}' (confidence: {conf:.1%})")

                # Show algorithm breakdown
                scores = sugg.get('scores', {})
                if scores:
                    score_parts = [f"{alg[:3]}:{score:.2f}" for alg, score in scores.items()]
                    print(f"     [{', '.join(score_parts)}]")
        print()

    def prompt_action(self, result: AnalysisResult) -> Optional[str]:
        """
        Prompt user for action.

        Returns:
            Correction value or None to skip
        """
        while True:
            print("Actions:")
            for i, sugg in enumerate(result.suggestions[:5], 1):
                print(f"  {i} - Replace with '{sugg['word']}'")
            print(f"  s - Skip (keep original)")
            print(f"  i - Ignore (mark as correct)")
            print(f"  e - Edit manually")
            print(f"  q - Quit interactive mode")

            choice = input("\nYour choice: ").strip().lower()

            if choice == 'q':
                return 'QUIT'
            elif choice == 's':
                return None
            elif choice == 'i':
                self.ignored.add(result.original_value)
                return None
            elif choice == 'e':
                new_value = input("Enter correct value: ").strip()
                return new_value if new_value else None
            elif choice.isdigit():
                idx = int(choice) - 1
                if 0 <= idx < len(result.suggestions):
                    return result.suggestions[idx]['word']
                else:
                    print(f"Invalid choice. Please select 1-{len(result.suggestions)}")
            else:
                print("Invalid choice. Please try again.")

    def run_interactive(self, results: List[AnalysisResult]) -> Dict[str, str]:
        """
        Run interactive review of results.

        Returns:
            Dictionary of corrections (original -> corrected)
        """
        self.display_header()

        if not results:
            print("✓ No suspicious values found!")
            return {}

        print(f"Found {len(results)} suspicious value(s) to review.\n")

        for i, result in enumerate(results, 1):
            self.display_result(result, i, len(results))
            correction = self.prompt_action(result)

            if correction == 'QUIT':
                print("\nQuitting interactive mode...")
                break
            elif correction:
                self.corrections[result.original_value] = correction
                print(f"✓ Will replace '{result.original_value}' with '{correction}'")

        return self.corrections

    def display_summary(self, corrections: Dict[str, str]):
        """Display summary of corrections."""
        print("\n" + "=" * 80)
        print("SUMMARY")
        print("=" * 80)
        print(f"Total corrections: {len(corrections)}")
        print(f"Total ignored: {len(self.ignored)}")
        print()

        if corrections:
            print("Corrections to apply:")
            for original, corrected in corrections.items():
                print(f"  '{original}' → '{corrected}'")
            print()


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Spell Checker PoC - Analyze Excel files for misspelled words",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Interactive mode (default)
  python -m spell_checker analyze input.xlsx

  # Non-interactive with JSON output
  python -m spell_checker analyze input.xlsx --no-interactive --output report.json

  # Analyze specific columns
  python -m spell_checker analyze input.xlsx --columns cidade,nome,produto

  # Use custom dictionary
  python -m spell_checker analyze input.xlsx --dictionary reference.json

  # Set confidence threshold
  python -m spell_checker analyze input.xlsx --threshold 0.7
        """
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Interactive command (TUI)
    interactive_parser = subparsers.add_parser(
        "interactive",
        help="Launch interactive TUI"
    )

    # Analyze command
    analyze_parser = subparsers.add_parser(
        "analyze",
        help="Analyze Excel file for misspelled words"
    )
    analyze_parser.add_argument(
        "input_file",
        type=str,
        help="Path to Excel or CSV file to analyze"
    )
    analyze_parser.add_argument(
        "--columns",
        type=str,
        help="Comma-separated list of column names to analyze (default: all)"
    )
    analyze_parser.add_argument(
        "--dictionary",
        type=str,
        help="Path to reference dictionary file (JSON or TXT)"
    )
    analyze_parser.add_argument(
        "--threshold",
        type=float,
        default=0.6,
        help="Minimum confidence threshold (0.0-1.0, default: 0.6)"
    )
    analyze_parser.add_argument(
        "--output",
        type=str,
        help="Output file path (default: stdout)"
    )
    analyze_parser.add_argument(
        "--format",
        choices=["json", "csv", "text"],
        default="text",
        help="Output format (default: text)"
    )
    analyze_parser.add_argument(
        "--no-interactive",
        action="store_true",
        help="Disable interactive mode"
    )
    analyze_parser.add_argument(
        "--corrections-output",
        type=str,
        help="Save corrections mapping to JSON file"
    )

    args = parser.parse_args()

    if not args.command:
        # Default to interactive mode if no command given
        from spell_checker.tui import main as tui_main
        tui_main()
        return 0

    if args.command == "interactive":
        from spell_checker.tui import main as tui_main
        tui_main()
        return 0

    if args.command == "analyze":
        return run_analyze(args)

    return 0


def run_analyze(args):
    """Run the analyze command."""
    try:
        # Load configuration
        config = SpellCheckerConfig(min_confidence=args.threshold)

        # Initialize components
        reader = ExcelReader()
        dict_manager = DictionaryManager()
        analyzer = SpellCheckAnalyzer(config)

        # Register algorithms
        analyzer.register_algorithm("levenshtein", LevenshteinAlgorithm())
        analyzer.register_algorithm("br_soundex", BRSoundexAlgorithm())
        analyzer.register_algorithm("jaro_winkler", JaroWinklerAlgorithm())
        analyzer.register_algorithm("ngram", NGramAlgorithm())
        analyzer.register_algorithm("token_sort", TokenSortAlgorithm())

        # Read input file
        print(f"Reading file: {args.input_file}")
        df = reader.read_file(args.input_file)
        print(f"✓ Loaded {len(df)} rows")

        # Determine columns to analyze
        if args.columns:
            columns = [c.strip() for c in args.columns.split(',')]
        else:
            columns = reader.get_all_columns(df)

        # Load dictionary if provided
        dictionary = None
        if args.dictionary:
            print(f"Loading dictionary: {args.dictionary}")
            dictionary = list(dict_manager.load_from_file(args.dictionary))
            print(f"✓ Loaded {len(dictionary)} words")

        # Analyze each column
        all_results = []
        print(f"\nAnalyzing {len(columns)} column(s)...\n")

        for column in columns:
            if column not in df.columns:
                print(f"⚠ Column '{column}' not found, skipping")
                continue

            print(f"Analyzing column: {column}")
            values = reader.get_column_values(df, column)
            print(f"  {len(values)} unique values")

            results = analyzer.analyze_column(column, values, dictionary)
            all_results.extend(results)
            print(f"  {len(results)} suspicious value(s) found")

        # Interactive or non-interactive mode
        corrections = {}
        if not args.no_interactive and all_results:
            cli = InteractiveCLI()
            corrections = cli.run_interactive(all_results)
            cli.display_summary(corrections)

            # Ask if user wants to save corrections
            if corrections:
                save = input("\nSave corrections mapping? (y/n): ").strip().lower()
                if save == 'y':
                    output_file = args.corrections_output or "corrections.json"
                    with open(output_file, 'w') as f:
                        json.dump(corrections, f, indent=2, ensure_ascii=False)
                    print(f"✓ Corrections saved to {output_file}")

        # Generate report
        if args.output or args.no_interactive:
            reporter = Reporter()
            report_data = [
                {
                    'column': r.column,
                    'original_value': r.original_value,
                    'suggestions': r.suggestions,
                    'top_confidence': r.top_confidence,
                    'occurrences': r.occurrences
                }
                for r in all_results
            ]

            report = reporter.generate_report(
                report_data,
                format=args.format,
                output_file=args.output
            )

            if not args.output:
                print(report)
            else:
                print(f"\n✓ Report saved to {args.output}")

        return 0

    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
