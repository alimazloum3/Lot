# ALC Lottery Historical Data Scraper

A robust Python web scraper for collecting historical winning numbers from the Atlantic Lottery Corporation (ALC) website for Lotto MAX and Lotto 6/49.

## Features

- **Dual Game Support**: Scrapes both Lotto MAX and Lotto 6/49 independently
- **Historical Data**: Retrieves approximately 100+ historical draws per game (~2 years of data)
- **Data Validation**: Validates number ranges and draw structure before storage
- **Deduplication**: Automatically removes duplicate draws
- **Multiple Export Formats**: Supports both JSON and CSV export
- **Date Range Filtering**: Filter draws by start/end dates
- **Error Handling**: Robust retry logic with configurable delays
- **Dry Run Mode**: Test scraping without saving files
- **Detailed Logging**: Track scraping progress and data quality warnings
- **Command-Line Interface**: Full CLI argument support

## Requirements

- Python 3.7+
- Dependencies:
  - `requests>=2.31.0`
  - `beautifulsoup4>=4.12.0`

## Installation

1. Clone or download this repository
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Scrape all lottery games (default JSON output):

```bash
python3 alc_lottery_scraper.py
```

### Scrape Specific Games

Lotto MAX only:
```bash
python3 alc_lottery_scraper.py --games max
```

Lotto 6/49 only:
```bash
python3 alc_lottery_scraper.py --games 649
```

Both games:
```bash
python3 alc_lottery_scraper.py --games max 649
```

### Export Formats

Export as JSON (default):
```bash
python3 alc_lottery_scraper.py --format json
```

Export as CSV:
```bash
python3 alc_lottery_scraper.py --format csv
```

Export both formats:
```bash
python3 alc_lottery_scraper.py --format both
```

### Date Range Filtering

Filter draws from a specific start date:
```bash
python3 alc_lottery_scraper.py --start-date 2024-01-01
```

Filter draws within a date range:
```bash
python3 alc_lottery_scraper.py --start-date 2024-01-01 --end-date 2024-12-31
```

### Custom Output Directory

Specify a custom output directory:
```bash
python3 alc_lottery_scraper.py --output-dir ./my_lottery_data
```

### Dry Run Mode

Test the scraper without saving files:
```bash
python3 alc_lottery_scraper.py --dry-run
```

### Advanced Configuration

Customize retry and delay settings:
```bash
python3 alc_lottery_scraper.py --max-retries 5 --retry-delay 3 --request-delay 1.5
```

### Complete Example

Scrape Lotto MAX for 2024, export both formats with custom retry settings:
```bash
python3 alc_lottery_scraper.py \
  --games max \
  --start-date 2024-01-01 \
  --end-date 2024-12-31 \
  --format both \
  --output-dir ./2024_data \
  --max-retries 5 \
  --request-delay 2.0
```

## Command-Line Arguments

| Argument | Description | Default | Choices/Format |
|----------|-------------|---------|----------------|
| `--games` | Which lottery games to scrape | `all` | `max`, `649`, `all` |
| `--start-date` | Start date for filtering | None | `YYYY-MM-DD` |
| `--end-date` | End date for filtering | None | `YYYY-MM-DD` |
| `--format` | Output format | `json` | `json`, `csv`, `both` |
| `--output-dir` | Output directory path | `./lottery_data` | Any valid path |
| `--dry-run` | Test without saving files | `False` | Flag (no value) |
| `--max-retries` | Maximum retry attempts | `3` | Integer |
| `--retry-delay` | Delay between retries (seconds) | `2` | Integer |
| `--request-delay` | Delay between requests (seconds) | `1.0` | Float |

## Output Format

### JSON Format

