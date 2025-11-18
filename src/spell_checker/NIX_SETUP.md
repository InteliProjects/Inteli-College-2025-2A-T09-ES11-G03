# Nix Flake Setup for Spell Checker

This project includes a Nix flake that provides all dependencies including Python, pandas, openpyxl, xlrd, and uv.

## Quick Start

### Using Nix Flake

```bash
cd /home/mister/code/2025-2A-T09-ES11-G03/src/spell_checker

# Enter the development shell
nix develop

# Now everything is available!
python demo_cli.py
python test_algorithms.py
```

### Using direnv (Recommended for Nushell)

If you have direnv installed:

```bash
cd /home/mister/code/2025-2A-T09-ES11-G03/src/spell_checker

# Allow direnv (one time)
direnv allow

# Now the environment loads automatically when you cd into this directory!
```

## What's Included

The Nix flake provides:

- ✅ **Python 3.13** with all dependencies
- ✅ **pandas, openpyxl, xlrd** pre-installed
- ✅ **uv** package manager
- ✅ **System libraries** (libstdc++, zlib, etc.) - fixes numpy issues
- ✅ **Git** for version control

## Usage

### Option 1: Direct Python (No venv needed)

```bash
nix develop

# Run demo
cd /home/mister/code/2025-2A-T09-ES11-G03/src
python spell_checker/demo_cli.py

# Test algorithms
python spell_checker/test_algorithms.py

# Run CLI
python -m spell_checker analyze spell_checker/sample_data.csv
```

### Option 2: With uv venv (Isolated environment)

```bash
nix develop

# Create venv with uv
uv venv .venv

# Install in dev mode
uv pip install -e .

# Use it
./.venv/bin/python -m spell_checker analyze sample_data.csv
```

### Option 3: Run directly with nix run

```bash
# From anywhere
nix run /home/mister/code/2025-2A-T09-ES11-G03/src/spell_checker -- analyze sample_data.csv
```

## No More Issues!

The Nix flake solves:
- ❌ `libstdc++.so.6: cannot open shared object file`
- ❌ numpy import errors
- ❌ Missing system dependencies
- ❌ uv not found

Everything is reproducible and isolated! 🎉

## Integration with Nushell

The Nix development shell works perfectly with Nushell:

```nushell
# Enter the environment
nix develop

# Or with direnv, it happens automatically
cd /home/mister/code/2025-2A-T09-ES11-G03/src/spell_checker
# Environment loads automatically if direnv is configured

# Run commands
python demo_cli.py
```

## CI/CD Integration

You can use this in CI:

```yaml
# Example GitHub Actions
- name: Setup with Nix
  uses: cachix/install-nix-action@v22

- name: Run tests
  run: nix develop -c python test_algorithms.py
```

## Flake Commands

```bash
# Enter development shell
nix develop

# Run the app
nix run . -- analyze file.xlsx

# Build the package
nix build

# Show flake info
nix flake show

# Update dependencies
nix flake update
```

## Troubleshooting

### "experimental feature 'nix-command' not enabled"

Add to `~/.config/nix/nix.conf`:
```
experimental-features = nix-command flakes
```

### Environment not loading

```bash
# Reload shell
nix develop --refresh

# Or with direnv
direnv reload
```

## Why Nix?

- 🔒 **Reproducible** - Same environment everywhere
- 🚀 **Fast** - Binary cache, no compilation
- 🧹 **Clean** - No system pollution
- 📦 **Complete** - All deps including system libs
- 🔄 **Shareable** - Works on any NixOS/Linux/Mac
