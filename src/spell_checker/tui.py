"""Interactive TUI for spell checker using Rich."""
import sys
from pathlib import Path
from typing import Optional, List, Dict

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.layout import Layout
from rich.live import Live
from rich import box
from rich.text import Text

from spell_checker.config import SpellCheckerConfig
from spell_checker.core.analyzer import SpellCheckAnalyzer, AnalysisResult
from spell_checker.core.dictionary_manager import DictionaryManager
from spell_checker.io.excel_reader import ExcelReader
from spell_checker.algorithms import (
    LevenshteinAlgorithm,
    BRSoundexAlgorithm,
    JaroWinklerAlgorithm,
    NGramAlgorithm,
    TokenSortAlgorithm
)


class SpellCheckerTUI:
    """Interactive TUI for spell checking."""

    def __init__(self):
        """Initialize TUI."""
        self.console = Console()
        self.reader = ExcelReader()
        self.dict_manager = DictionaryManager()
        self.analyzer = None

    def show_header(self):
        """Display application header."""
        self.console.clear()
        header = Panel(
            "[bold cyan]✨ Spell Checker - Static Analyzer ✨[/bold cyan]\n"
            "[dim]Word proximity analysis for Excel data validation[/dim]",
            box=box.DOUBLE,
            border_style="cyan"
        )
        self.console.print(header)
        self.console.print()

    def get_file_path(self) -> Optional[str]:
        """Prompt user for file path."""
        self.console.print("[bold]Step 1:[/bold] Select input file", style="green")
        self.console.print()

        while True:
            file_path = Prompt.ask(
                "[cyan]Enter path to Excel/CSV file[/cyan]",
                default="spell_checker/sample_data.csv"
            )

            if file_path.lower() == 'q':
                return None

            path = Path(file_path)
            if path.exists():
                return str(path)
            else:
                self.console.print(f"[red]✗[/red] File not found: {file_path}")
                retry = Confirm.ask("Try again?", default=True)
                if not retry:
                    return None

    def display_file_info(self, df, file_path: str):
        """Display file information."""
        self.console.print()
        info_table = Table(title="File Information", box=box.ROUNDED)
        info_table.add_column("Property", style="cyan")
        info_table.add_column("Value", style="yellow")

        info_table.add_row("File", file_path)
        info_table.add_row("Rows", str(len(df)))
        info_table.add_row("Columns", str(len(df.columns)))

        self.console.print(info_table)
        self.console.print()

    def select_columns(self, columns: List[str]) -> Optional[List[str]]:
        """Interactive column selection."""
        self.console.print("[bold]Step 2:[/bold] Select columns to analyze", style="green")
        self.console.print()

        # Display columns
        col_table = Table(title="Available Columns", box=box.SIMPLE)
        col_table.add_column("#", style="dim")
        col_table.add_column("Column Name", style="cyan")

        for i, col in enumerate(columns, 1):
            col_table.add_row(str(i), col)

        self.console.print(col_table)
        self.console.print()

        choice = Prompt.ask(
            "[cyan]Select columns[/cyan] (comma-separated numbers, 'all', or 'q' to quit)",
            default="all"
        )

        if choice.lower() == 'q':
            return None

        if choice.lower() == 'all':
            return columns

        try:
            indices = [int(x.strip()) - 1 for x in choice.split(',')]
            selected = [columns[i] for i in indices if 0 <= i < len(columns)]
            return selected if selected else columns
        except:
            self.console.print("[yellow]Invalid selection, using all columns[/yellow]")
            return columns

    def get_dictionary(self, columns: List[str]) -> Optional[Dict[str, List[str]]]:
        """Get reference dictionary for columns."""
        self.console.print("[bold]Step 3:[/bold] Configure reference dictionary (optional)", style="green")
        self.console.print()

        self.console.print("[cyan]How it works:[/cyan]")
        self.console.print("[green]  Without dictionary:[/green] Compares values against each other")
        self.console.print("[dim]    - Finds similar words (e.g., 'queijo' vs 'qeijo')[/dim]")
        self.console.print("[dim]    - Flags less common variants as potential typos[/dim]")
        self.console.print()
        self.console.print("[green]  With dictionary:[/green] Validates against known-correct values")
        self.console.print("[dim]    - More accurate for domain-specific terms[/dim]")
        self.console.print("[dim]    - Required if ALL values might be wrong[/dim]")
        self.console.print()

        use_dict = Confirm.ask(
            "[cyan]Do you have a reference dictionary file?[/cyan]",
            default=False
        )

        if not use_dict:
            self.console.print("[green]✓[/green] Using smart auto-detection mode")
            self.console.print()
            return None

        dict_file = Prompt.ask(
            "[cyan]Enter path to dictionary file (JSON or TXT)[/cyan]",
            default=""
        )

        if not dict_file or not Path(dict_file).exists():
            self.console.print("[yellow]File not found, using auto-detection[/yellow]")
            return None

        words = list(self.dict_manager.load_from_file(dict_file))
        self.console.print(f"[green]✓[/green] Loaded {len(words)} reference words")
        self.console.print()

        return {col: words for col in columns}

    def configure_settings(self) -> SpellCheckerConfig:
        """Configure analysis settings."""
        self.console.print("[bold]Step 4:[/bold] Configure settings", style="green")
        self.console.print()

        threshold = Prompt.ask(
            "[cyan]Minimum confidence threshold[/cyan] (0.0-1.0)",
            default="0.5"
        )

        try:
            threshold = float(threshold)
            threshold = max(0.0, min(1.0, threshold))
        except:
            threshold = 0.5

        config = SpellCheckerConfig(min_confidence=threshold)
        self.console.print(f"[green]✓[/green] Confidence threshold set to {threshold:.1%}")
        self.console.print(f"[dim]Lower = more suggestions | Higher = only high-confidence matches[/dim]")
        self.console.print()

        return config

    def initialize_analyzer(self, config: SpellCheckerConfig):
        """Initialize analyzer with algorithms."""
        self.analyzer = SpellCheckAnalyzer(config)

        # Register algorithms
        self.analyzer.register_algorithm("levenshtein", LevenshteinAlgorithm())
        self.analyzer.register_algorithm("br_soundex", BRSoundexAlgorithm())
        self.analyzer.register_algorithm("jaro_winkler", JaroWinklerAlgorithm())
        self.analyzer.register_algorithm("ngram", NGramAlgorithm())
        self.analyzer.register_algorithm("token_sort", TokenSortAlgorithm())

    def analyze_columns(self, df, columns: List[str], column_dicts: Optional[Dict[str, List[str]]] = None) -> List[AnalysisResult]:
        """Analyze selected columns with progress indicator."""
        all_results = []

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=self.console
        ) as progress:
            task = progress.add_task("[cyan]Analyzing columns...", total=len(columns))

            for column in columns:
                progress.update(task, description=f"[cyan]Analyzing: {column}")

                values = self.reader.get_column_values(df, column)
                dictionary = column_dicts.get(column) if column_dicts else None
                results = self.analyzer.analyze_column(column, values, dictionary=dictionary)
                all_results.extend(results)

                progress.advance(task)

        return all_results

    def display_results_summary(self, results: List[AnalysisResult]):
        """Display summary of analysis results."""
        self.console.print()
        self.console.print("[bold]Analysis Results[/bold]", style="green")
        self.console.print()

        if not results:
            self.console.print(Panel(
                "[green]✓ No suspicious values found![/green]\n"
                "[dim]All values passed validation checks[/dim]",
                box=box.ROUNDED
            ))
            return

        summary_table = Table(title=f"Found {len(results)} suspicious value(s)", box=box.ROUNDED)
        summary_table.add_column("#", style="dim", width=4)
        summary_table.add_column("Column", style="cyan")
        summary_table.add_column("Suspicious Value", style="red")
        summary_table.add_column("Count", justify="right", style="magenta")
        summary_table.add_column("Top Match", style="green")
        summary_table.add_column("Likelihood", justify="right", style="yellow")

        for i, result in enumerate(results, 1):
            top_match = result.suggestions[0]['word'] if result.suggestions else "N/A"
            likelihood = result.top_confidence if result.suggestions else 0.0

            summary_table.add_row(
                str(i),
                result.column,
                result.original_value,
                str(result.occurrences),
                top_match,
                f"{likelihood:.1%}"
            )

        self.console.print(summary_table)
        self.console.print()

    def _create_visual_diff(self, original: str, corrected: str) -> str:
        """Create a visual character-by-character diff."""
        diff_parts = []
        max_len = max(len(original), len(corrected))

        for i in range(max_len):
            orig_char = original[i] if i < len(original) else ""
            corr_char = corrected[i] if i < len(corrected) else ""

            if orig_char == corr_char:
                diff_parts.append(f"[dim]{corr_char}[/dim]")
            elif not orig_char:
                diff_parts.append(f"[green]+{corr_char}[/green]")
            elif not corr_char:
                diff_parts.append(f"[red]-{orig_char}[/red]")
            else:
                diff_parts.append(f"[yellow]{corr_char}[/yellow]")

        return "".join(diff_parts)

    def show_algorithm_details(self, result: AnalysisResult):
        """Show detailed algorithm execution for top suggestion."""
        if not result.suggestions:
            return

        top_sugg = result.suggestions[0]

        self.console.print()
        self.console.print("[bold]Algorithm Execution Details[/bold]", style="cyan")
        self.console.print()

        algo_table = Table(title=f"Analyzing: '{result.original_value}' → '{top_sugg['word']}'", box=box.ROUNDED)
        algo_table.add_column("Algorithm", style="cyan", width=20)
        algo_table.add_column("Score", justify="right", style="yellow", width=10)
        algo_table.add_column("Weight", justify="right", style="dim", width=10)
        algo_table.add_column("Contribution", justify="right", style="green", width=12)
        algo_table.add_column("What It Measures", style="dim")

        algo_descriptions = {
            "levenshtein": "Character edits needed",
            "br_soundex": "Sounds the same in Portuguese",
            "jaro_winkler": "Typos & transpositions",
            "ngram": "Character sequence overlap",
            "token_sort": "Word order independence"
        }

        weights = self.analyzer.config.algorithm_weights
        scores = top_sugg.get('scores', {})

        for algo_name in ["levenshtein", "br_soundex", "jaro_winkler", "ngram", "token_sort"]:
            score = scores.get(algo_name, 0.0)
            weight = weights.get(algo_name, 0.0)
            contribution = score * weight
            desc = algo_descriptions.get(algo_name, "")

            if score >= 0.9:
                score_str = f"[bold green]{score:.3f}[/bold green]"
            elif score >= 0.7:
                score_str = f"[yellow]{score:.3f}[/yellow]"
            else:
                score_str = f"[dim]{score:.3f}[/dim]"

            algo_table.add_row(
                algo_name.replace("_", " ").title(),
                score_str,
                f"{weight:.0%}",
                f"+{contribution:.4f}",
                desc
            )

        self.console.print(algo_table)
        self.console.print()
        self.console.print(
            f"[bold]Final Likelihood:[/bold] [green]{top_sugg['confidence']:.1%}[/green] "
            f"[dim](weighted average of all algorithms)[/dim]"
        )

    def review_result(self, result: AnalysisResult, index: int, total: int):
        """Display detailed analysis of a single result."""
        self.console.clear()
        self.show_header()

        detail_panel = Panel(
            f"[bold cyan]Column:[/bold cyan] {result.column}\n"
            f"[bold red]Suspicious Value:[/bold red] '{result.original_value}'\n"
            f"[dim]Found {result.occurrences} time(s) in the dataset[/dim]",
            title=f"[bold]Analysis Detail [{index}/{total}][/bold]",
            box=box.DOUBLE,
            border_style="yellow"
        )
        self.console.print(detail_panel)
        self.console.print()

        self.show_algorithm_details(result)

        if result.suggestions:
            self.console.print()
            sugg_table = Table(title="Likely Corrections (Ranked by Confidence)", box=box.ROUNDED)
            sugg_table.add_column("Rank", style="dim", width=6)
            sugg_table.add_column("Suggested Word", style="cyan", width=20)
            sugg_table.add_column("Likelihood", justify="right", style="green", width=12)
            sugg_table.add_column("Visual Diff", style="yellow")

            for i, sugg in enumerate(result.suggestions[:5], 1):
                diff = self._create_visual_diff(result.original_value, sugg['word'])
                conf = sugg['confidence']

                if conf >= 0.9:
                    likelihood_str = f"[bold green]{conf:.1%}[/bold green]"
                    rank_str = f"[bold green]#{i}[/bold green]"
                elif conf >= 0.7:
                    likelihood_str = f"[yellow]{conf:.1%}[/yellow]"
                    rank_str = f"[yellow]#{i}[/yellow]"
                else:
                    likelihood_str = f"[dim]{conf:.1%}[/dim]"
                    rank_str = f"[dim]#{i}[/dim]"

                sugg_table.add_row(
                    rank_str,
                    sugg['word'],
                    likelihood_str,
                    diff
                )

            self.console.print(sugg_table)

        self.console.print()
        input("[dim]Press Enter to continue...[/dim]")

    def review_results_interactive(self, results: List[AnalysisResult]):
        """Review all results interactively."""
        if not results:
            return

        self.console.print()
        if not Confirm.ask("[cyan]View detailed analysis for each finding?[/cyan]", default=True):
            return

        for i, result in enumerate(results, 1):
            self.review_result(result, i, len(results))

    def display_final_summary(self, results: List[AnalysisResult]):
        """Display final analysis summary."""
        self.console.clear()
        self.show_header()

        summary_panel = Panel(
            f"[bold green]✓ Static Analysis Complete[/bold green]\n\n"
            f"[cyan]Total suspicious values found:[/cyan] {len(results)}\n"
            f"[dim]This is a read-only analysis - no files were modified[/dim]",
            title="[bold]Summary[/bold]",
            box=box.DOUBLE,
            border_style="green"
        )
        self.console.print(summary_panel)
        self.console.print()

        if results:
            self.console.print("[yellow]Recommendations:[/yellow]")
            self.console.print("  1. Review each finding in detail")
            self.console.print("  2. Verify if suggested corrections are appropriate")
            self.console.print("  3. Update source data if corrections are needed")
            self.console.print("  4. Re-run analysis to verify fixes")
            self.console.print()

    def run(self):
        """Run the interactive TUI."""
        try:
            self.show_header()

            file_path = self.get_file_path()
            if not file_path:
                self.console.print("[yellow]Cancelled[/yellow]")
                return

            with self.console.status("[cyan]Loading file...", spinner="dots"):
                df = self.reader.read_file(file_path)

            self.console.print(f"[green]✓[/green] Loaded {len(df)} rows")
            self.display_file_info(df, file_path)

            columns = self.select_columns(self.reader.get_all_columns(df))
            if not columns:
                self.console.print("[yellow]Cancelled[/yellow]")
                return

            self.console.print(f"[green]✓[/green] Selected {len(columns)} column(s)")
            self.console.print()

            column_dicts = self.get_dictionary(columns)
            config = self.configure_settings()
            self.initialize_analyzer(config)

            self.console.print("[bold]Step 5:[/bold] Running analysis", style="green")
            results = self.analyze_columns(df, columns, column_dicts)

            self.display_results_summary(results)

            if results:
                self.review_results_interactive(results)

            self.display_final_summary(results)

        except KeyboardInterrupt:
            self.console.print("\n[yellow]Cancelled by user[/yellow]")
        except Exception as e:
            self.console.print(f"\n[red]Error: {e}[/red]")
            import traceback
            traceback.print_exc()


def main():
    """Main entry point for TUI."""
    tui = SpellCheckerTUI()
    tui.run()


if __name__ == "__main__":
    main()