```json
{
  "lottery_type": "Lotto MAX",
  "scraped_at": "2025-11-23T12:00:00",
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

### CSV Format

```csv
Draw Date,Main Numbers,Bonus Number,Jackpot Amount
2024-11-22,"5,12,23,31,38,42,49",15,50000000
2024-11-19,"3,8,14,27,35,41,47",22,45000000
```

## Data Validation

The scraper validates:

- **Lotto MAX**: 7 main numbers (1-50) + 1 bonus number (1-50)
- **Lotto 6/49**: 6 main numbers (1-49) + 1 bonus number (1-49)
- Numbers are automatically sorted in ascending order
- Duplicate draws are removed based on date and numbers
- Invalid draws are logged and skipped

## Output Summary

After scraping, a summary report is displayed:

```
============================================================
SCRAPING SUMMARY
============================================================

Lotto MAX:
  Total draws: 150
  Date range: 2024-01-05 to 2025-11-22
  Warnings:
    - 5 draws missing jackpot amounts

Lotto 6/49:
  Total draws: 156
  Date range: 2024-01-03 to 2025-11-20

Data saved to: /home/user/lottery_data
============================================================
```

## Project Structure

```
.
├── alc_lottery_scraper.py  # Main scraper script
├── requirements.txt        # Python dependencies
├── README.md              # This file
└── lottery_data/          # Default output directory (created on first run)
    ├── lotto_max.json
    ├── lotto_max.csv
    ├── lotto_649.json
    └── lotto_649.csv
```

## How It Works

1. **Page Fetching**: Downloads HTML pages from ALC website
2. **Data Extraction**: Extracts embedded JSON data from JavaScript initialization code
3. **Parsing**: Converts timestamps to dates and extracts number arrays
4. **Validation**: Validates number ranges and draw structure
5. **Deduplication**: Removes duplicate draws using hash-based comparison
6. **Filtering**: Applies optional date range filters
7. **Export**: Saves data to JSON and/or CSV files

## Technical Details

- **No Selenium Required**: The scraper extracts data from embedded JSON in the page source, avoiding the need for browser automation
- **Regex Extraction**: Uses regex to find and parse the `GameDetailComponent` initialization
- **Timestamp Conversion**: Handles JavaScript `/Date(timestamp)/` format
- **Rate Limiting**: Configurable delays between requests to be respectful to the server
- **Session Management**: Uses persistent session for efficient HTTP requests
- **Error Resilience**: Retry logic handles temporary network issues

## Best Practices

1. **Respect robots.txt**: The scraper includes delays between requests
2. **Rate Limiting**: Use `--request-delay` to control request frequency
3. **Incremental Updates**: Use `--start-date` to only fetch new draws since last run
4. **Data Backup**: The scraper doesn't modify existing files; each run overwrites output
5. **Testing**: Always use `--dry-run` first when testing new configurations

## Troubleshooting

### No data extracted
- Check if the ALC website structure has changed
- Try increasing `--max-retries` and `--request-delay`
- Run with `--dry-run` to see detailed logs

### Connection errors
- Check your internet connection
- The ALC website may be temporarily down
- Try again later or increase retry settings

### Invalid data warnings
- Some draws may have missing jackpot or bonus information
- Check the summary report for data quality warnings
- This is normal and doesn't affect the main winning numbers

## Integration

The output JSON/CSV files can be easily imported into:

- **Data Analysis**: pandas, NumPy, Excel
- **Databases**: PostgreSQL, MySQL, SQLite
- **Dashboards**: Grafana, PowerBI, Tableau
- **Web Apps**: Direct JSON consumption in JavaScript/React/Vue

## License

This scraper is for educational and personal use. Always respect the ALC website's terms of service and use responsibly.

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the command-line arguments table
3. Run with `--dry-run` to test without saving files
4. Check logs for specific error messages

## Future Enhancements

Potential improvements:
- Support for additional ALC lottery games
- Database storage option (SQLite/PostgreSQL)
- Incremental update mode (only fetch new draws)
- Statistical analysis features
- Web API endpoint
- Automated scheduling (cron integration)

---

**Note**: This is public lottery data published by ALC for transparency. Use responsibly and respect the website's resources.
