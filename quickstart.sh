#!/bin/bash
# Quick Start Script for ALC Lottery Scraper

echo "=========================================="
echo "ALC Lottery Scraper - Quick Start"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python $PYTHON_VERSION found"
echo ""

# Check pip
echo "Checking pip installation..."
if ! python3 -m pip --version &> /dev/null; then
    echo "WARNING: pip is not installed"
    echo "Please install pip first:"
    echo "  sudo apt-get install python3-pip  # Ubuntu/Debian"
    echo "  sudo yum install python3-pip      # CentOS/RHEL"
    echo "  brew install python3              # macOS"
    exit 1
fi
echo "✓ pip found"
echo ""

# Install dependencies
echo "Installing dependencies..."
if python3 -m pip install -q -r requirements.txt; then
    echo "✓ Dependencies installed successfully"
else
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo ""

# Test scraper
echo "Testing scraper (dry run)..."
if python3 alc_lottery_scraper.py --dry-run --games max 2>&1 | tail -20; then
    echo ""
    echo "=========================================="
    echo "✓ Setup Complete!"
    echo "=========================================="
    echo ""
    echo "You can now run:"
    echo "  python3 alc_lottery_scraper.py          # Scrape all games"
    echo "  python3 alc_lottery_scraper.py --help   # See all options"
    echo ""
    echo "See README.md for detailed usage instructions"
else
    echo ""
    echo "ERROR: Scraper test failed"
    echo "Check the error messages above"
    exit 1
fi
