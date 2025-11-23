#!/bin/bash
# Automated Lottery Data Collector
# Runs scraper and adds new draws to historical database

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo "=================================="
echo "Automated Lottery Data Collector"
echo "=================================="
echo ""

# Activate virtual environment
if [ ! -d "venv" ]; then
    echo "Error: Virtual environment not found!"
    echo "Run: ./setup_venv.sh"
    exit 1
fi

source venv/bin/activate

# Parse arguments
GAMES="all"
QUIET=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --games)
            GAMES="$2"
            shift 2
            ;;
        --quiet|-q)
            QUIET=true
            shift
            ;;
        *)
            echo "Unknown option: $1"
            echo "Usage: $0 [--games max|649|all] [--quiet]"
            exit 1
            ;;
    esac
done

# Run scraper
if [ "$QUIET" = false ]; then
    echo "Step 1: Running scraper..."
fi

python3 alc_lottery_scraper.py --games "$GAMES" --format json 2>&1 | grep -E "Scraping|Parsed|Exported|ERROR" || true

# Import new draws into database
if [ "$QUIET" = false ]; then
    echo ""
    echo "Step 2: Importing to historical database..."
fi

ADDED_MAX=0
ADDED_649=0

if [ "$GAMES" = "all" ] || [ "$GAMES" = "max" ]; then
    if [ -f "lottery_data/lotto_max.json" ]; then
        OUTPUT=$(python3 lottery_database.py import lottery_data/lotto_max.json 2>&1)
        ADDED_MAX=$(echo "$OUTPUT" | grep -oP '✓ Imported \K\d+' || echo "0")
        if [ "$QUIET" = false ]; then
            echo "$OUTPUT"
        fi
    fi
fi

if [ "$GAMES" = "all" ] || [ "$GAMES" = "649" ]; then
    if [ -f "lottery_data/lotto_649.json" ]; then
        OUTPUT=$(python3 lottery_database.py import lottery_data/lotto_649.json 2>&1)
        ADDED_649=$(echo "$OUTPUT" | grep -oP '✓ Imported \K\d+' || echo "0")
        if [ "$QUIET" = false ]; then
            echo "$OUTPUT"
        fi
    fi
fi

# Show summary
if [ "$QUIET" = false ]; then
    echo ""
    echo "=================================="
    echo "Collection Complete!"
    echo "=================================="

    if [ "$GAMES" = "all" ] || [ "$GAMES" = "max" ]; then
        if [ "$ADDED_MAX" -gt 0 ]; then
            echo -e "${GREEN}✓ Lotto MAX: Added $ADDED_MAX new draw(s)${NC}"
        else
            echo -e "${YELLOW}○ Lotto MAX: No new draws${NC}"
        fi
    fi

    if [ "$GAMES" = "all" ] || [ "$GAMES" = "649" ]; then
        if [ "$ADDED_649" -gt 0 ]; then
            echo -e "${GREEN}✓ Lotto 6/49: Added $ADDED_649 new draw(s)${NC}"
        else
            echo -e "${YELLOW}○ Lotto 6/49: No new draws${NC}"
        fi
    fi

    echo ""
    echo "View database stats:"
    echo "  python3 lottery_database.py stats"
else
    # Quiet mode - just show counts
    TOTAL=$((ADDED_MAX + ADDED_649))
    if [ $TOTAL -gt 0 ]; then
        echo "Added $TOTAL new draw(s)"
    fi
fi
