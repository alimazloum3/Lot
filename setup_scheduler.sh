#!/bin/bash
# Setup automated lottery data collection scheduler

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "========================================"
echo "Lottery Data Collection Scheduler Setup"
echo "========================================"
echo ""

echo "This will add cron jobs to automatically collect lottery data"
echo "after each draw:"
echo "  - Lotto MAX: Tuesdays & Fridays at 10:30 PM"
echo "  - Lotto 6/49: Wednesdays & Saturdays at 10:30 PM"
echo ""

read -p "Continue? (y/n) " -n 1 -r
echo ""

if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Cancelled"
    exit 0
fi

# Create cron entries
CRON_MAX="30 22 * * 2,5 cd $SCRIPT_DIR && ./auto_collector.sh --games max --quiet >> $SCRIPT_DIR/logs/collector.log 2>&1"
CRON_649="30 22 * * 3,6 cd $SCRIPT_DIR && ./auto_collector.sh --games 649 --quiet >> $SCRIPT_DIR/logs/collector.log 2>&1"

# Create logs directory
mkdir -p "$SCRIPT_DIR/logs"

# Check if cron entries already exist
(crontab -l 2>/dev/null | grep -v "auto_collector.sh"; echo "$CRON_MAX"; echo "$CRON_649") | crontab -

echo "✓ Cron jobs added successfully!"
echo ""
echo "Schedule:"
echo "  Lotto MAX: Tuesdays & Fridays at 10:30 PM"
echo "  Lotto 6/49: Wednesdays & Saturdays at 10:30 PM"
echo ""
echo "Logs will be saved to: $SCRIPT_DIR/logs/collector.log"
echo ""
echo "To view your cron jobs:"
echo "  crontab -l"
echo ""
echo "To remove the cron jobs:"
echo "  crontab -e"
echo "  (then delete the lines containing 'auto_collector.sh')"
echo ""
echo "To manually run collection:"
echo "  ./auto_collector.sh"
