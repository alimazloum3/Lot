# Usage Examples

This document provides practical examples for using the ALC Lottery Scraper.

## Quick Start

### 1. First Time Setup

Install dependencies:
```bash
pip install -r requirements.txt
```

Test the scraper without saving data:
```bash
python3 alc_lottery_scraper.py --dry-run
```

### 2. Basic Scraping

Scrape all games with default settings:
```bash
python3 alc_lottery_scraper.py
```

This will:
- Scrape both Lotto MAX and Lotto 6/49
- Save as JSON files in `./lottery_data/`
- Include all available historical draws

## Common Use Cases

### Daily Update

Scrape only recent draws from the last week:
```bash
python3 alc_lottery_scraper.py --start-date 2024-11-15
```

### Monthly Archive

Create monthly archives in CSV format:
```bash
python3 alc_lottery_scraper.py \
  --start-date 2024-11-01 \
  --end-date 2024-11-30 \
  --format csv \
  --output-dir ./archives/2024-11
```

### Lotto MAX Only for Analysis

Scrape only Lotto MAX data for statistical analysis:
```bash
python3 alc_lottery_scraper.py \
  --games max \
  --format both \
  --output-dir ./lotto_max_analysis
```

### Full Historical Backup

Get all available data in both formats:
```bash
python3 alc_lottery_scraper.py \
  --games all \
  --format both \
  --output-dir ./backup_$(date +%Y%m%d)
```

## Integration Examples

### Python Data Analysis

```python
import json
import pandas as pd

# Load JSON data
with open('lottery_data/lotto_max.json', 'r') as f:
    data = json.load(f)

# Convert to pandas DataFrame
df = pd.DataFrame(data['draws'])

# Basic analysis
print(f"Total draws: {len(df)}")
print(f"Date range: {df['draw_date'].min()} to {df['draw_date'].max()}")

# Frequency analysis
all_numbers = [num for nums in df['main_numbers'] for num in nums]
number_freq = pd.Series(all_numbers).value_counts()
print("\nMost common numbers:")
print(number_freq.head(10))
```

### CSV Import to Excel

1. Run scraper with CSV output:
   ```bash
   python3 alc_lottery_scraper.py --format csv
   ```

2. Open Excel → Data → Import → CSV
3. Select `lottery_data/lotto_max.csv` or `lottery_data/lotto_649.csv`

### PostgreSQL Import

```sql
-- Create table
CREATE TABLE lotto_max_draws (
    draw_date DATE PRIMARY KEY,
    main_numbers INTEGER[],
    bonus_number INTEGER,
    jackpot_amount NUMERIC
);

-- Import from JSON using Python script
```

```python
import json
import psycopg2

# Load data
with open('lottery_data/lotto_max.json', 'r') as f:
    data = json.load(f)

# Connect to database
conn = psycopg2.connect("dbname=lottery user=postgres")
cur = conn.cursor()

# Insert draws
for draw in data['draws']:
    cur.execute(
        "INSERT INTO lotto_max_draws VALUES (%s, %s, %s, %s)",
        (draw['draw_date'], draw['main_numbers'],
         draw['bonus_number'], draw['jackpot_amount'])
    )

conn.commit()
```

## Automation Examples

### Cron Job (Daily Update)

Add to crontab to run daily at 11 PM:
```bash
0 23 * * * cd /path/to/lottery && python3 alc_lottery_scraper.py --start-date $(date -d '7 days ago' +\%Y-\%m-\%d) >> /var/log/lottery_scraper.log 2>&1
```

### Bash Script for Weekly Archive

```bash
#!/bin/bash
# weekly_lottery_backup.sh

WEEK_START=$(date -d 'last monday' +%Y-%m-%d)
WEEK_END=$(date -d 'last sunday' +%Y-%m-%d)
OUTPUT_DIR="./archives/week_$(date -d 'last monday' +%Y%m%d)"

python3 alc_lottery_scraper.py \
  --start-date "$WEEK_START" \
  --end-date "$WEEK_END" \
  --format both \
  --output-dir "$OUTPUT_DIR"

echo "Weekly backup completed: $OUTPUT_DIR"
```

### Python Scheduled Task

```python
import schedule
import time
import subprocess
from datetime import datetime, timedelta

def daily_scrape():
    """Run daily scrape for last 7 days."""
    start_date = (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')

    subprocess.run([
        'python3', 'alc_lottery_scraper.py',
        '--start-date', start_date,
        '--format', 'both'
    ])

    print(f"Scrape completed at {datetime.now()}")

# Schedule daily at 11 PM
schedule.every().day.at("23:00").do(daily_scrape)

while True:
    schedule.run_pending()
    time.sleep(60)
```

