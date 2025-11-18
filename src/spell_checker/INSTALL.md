# Installation Guide

## Prerequisites

Install **uv** (fast Python package manager):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Or visit: https://github.com/astral-sh/uv

## Quick Install (Recommended)

```bash
# From anywhere
cd /home/mister/code/2025-2A-T09-ES11-G03/src/spell_checker

# Install in development mode using uv
bash install.sh
```

This will:
1. Create a clean virtual environment with uv
2. Install all dependencies (blazing fast with uv!)
3. Install spell_checker in editable mode
4. Create a launcher script

Then use:
```bash
./run analyze sample_data.csv
```

## Manual Installation with uv

### Option 1: Using uv (recommended)

```bash
cd /home/mister/code/2025-2A-T09-ES11-G03/src/spell_checker

# Create venv
uv venv .venv

# Install dependencies
uv pip install -r requirements.txt

# Install spell_checker in development mode
uv pip install -e .

# Test it
cd ..
.venv/bin/python -m spell_checker analyze spell_checker/sample_data.csv
```

### Option 2: Using uv with project sync

```bash
cd /home/mister/code/2025-2A-T09-ES11-G03/src/spell_checker

# Sync everything in one command
uv sync

# Or if you have pyproject.toml
uv pip install -e .
```

### Option 3: Global install with uv

```bash
cd /home/mister/code/2025-2A-T09-ES11-G03/src/spell_checker

# Install globally
uv pip install --user -r requirements.txt
uv pip install --user -e .

# Then run from anywhere
spell-checker analyze /path/to/file.xlsx
```

### Option 4: Legacy pip method (slower)

```bash
cd /home/mister/code/2025-2A-T09-ES11-G03/src/spell_checker

# Create venv
python3 -m venv .venv

# Activate (in bash)
bash
source .venv/bin/activate

# Install
pip install -r requirements.txt
pip install -e .
```

## For Nushell Users

Since you're using Nushell, here's the easiest approach:

```bash
cd /home/mister/code/2025-2A-T09-ES11-G03/src/spell_checker

# Install uv first (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Run the install script which handles everything
bash install.sh

# Then use the launcher (works directly from Nushell!)
./run analyze sample_data.csv
```

The launcher script automatically uses the venv without needing activation!

### Alternative: Direct uv commands in Nushell

```bash
# Works directly in Nushell!
uv venv .venv
uv pip install -r requirements.txt
uv pip install -e .

# Then use
./.venv/bin/python -m spell_checker analyze sample_data.csv
```

## Test Without Installing

If you just want to test without installing pandas:

```bash
cd /home/mister/code/2025-2A-T09-ES11-G03/src

# Run demo (no dependencies)
python spell_checker/demo_cli.py

# Test algorithms
python spell_checker/test_algorithms.py
```

## Troubleshooting

### "Unable to import required dependencies: numpy"

This usually means numpy is corrupted. Fix with uv:
```bash
# Remove old venv
rm -rf .venv

# Fresh install with uv
uv venv .venv
uv pip install -r requirements.txt
uv pip install -e .
```

uv is much less likely to have these issues since it handles dependencies better!

### "No module named spell_checker"

Make sure you're running from the correct directory:
```bash
cd /home/mister/code/2025-2A-T09-ES11-G03/src
python -m spell_checker analyze ...
```

### Nushell activation issues

Don't use `source .venv/bin/activate` in Nushell. Instead:
- Use the `run` launcher script (recommended)
- Or call venv Python directly: `./.venv/bin/python -m spell_checker ...`
- uv works great with Nushell without activation!

## Verify Installation

```bash
# Should show spell_checker is installed
uv pip list | grep spell

# Or with venv python
./.venv/bin/python -m spell_checker --help

# Or if using launcher
./run --help
```

## Why uv?

- **10-100x faster** than pip
- **Better dependency resolution**
- **Smaller venv footprint**
- **Works great with Nushell**
- **No activation needed for most operations**
