#!/usr/bin/env python3
"""
Setup validation script - checks project structure without running scraper.
"""

import sys
from pathlib import Path

def validate_setup():
    """Validate project setup."""
    print("=" * 60)
    print("ALC Lottery Scraper - Setup Validation")
    print("=" * 60)
    print()

    errors = []
    warnings = []

    # Check Python version
    print("Checking Python version...")
    if sys.version_info < (3, 7):
        errors.append(f"Python 3.7+ required, found {sys.version}")
    else:
        print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    print()

    # Check required files
    print("Checking required files...")
    required_files = [
        'alc_lottery_scraper.py',
        'requirements.txt',
        'README.md',
        'USAGE_EXAMPLES.md'
    ]

    for filename in required_files:
        filepath = Path(filename)
        if filepath.exists():
            size = filepath.stat().st_size
            print(f"✓ {filename} ({size:,} bytes)")
        else:
            errors.append(f"Missing file: {filename}")

    print()

    # Check dependencies
    print("Checking dependencies...")
    try:
        import requests
        print(f"✓ requests {requests.__version__}")
    except ImportError:
        warnings.append("requests library not installed")

    try:
        import bs4
        print(f"✓ beautifulsoup4 (bs4)")
    except ImportError:
        warnings.append("beautifulsoup4 library not installed")

    print()

    # Check main script structure
    print("Validating main script...")
    try:
        with open('alc_lottery_scraper.py', 'r') as f:
            content = f.read()

        required_classes = [
            'class LotteryDraw',
            'class ALCLotteryScraper',
            'class DataExporter'
        ]

        for class_name in required_classes:
            if class_name in content:
                print(f"✓ {class_name} found")
            else:
                errors.append(f"Missing class: {class_name}")

        required_methods = [
            'def scrape_lotto_max',
            'def scrape_lotto_649',
            'def export_json',
            'def export_csv'
        ]

        for method_name in required_methods:
            if method_name in content:
                print(f"✓ {method_name} found")
            else:
                errors.append(f"Missing method: {method_name}")

    except Exception as e:
        errors.append(f"Error reading main script: {e}")

    print()

    # Summary
    print("=" * 60)
    print("VALIDATION SUMMARY")
    print("=" * 60)

    if errors:
        print("\n❌ ERRORS:")
        for error in errors:
            print(f"  - {error}")

    if warnings:
        print("\n⚠️  WARNINGS:")
        for warning in warnings:
            print(f"  - {warning}")

    if not errors and not warnings:
        print("\n✅ All checks passed!")
        print("\nYou're ready to run:")
        print("  python3 alc_lottery_scraper.py --help")
    elif not errors:
        print("\n⚠️  Setup complete with warnings")
        print("\nTo fix warnings, run:")
        print("  pip install -r requirements.txt")
    else:
        print("\n❌ Setup incomplete")
        print("\nPlease fix the errors above")

    print("=" * 60)

    return len(errors) == 0

if __name__ == '__main__':
    success = validate_setup()
    sys.exit(0 if success else 1)