## Advanced Examples

### Custom Processing Pipeline

```python
#!/usr/bin/env python3
"""
Custom lottery data processing pipeline.
"""
import json
from collections import Counter
from datetime import datetime

def load_lottery_data(filepath):
    """Load lottery data from JSON."""
    with open(filepath, 'r') as f:
        return json.load(f)

def analyze_number_frequency(data):
    """Analyze number frequency."""
    all_numbers = []
    for draw in data['draws']:
        all_numbers.extend(draw['main_numbers'])

    return Counter(all_numbers)

def find_hot_cold_numbers(frequency, top_n=10):
    """Find hot and cold numbers."""
    most_common = frequency.most_common(top_n)
    least_common = frequency.most_common()[:-top_n-1:-1]

    return {
        'hot': dict(most_common),
        'cold': dict(least_common)
    }

def calculate_avg_jackpot(data):
    """Calculate average jackpot."""
    jackpots = [d['jackpot_amount'] for d in data['draws']
                if d['jackpot_amount'] is not None]

    return sum(jackpots) / len(jackpots) if jackpots else 0

# Main execution
if __name__ == '__main__':
    # Load data
    lotto_max = load_lottery_data('lottery_data/lotto_max.json')

    # Analyze
    frequency = analyze_number_frequency(lotto_max)
    hot_cold = find_hot_cold_numbers(frequency)
    avg_jackpot = calculate_avg_jackpot(lotto_max)

    # Report
    print("=" * 60)
    print("LOTTO MAX ANALYSIS")
    print("=" * 60)
    print(f"Total draws analyzed: {lotto_max['total_draws']}")
    print(f"Average jackpot: ${avg_jackpot:,.2f}")
    print("\nHot Numbers (Most Frequent):")
    for num, count in hot_cold['hot'].items():
        print(f"  {num}: {count} times")
    print("\nCold Numbers (Least Frequent):")
    for num, count in hot_cold['cold'].items():
        print(f"  {num}: {count} times")
    print("=" * 60)
```

### Incremental Update Strategy

```python
#!/usr/bin/env python3
"""
Intelligent incremental update script.
Only scrapes new draws since last successful run.
"""
import json
import subprocess
from datetime import datetime
from pathlib import Path

def get_last_draw_date(filepath):
    """Get the most recent draw date from existing data."""
    if not Path(filepath).exists():
        return None

    with open(filepath, 'r') as f:
        data = json.load(f)

    if not data['draws']:
        return None

    # Draws are sorted newest first
    return data['draws'][0]['draw_date']

def run_incremental_scrape(game, last_date):
    """Run scraper with start date filter."""
    cmd = [
        'python3', 'alc_lottery_scraper.py',
        '--games', game,
        '--format', 'both'
    ]

    if last_date:
        cmd.extend(['--start-date', last_date])

    subprocess.run(cmd)

# Main
if __name__ == '__main__':
    games = {
        'max': 'lottery_data/lotto_max.json',
        '649': 'lottery_data/lotto_649.json'
    }

    for game, filepath in games.items():
        print(f"\nProcessing {game}...")
        last_date = get_last_draw_date(filepath)

        if last_date:
            print(f"Last draw: {last_date}")
            print("Fetching new draws only...")
        else:
            print("No existing data. Fetching all draws...")

        run_incremental_scrape(game, last_date)

    print("\nIncremental update complete!")
```

## Troubleshooting Examples

### Verify Installation

```bash
# Check Python version (requires 3.7+)
python3 --version

# Check if dependencies are installed
python3 -c "import requests; import bs4; print('Dependencies OK')"

# Test scraper
python3 alc_lottery_scraper.py --dry-run --games max
```

### Debug Mode

```bash
# Run with maximum verbosity
python3 alc_lottery_scraper.py --dry-run 2>&1 | tee scraper_debug.log
```

### Network Issues

```bash
# Increase retries and delays
python3 alc_lottery_scraper.py \
  --max-retries 10 \
  --retry-delay 5 \
  --request-delay 3.0
```

## Tips and Best Practices

1. **Test First**: Always use `--dry-run` when testing new configurations
2. **Start Small**: Test with date ranges before scraping all data
3. **Backup Data**: Keep backups of scraped data before updating
4. **Monitor Logs**: Check logs for data quality warnings
5. **Respect Server**: Use appropriate delays to avoid overwhelming the server
6. **Validate Results**: Always check the summary report after scraping
7. **Incremental Updates**: Use date filters to only fetch new data

---

**Note**: Adapt these examples to your specific needs and environment.
