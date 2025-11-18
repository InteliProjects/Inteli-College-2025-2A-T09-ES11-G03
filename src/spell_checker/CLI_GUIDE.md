# Spell Checker CLI Guide

Interactive command-line tool for detecting and correcting misspelled words in Excel/CSV files.

## Quick Start

```bash
# Interactive mode (recommended for first-time use)
python -m spell_checker analyze data.xlsx

# Non-interactive mode for automation
python -m spell_checker analyze data.xlsx --no-interactive --output report.json
```

## Installation

The spell checker requires pandas and openpyxl:

```bash
pip install pandas openpyxl xlrd
```

## Usage

### Interactive Mode

Interactive mode allows you to review each suspicious value and choose how to handle it.

```bash
python -m spell_checker analyze products.xlsx
```

**Interactive Flow:**

1. Tool analyzes the file and finds suspicious values
2. For each suspicious value, you'll see:
   - The suspicious value and how many times it appears
   - Top suggestions with confidence scores
   - Algorithm breakdown showing how each algorithm scored
3. Choose an action:
   - **1-5**: Accept one of the suggestions
   - **s**: Skip (keep the original value)
   - **i**: Ignore (mark as correct, won't show again)
   - **e**: Edit manually (type a custom correction)
   - **q**: Quit interactive mode

**Example Interactive Session:**

```
================================================================================
  SPELL CHECKER - Interactive Analysis
================================================================================

Found 2 suspicious value(s) to review.


[1/2] Column: produto
Suspicious value: 'qeijo' (2 occurrence(s))
Top confidence: 90.0%

Suggestions:
  1. 'queijo' (confidence: 90.0%)
     [lev:0.83, br_:1.00, jar:0.95, ngr:0.77, tok:0.91]
  2. 'feijão' (confidence: 67.9%)
     [lev:0.67, jar:0.82, ngr:0.46, tok:0.73]

Actions:
  1 - Replace with 'queijo'
  2 - Replace with 'feijão'
  s - Skip (keep original)
  i - Ignore (mark as correct)
  e - Edit manually
  q - Quit interactive mode

Your choice: 1
✓ Will replace 'qeijo' with 'queijo'
```

### Non-Interactive Mode

For automation and scripting:

```bash
# Generate JSON report
python -m spell_checker analyze data.xlsx --no-interactive --output report.json

# Generate text report
python -m spell_checker analyze data.xlsx --no-interactive --format text --output report.txt
```

### Column-Specific Analysis

Analyze only specific columns:

```bash
python -m spell_checker analyze data.xlsx --columns cidade,produto,categoria
```

### Custom Dictionary

Use a custom dictionary of correct values:

```bash
# JSON array
echo '["queijo", "manteiga", "leite"]' > dictionary.json
python -m spell_checker analyze data.xlsx --dictionary dictionary.json

# Text file (one word per line)
cat > dictionary.txt << EOF
queijo
manteiga
leite
EOF
python -m spell_checker analyze data.xlsx --dictionary dictionary.txt
```

### Confidence Threshold

Adjust the minimum confidence threshold (0.0-1.0):

```bash
# Only show suggestions with 80%+ confidence
python -m spell_checker analyze data.xlsx --threshold 0.8

# More lenient (60% confidence)
python -m spell_checker analyze data.xlsx --threshold 0.6
```

### Save Corrections

Save the corrections mapping for later use:

```bash
python -m spell_checker analyze data.xlsx --corrections-output corrections.json
```

This creates a JSON file like:
```json
{
  "qeijo": "queijo",
  "mantega": "manteiga"
}
```

## Command Reference

### analyze

Analyze an Excel or CSV file for misspelled words.

```bash
python -m spell_checker analyze INPUT_FILE [OPTIONS]
```

**Arguments:**
- `INPUT_FILE` - Path to Excel (.xlsx, .xls) or CSV file

**Options:**
- `--columns COLUMNS` - Comma-separated list of column names to analyze (default: all)
- `--dictionary FILE` - Path to reference dictionary file (JSON or TXT)
- `--threshold FLOAT` - Minimum confidence threshold 0.0-1.0 (default: 0.6)
- `--output FILE` - Output file path (default: stdout)
- `--format FORMAT` - Output format: json, csv, or text (default: text)
- `--no-interactive` - Disable interactive mode
- `--corrections-output FILE` - Save corrections mapping to JSON file

## Output Formats

### JSON

```json
[
  {
    "column": "produto",
    "original_value": "qeijo",
    "suggestions": [
      {
        "word": "queijo",
        "confidence": 0.90,
        "scores": {
          "levenshtein": 0.83,
          "br_soundex": 1.00,
          "jaro_winkler": 0.95,
          "ngram": 0.77,
          "token_sort": 0.91
        }
      }
    ],
    "top_confidence": 0.90,
    "occurrences": 2
  }
]
```

### Text (Human-Readable)

```
======================================================================
SPELL CHECK ANALYSIS REPORT
======================================================================

Column: produto
Suspicious value: 'qeijo'

Suggestions:
  1. 'queijo' (confidence: 90.00%)
     [levenshtein: 0.83, br_soundex: 1.00, jaro_winkler: 0.95, ngram: 0.77, token_sort: 0.91]

----------------------------------------------------------------------
```

## Algorithm Details

The tool uses 5 different algorithms with weighted scoring:

| Algorithm | Weight | Best For |
|-----------|--------|----------|
| Levenshtein Distance | 25% | Character-level changes (insertions/deletions) |
| BR-Soundex | 25% | Phonetic matching (queijo ≈ qeijo) |
| Jaro-Winkler | 20% | Typos and transpositions |
| N-gram Similarity | 15% | Missing or extra characters |
| Token Sort | 15% | Multi-word phrases |

**Algorithm Abbreviations in Output:**
- `lev` = Levenshtein
- `br_` = BR-Soundex
- `jar` = Jaro-Winkler
- `ngr` = N-gram
- `tok` = Token Sort

## Tips & Best Practices

1. **Start with interactive mode** to understand what the tool finds
2. **Use custom dictionaries** for domain-specific vocabularies
3. **Adjust threshold** based on data quality:
   - Clean data: Use 0.7-0.8
   - Noisy data: Use 0.6 or lower
4. **Analyze specific columns** instead of all columns for large files
5. **Save corrections mapping** to reuse or audit later
6. **Use non-interactive mode** for CI/CD pipelines

## Examples

### Basic Analysis

```bash
# Analyze all columns interactively
python -m spell_checker analyze sales_data.xlsx
```

### Production Use Case

```bash
# Automated quality check with report
python -m spell_checker analyze input.xlsx \
  --no-interactive \
  --columns produto,cidade,categoria \
  --threshold 0.75 \
  --output quality_report.json \
  --format json
```

### With Custom Dictionary

```bash
# Use company-specific product catalog
python -m spell_checker analyze orders.xlsx \
  --columns produto \
  --dictionary product_catalog.json \
  --threshold 0.8
```

## Limitations

- Minimum word length: 3 characters (configurable in code)
- Works best with Portuguese and English text
- BR-Soundex is optimized for Brazilian Portuguese
- Very short words may have lower accuracy

## Troubleshooting

**"No suspicious values found"**
- Lower the threshold: `--threshold 0.5`
- Check if you're using the right columns
- Ensure the file has actual typos

**"Column not found"**
- Check column names with: `pandas.read_excel('file.xlsx').columns`
- Column names are case-sensitive

**"ModuleNotFoundError: pandas"**
- Install dependencies: `pip install pandas openpyxl xlrd`
