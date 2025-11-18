#!/usr/bin/env bash
# Installation script for spell_checker using uv

set -e

echo "=========================================="
echo "Spell Checker - Installation Script (uv)"
echo "=========================================="
echo ""

# Get script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Check if uv is installed
if ! command -v uv &> /dev/null; then
    echo "Error: uv not found"
    echo ""
    echo "Install uv first:"
    echo "  curl -LsSf https://astral.sh/uv/install.sh | sh"
    echo ""
    echo "Or visit: https://github.com/astral-sh/uv"
    exit 1
fi

echo "uv found: $(uv --version)"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "Error: python3 not found"
    exit 1
fi

echo "Python found: $(python3 --version)"
echo ""

# Remove old venv
if [ -d ".venv" ]; then
    echo "Removing old .venv..."
    rm -rf .venv
fi

# Create venv with uv
echo "Creating virtual environment with uv..."
uv venv .venv
echo "✓ Virtual environment created"
echo ""

# Install dependencies with uv
echo "Installing dependencies with uv..."
uv pip install -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Install spell_checker in development mode
# We need to install from parent directory since the package IS this directory
echo "Installing spell_checker..."
cd "$SCRIPT_DIR/.."
uv pip install -e spell_checker
cd "$SCRIPT_DIR"
echo "✓ Spell checker installed"
echo ""

# Create launcher script
echo "Creating launcher script..."
cat > run << 'EOF'
#!/usr/bin/env bash
# Launcher script for spell_checker

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
# Run from parent directory so Python can find the spell_checker package
cd "$SCRIPT_DIR/.."
"$SCRIPT_DIR/.venv/bin/python" -m spell_checker "$@"
EOF

chmod +x run
echo "✓ Launcher created: ./run"
echo ""

echo "=========================================="
echo "Installation complete!"
echo "=========================================="
echo ""
echo "Usage:"
echo "  ./run analyze sample_data.csv"
echo "  ./run analyze /path/to/your/file.xlsx"
echo ""
echo "For more options:"
echo "  ./run analyze --help"
echo ""
echo "To test without pandas:"
echo "  python demo_cli.py"
echo ""
echo "Installed with uv for blazing fast package management! ⚡"
echo ""
