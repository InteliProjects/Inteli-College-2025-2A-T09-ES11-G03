# Quick Start Guide

## Easy Installation (NixOS - Recommended)

Using Nix flake (solves all dependency issues including libstdc++):

```bash
cd /home/mister/code/2025-2A-T09-ES11-G03/src/spell_checker

# Enter Nix development environment
nix develop

# Run interactive TUI (recommended!)
cd ..
python -m spell_checker

# Or run interactive explicitly
python -m spell_checker interactive

# Or use command-line mode
python -m spell_checker analyze spell_checker/sample_data.csv

# Or run demo (no pandas needed)
python spell_checker/demo_cli.py
```

See [NIX_SETUP.md](NIX_SETUP.md) for complete Nix documentation.

## Alternative: Using uv (requires system libs)

First, install uv if you haven't:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Then install spell_checker:
```bash
cd /home/mister/code/2025-2A-T09-ES11-G03/src/spell_checker
bash install.sh
```

Then run:
```bash
./run analyze sample_data.csv
```

**Note:** On NixOS, you may need system libraries. Use the Nix flake instead!

## Running the Demo (No Installation)

The easiest way to see the spell checker in action without installing anything:

```bash
cd /home/mister/code/2025-2A-T09-ES11-G03/src
python spell_checker/demo_cli.py
```

This demonstrates:
- All 5 algorithms working together
- How suspicious values are detected
- Confidence scoring
- Algorithm breakdown
- Sample interactive flow

## Testing Algorithms

Test each algorithm individually:

```bash
python spell_checker/test_algorithms.py
```

This shows:
- Levenshtein distance calculations
- BR-Soundex phonetic matching
- Jaro-Winkler similarity
- N-gram overlap
- Token sort fuzzy matching

## Using the CLI (requires pandas)

### Install Dependencies

```bash
pip install pandas openpyxl xlrd
```

### Interactive Mode

```bash
# Analyze the sample data
python -m spell_checker analyze spell_checker/sample_data.csv

# Or analyze your own file
python -m spell_checker analyze your_file.xlsx
```

### Non-Interactive Mode

```bash
# Generate a report
python -m spell_checker analyze spell_checker/sample_data.csv \
  --no-interactive \
  --output report.json \
  --format json
```

## Sample Data

The included `sample_data.csv` contains intentional typos:
- `qeijo` → should be `queijo`
- `mantega` → should be `manteiga`
- `po` → should be `pão` (filtered out: too short)

## Next Steps

1. **Read the CLI Guide**: See `CLI_GUIDE.md` for complete usage
2. **Create a custom dictionary**: For domain-specific vocabularies
3. **Adjust confidence threshold**: Based on your data quality
4. **Try interactive mode**: Review and approve corrections

## Common Use Cases

### Quality Check Before ETL

```bash
# Check for typos before running ETL pipeline
python -m spell_checker analyze raw_data.xlsx \
  --columns cidade,produto \
  --threshold 0.7 \
  --output quality_report.json
```

### Interactive Review

```bash
# Review and fix typos interactively
python -m spell_checker analyze data.xlsx --columns produto
# Follow the prompts to accept/reject suggestions
```

### Automated Pipeline

```bash
# Generate corrections mapping for automated fixes
python -m spell_checker analyze data.xlsx \
  --no-interactive \
  --corrections-output corrections.json
```

## File Structure

```
spell_checker/
├── cli.py                      # Interactive CLI (gh-style)
├── demo_cli.py                 # Demo without pandas
├── test_algorithms.py          # Algorithm testing
├── sample_data.csv             # Sample data with typos
├── CLI_GUIDE.md               # Complete CLI documentation
├── QUICKSTART.md              # This file
└── README.md                  # Project overview
```

## Troubleshooting

**Can't run CLI (no pandas)**:
- Run the demo instead: `python spell_checker/demo_cli.py`
- Or install pandas: `pip install pandas openpyxl`

**No suspicious values found**:
- Lower the threshold: `--threshold 0.5`
- Check your dictionary settings
- Try with sample data first

**Need help**:
- Check `CLI_GUIDE.md` for detailed documentation
- Run with `--help` flag: `python -m spell_checker analyze --help`
