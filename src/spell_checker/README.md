# Spell Checker PoC

Word proximity analysis tool for Excel data validation.

## Overview

This module provides fuzzy string matching and spell checking capabilities to identify and correct misspelled words in Excel sheets before ETL processing.

## Architecture

```
spell_checker/
├── cli.py                          # CLI entry point
├── config.py                       # Configuration settings
├── core/                           # Core analysis components
│   ├── analyzer.py                 # Main orchestrator
│   ├── dictionary_manager.py      # Dictionary management
│   └── result_aggregator.py       # Result aggregation
├── algorithms/                     # Similarity algorithms
│   ├── base_algorithm.py          # Base class
│   ├── levenshtein.py             # Edit distance
│   ├── br_soundex.py              # Brazilian Portuguese phonetic
│   ├── jaro_winkler.py            # Typo detection
│   ├── ngram_similarity.py        # Character n-gram overlap
│   └── token_sort.py              # Token-based fuzzy matching
└── io/                            # I/O handlers
    ├── excel_reader.py            # Read Excel/CSV files
    └── reporter.py                # Generate reports
```

## Usage

### Basic Analysis
```bash
python -m spell_checker analyze input.xlsx
```

### Advanced Options
```bash
# Analyze specific columns
python -m spell_checker analyze input.xlsx --columns cidade,nome,produto

# Use custom dictionary
python -m spell_checker analyze input.xlsx --dictionary reference.json

# Set confidence threshold
python -m spell_checker analyze input.xlsx --threshold 0.7

# Output to JSON
python -m spell_checker analyze input.xlsx --output report.json --format json
```

## Algorithms

The tool uses 5 similarity algorithms, each weighted differently:

1. **Levenshtein Distance (25%)** - Edit distance for character-level changes
2. **BR-Soundex (25%)** - Phonetic matching for Portuguese ("queijo" ≈ "qeijo")
3. **Jaro-Winkler (20%)** - Detects typos and transpositions
4. **N-gram Similarity (15%)** - Character overlap analysis
5. **Token Sort (15%)** - Order-insensitive fuzzy matching

## Output Example

```json
{
  "column": "cidade",
  "original_value": "qeijo",
  "suggestions": [
    {
      "word": "queijo",
      "confidence": 0.89,
      "scores": {
        "levenshtein": 0.83,
        "br_soundex": 1.0,
        "jaro_winkler": 0.87,
        "ngram": 0.91,
        "token_sort": 0.85
      }
    }
  ],
  "top_confidence": 0.89
}
```

## Development Status

- [x] Directory structure created
- [x] Base classes and framework
- [x] Algorithm implementations (all 5)
- [x] Interactive CLI interface
- [x] Non-interactive mode
- [x] Dictionary management
- [x] Result aggregation
- [ ] Comprehensive tests
- [ ] Apply corrections to generate corrected files

## Dependencies

- pandas
- openpyxl (Excel support)
- xlrd (legacy Excel support)

## Installation

### Option 1: Nix Flake (Recommended for NixOS)

```bash
cd src/spell_checker

# Enter development environment (includes Python, pandas, uv, and all system libs)
nix develop

# Run immediately
cd ..
python spell_checker/demo_cli.py
python -m spell_checker analyze spell_checker/sample_data.csv
```

See [NIX_SETUP.md](NIX_SETUP.md) for complete Nix documentation.

### Option 2: Using uv

```bash
# Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install spell_checker
cd src/spell_checker
bash install.sh

# Run
./run analyze sample_data.csv
```
