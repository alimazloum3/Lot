# Getting Started with ALC Lottery Scraper

## Quick Start (3 Steps)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

Or if pip isn't available:
```bash
python3 -m pip install requests beautifulsoup4
```

### Step 2: Verify Setup

```bash
python3 validate_setup.py
```

You should see: `✅ All checks passed!`

### Step 3: Run Your First Scrape

Test run (doesn't save data):
```bash
python3 alc_lottery_scraper.py --dry-run
```

Real scrape (saves data):
```bash
python3 alc_lottery_scraper.py
```

## What You'll Get

After running the scraper, you'll have:

```
lottery_data/
├── lotto_max.json    # Lotto MAX historical data (JSON)
├── lotto_649.json    # Lotto 6/49 historical data (JSON)
```

With approximately 100+ draws per game (~2 years of history).

## Example Output

```json
{
  "lottery_type": "Lotto MAX",
  "scraped_at": "2025-11-23T08:00:00",
  "total_draws": 150,
  "draws": [
    {
      "draw_date": "2024-11-22",
      "main_numbers": [5, 12, 23, 31, 38, 42, 49],
      "bonus_number": 15,
      "jackpot_amount": 50000000,
      "prize_breakdown": {}
    }
  ]
}
```

## Common Commands

### Scrape specific game
```bash
python3 alc_lottery_scraper.py --games max        # Lotto MAX only
python3 alc_lottery_scraper.py --games 649        # Lotto 6/49 only
```

### Export as CSV
```bash
python3 alc_lottery_scraper.py --format csv       # CSV format
python3 alc_lottery_scraper.py --format both      # Both JSON and CSV
```

### Filter by date
```bash
# Get draws from 2024 only
python3 alc_lottery_scraper.py --start-date 2024-01-01 --end-date 2024-12-31

# Get recent draws (last 30 days)
python3 alc_lottery_scraper.py --start-date 2024-10-24
```

### Save to custom directory
```bash
python3 alc_lottery_scraper.py --output-dir ./my_data
```

## Next Steps

1. **Analyze the Data**: See [USAGE_EXAMPLES.md](USAGE_EXAMPLES.md#python-data-analysis)
2. **Automate Scraping**: Set up cron jobs (see [USAGE_EXAMPLES.md](USAGE_EXAMPLES.md#automation-examples))
3. **Import to Database**: PostgreSQL/MySQL integration (see [USAGE_EXAMPLES.md](USAGE_EXAMPLES.md#postgresql-import))
4. **Build Dashboard**: Use with your Finance and Operations dashboard

## Troubleshooting

### Dependencies won't install
```bash
# Try with --user flag
pip install --user -r requirements.txt

# Or use python3 -m pip
python3 -m pip install -r requirements.txt
```

### Scraper hangs
```bash
# Increase delays
python3 alc_lottery_scraper.py --request-delay 2.0
```

### Connection errors
```bash
# Increase retries
python3 alc_lottery_scraper.py --max-retries 5 --retry-delay 5
```

## File Structure

```
lot/
├── alc_lottery_scraper.py     # Main scraper script ⭐
├── requirements.txt            # Python dependencies
├── validate_setup.py           # Setup validation
├── quickstart.sh              # Automated setup (Linux/Mac)
├── README.md                   # Complete documentation
├── USAGE_EXAMPLES.md          # Practical examples
├── GETTING_STARTED.md         # This file
└── PROJECT_SUMMARY.md         # Technical overview
```

## Get Help

```bash
# See all options
python3 alc_lottery_scraper.py --help

# Validate your setup
python3 validate_setup.py

# Read the docs
cat README.md
```

## Success Example

After a successful run, you'll see:

```
============================================================
SCRAPING SUMMARY
============================================================

Lotto MAX:
  Total draws: 150
  Date range: 2024-01-05 to 2025-11-22

Lotto 6/49:
  Total draws: 156
  Date range: 2024-01-03 to 2025-11-20

Data saved to: /home/alimzlm/lot/lottery_data
============================================================
```

---

**Ready to start? Run:** `python3 alc_lottery_scraper.py --dry-run`
