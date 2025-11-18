"""Report generation for spell check results."""
from typing import List, Dict, Any
import json
import csv
from pathlib import Path


class Reporter:
    """Generate reports in various formats."""

    def generate_report(self, results: List[Dict[str, Any]],
                       format: str = "text",
                       output_file: str = None) -> str:
        """
        Generate report from analysis results.

        Args:
            results: List of analysis results
            format: Output format (text, json, csv)
            output_file: Optional output file path

        Returns:
            Report string (or writes to file)
        """
        if format == "json":
            report = self._generate_json(results)
        elif format == "csv":
            report = self._generate_csv(results)
        else:  # text
            report = self._generate_text(results)

        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(report)

        return report

    def _generate_json(self, results: List[Dict[str, Any]]) -> str:
        """Generate JSON report."""
        return json.dumps(results, indent=2, ensure_ascii=False)

    def _generate_csv(self, results: List[Dict[str, Any]]) -> str:
        """Generate CSV report."""
        # TODO: Flatten nested structure for CSV
        raise NotImplementedError()

    def _generate_text(self, results: List[Dict[str, Any]]) -> str:
        """Generate human-readable text report."""
        lines = []
        lines.append("=" * 70)
        lines.append("SPELL CHECK ANALYSIS REPORT")
        lines.append("=" * 70)
        lines.append("")

        if not results:
            lines.append("No suspicious values found.")
            return "\n".join(lines)

        for result in results:
            column = result.get('column', 'Unknown')
            original = result.get('original_value', 'Unknown')
            suggestions = result.get('suggestions', [])

            lines.append(f"Column: {column}")
            lines.append(f"Suspicious value: '{original}'")
            lines.append("")

            if suggestions:
                lines.append("Suggestions:")
                for i, sugg in enumerate(suggestions[:5], 1):
                    word = sugg.get('word', '')
                    conf = sugg.get('confidence', 0)
                    lines.append(f"  {i}. '{word}' (confidence: {conf:.2%})")

                    # Show individual algorithm scores
                    scores = sugg.get('scores', {})
                    if scores:
                        score_str = ", ".join(f"{alg}: {score:.2f}"
                                            for alg, score in scores.items())
                        lines.append(f"     [{score_str}]")
            else:
                lines.append("No suggestions found.")

            lines.append("")
            lines.append("-" * 70)
            lines.append("")

        return "\n".join(lines)
