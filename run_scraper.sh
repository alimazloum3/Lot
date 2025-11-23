#!/bin/bash
# Helper script to run the scraper with virtual environment

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found!"
    echo "Run: ./setup_venv.sh"
    exit 1
fi

# Activate venv and run scraper
source venv/bin/activate
python3 alc_lottery_scraper.py "$@"
deactivate
