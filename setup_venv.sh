#!/bin/bash
# Complete setup script for Ubuntu 24.04+

set -e  # Exit on error

echo "=========================================="
echo "ALC Lottery Scraper - Complete Setup"
echo "=========================================="
echo ""

# Check if python3-venv is installed
if ! dpkg -l | grep -q python3.*-venv; then
    echo "Installing python3-venv..."
    sudo apt install -y python3.12-venv
    echo "✓ python3-venv installed"
else
    echo "✓ python3-venv already installed"
fi
echo ""

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi
echo ""

# Activate and install dependencies
echo "Installing dependencies..."
source venv/bin/activate
pip install --upgrade pip > /dev/null 2>&1
pip install -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Test the scraper
echo "Testing scraper..."
python3 alc_lottery_scraper.py --dry-run 2>&1 | tail -15
echo ""

echo "=========================================="
echo "✓ Setup Complete!"
echo "=========================================="
echo ""
echo "To use the scraper:"
echo "  1. Activate virtual environment:"
echo "     source venv/bin/activate"
echo ""
echo "  2. Run the scraper:"
echo "     python3 alc_lottery_scraper.py"
echo ""
echo "  3. When done, deactivate:"
echo "     deactivate"
echo ""
echo "Or use the helper script:"
echo "  ./run_scraper.sh"
echo ""
