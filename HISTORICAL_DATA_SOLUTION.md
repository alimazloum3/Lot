# Historical Data Solution Guide

## Current Situation

**Data Status (as of 2025-11-23):**
- Lotto MAX: 1 draw (2025-11-21)
- Lotto 6/49: 1 draw (2025-11-22)

**Issue:**
- Only 1 draw shows regardless of date range selection
- Date picker cannot go back to 2023 because no historical data exists

## Why This Happens

### ALC Website Limitation

The Atlantic Lottery Corporation (ALC) website **only displays the most recent draw**:

```
ALC Website Structure:
┌────────────────────────────────┐
│  Lotto MAX Page                │
│  ├─ Latest Draw: 2025-11-21   │  ← Only this is available
│  ├─ Winning Numbers: [...]     │
│  └─ Jackpot: $50M              │
│                                 │
│  ❌ No historical draws         │
│  ❌ No date range API           │
│  ❌ No bulk download            │
└────────────────────────────────┘
```

**This is NOT a bug in the scraper** - the website simply doesn't provide historical data.

## Solutions

### Option 1: Build History Over Time (Recommended)

The automated collection system is designed for this:

```bash
# Setup automated collection
./setup_scheduler.sh
```

**Schedule:**
- Lotto MAX: Tuesdays & Fridays at 10:30 PM
- Lotto 6/49: Wednesdays & Saturdays at 10:30 PM

**Growth Timeline:**

| Time Period | Lotto MAX Draws | Lotto 6/49 Draws | Total Draws |
|-------------|----------------|------------------|-------------|
| 1 week      | 2              | 2                | 4           |
| 1 month     | ~8             | ~8               | ~16         |
| 3 months    | ~26            | ~26              | ~52         |
| 6 months    | ~52            | ~52              | ~104        |
| 1 year      | ~104           | ~104             | ~208        |
| 2 years     | ~208           | ~208             | ~416        |

**Advantages:**
- ✅ Real official data
- ✅ Automatic growth
- ✅ No manual work
- ✅ Reliable and accurate

**Disadvantages:**
- ⏰ Takes time to build
- ⏰ Can't get instant historical data

### Option 2: Generate Mock Data for Testing

For immediate dashboard testing, generate realistic sample data:

```bash
# Create mock data script
cat > generate_mock_data.py << 'EOF'
#!/usr/bin/env python3
"""Generate mock lottery data for testing dashboard features."""

import json
from datetime import datetime, timedelta
import random

def generate_mock_draws(game_type, num_draws, start_date=None):
    """Generate realistic mock lottery draws."""
    draws = []

    if start_date is None:
        current_date = datetime.now()
    else:
        current_date = datetime.strptime(start_date, '%Y-%m-%d')

    for i in range(num_draws):
        # Draws happen ~2x per week (every 3-4 days)
        draw_date = current_date - timedelta(days=i * 3.5)

        if game_type == 'Lotto MAX':
            # 7 numbers from 1-50
            numbers = sorted(random.sample(range(1, 51), 7))
            bonus = random.randint(1, 50)
            jackpot = random.randint(10, 70) * 1000000.0  # $10M-$70M
        else:  # Lotto 6/49
            # 6 numbers from 1-49
            numbers = sorted(random.sample(range(1, 50), 6))
            bonus = random.randint(1, 49)
            jackpot = random.randint(5, 50) * 1000000.0  # $5M-$50M

        draw = {
            'draw_date': draw_date.strftime('%Y-%m-%d'),
            'main_numbers': numbers,
            'bonus_number': bonus,
            'jackpot_amount': jackpot
        }
        draws.append(draw)

    return draws

def main():
    # Generate ~1 year of data (104 draws per game)
    print("Generating mock lottery data...")

    max_draws = generate_mock_draws('Lotto MAX', 104)
    six49_draws = generate_mock_draws('Lotto 6/49', 104)

    # Save to lottery_data files
    max_data = {
        'lottery_type': 'Lotto MAX',
        'scraped_at': datetime.now().isoformat(),
        'total_draws': len(max_draws),
        'draws': max_draws
    }

    six49_data = {
        'lottery_type': 'Lotto 6/49',
        'scraped_at': datetime.now().isoformat(),
        'total_draws': len(six49_draws),
        'draws': six49_draws
    }

    # Save files
    with open('lottery_data/lotto_max.json', 'w') as f:
        json.dump(max_data, f, indent=2)

    with open('lottery_data/lotto_649.json', 'w') as f:
        json.dump(six49_data, f, indent=2)

    print(f"✓ Generated {len(max_draws)} Lotto MAX draws")
    print(f"  Date range: {max_draws[-1]['draw_date']} to {max_draws[0]['draw_date']}")
    print(f"✓ Generated {len(six49_draws)} Lotto 6/49 draws")
    print(f"  Date range: {six49_draws[-1]['draw_date']} to {six49_draws[0]['draw_date']}")
    print("\nMock data saved to lottery_data/")
    print("You can now test the dashboard with historical date ranges!")

if __name__ == '__main__':
    main()
EOF

# Make executable
chmod +x generate_mock_data.py

# Run it
python3 generate_mock_data.py
```

**After generating mock data:**

```bash
# Launch dashboard
./start_dashboard_v2.sh
```

Now you can:
- ✅ Select dates from ~1 year ago to today
- ✅ Test all date range presets (Last 7/30/90/365 days)
- ✅ See charts update with filtered data
- ✅ Test number suggestion algorithms with different periods

**Important:**
- 🎲 This is **synthetic data** for testing only
- 🎲 Not real lottery results
- 🎲 Replace with real data when available

### Option 3: Alternative Data Sources

Since ALC doesn't provide historical data, consider:

#### 1. Other Canadian Lottery Sites

**OLG (Ontario Lottery and Gaming)**
- URL: https://www.olg.ca
- May have better API access
- Same Lotto MAX and 6/49 games

**BCLC (British Columbia Lottery Corporation)**
- URL: https://www.bclc.com
- Might provide historical data
- Same national games

#### 2. Third-Party Lottery APIs

**LottoNumbers.com API**
- Aggregates lottery data worldwide
- May have Canadian lottery history
- Check if they have API access

**Lottery-Results.net**
- Historical results database
- Multiple countries/games
- Might have bulk download

#### 3. Manual Data Import

If you find historical data elsewhere:

```bash
# Create a JSON file with historical draws
cat > historical_data.json << 'EOF'
{
  "lottery_type": "Lotto MAX",
  "total_draws": 5,
  "draws": [
    {
      "draw_date": "2023-01-03",
      "main_numbers": [1, 5, 12, 23, 34, 45, 49],
      "bonus_number": 7,
      "jackpot_amount": 15000000.0
    },
    {
      "draw_date": "2023-01-06",
      "main_numbers": [3, 8, 15, 27, 33, 41, 48],
      "bonus_number": 12,
      "jackpot_amount": 20000000.0
    }
  ]
}
EOF

# Import to database
python3 lottery_database.py import historical_data.json
```

## Dashboard Date Picker Behavior

The dashboard v2 is **correctly configured** for historical data:

### With Limited Data (Current State):

```
Data: 1 draw on 2025-11-21

Date Picker Range:
  Min: 2024-11-23 (1 year ago)
  Max: 2025-11-23 (today)

Default Selection:
  Start: 2024-11-23
  End: 2025-11-23

Filtered Result: 1 draw
  (Only 1 draw exists, so only 1 draw shows)
```

### With Historical Data:

```
Data: 104 draws from 2024-11-23 to 2025-11-23

Date Picker Range:
  Min: 2024-11-23 (earliest data)
  Max: 2025-11-23 (today)

Default Selection:
  Start: 2024-11-23
  End: 2025-11-23

Quick Presets:
  [Last 7 days]   → ~2 draws
  [Last 30 days]  → ~8 draws
  [Last 90 days]  → ~26 draws
  [Last year]     → 104 draws
```

## Recommended Approach

### For Production (Real Data):

```bash
# 1. Setup automated collection
./setup_scheduler.sh

# 2. Run first collection manually
./auto_collector.sh

# 3. Check status
python3 lottery_cli.py stats

# 4. Be patient - data builds over time
# After 3 months you'll have ~50 draws
# After 1 year you'll have ~200 draws
```

### For Development/Testing (Mock Data):

```bash
# 1. Generate mock data
python3 generate_mock_data.py

# 2. Launch dashboard
./start_dashboard_v2.sh

# 3. Test all date range features
# - Quick presets
# - Custom date selection
# - Chart filtering
# - Suggestions by period

# 4. Replace with real data later
./auto_collector.sh  # Overwrites mock data with real data
```

## Verifying the Fix

### Test Dashboard with Current Data:

```bash
# Launch dashboard
./start_dashboard_v2.sh
```

**What you should see:**
1. ✅ No date validation errors
2. ✅ Date picker shows range from 1 year ago to today
3. ✅ Can select any dates in that range
4. ✅ Shows "1 draw" regardless of range (correct - only 1 exists)
5. ✅ All charts work (with 1 data point)

### After Generating Mock Data:

```bash
# Generate mock data
python3 generate_mock_data.py

# Relaunch dashboard
./start_dashboard_v2.sh
```

**What you should see:**
1. ✅ Shows "104 draws" for full range
2. ✅ Last 7 days → ~2 draws
3. ✅ Last 30 days → ~8 draws
4. ✅ Last 90 days → ~26 draws
5. ✅ Last year → 104 draws
6. ✅ Custom ranges work correctly
7. ✅ Charts update in real-time
8. ✅ Hot/Cold numbers change by period

## Summary

### The Reality:
- 🌐 ALC website only provides latest draw
- 📅 No historical data API available
- ⏰ Historical database builds over time

### Your Options:
1. **Wait and Build** - Let automated collection run (real data, takes time)
2. **Generate Mock Data** - Test immediately (fake data, instant)
3. **Find Alternative Source** - Research other lottery APIs (real data, may cost)

### Dashboard Status:
- ✅ Date picker is **already fixed**
- ✅ Works correctly with 1 draw
- ✅ Will work correctly with 100+ draws
- ✅ All features functional

### Next Steps:

**Choose your path:**

```bash
# Path A: Generate mock data for testing NOW
python3 generate_mock_data.py && ./start_dashboard_v2.sh

# Path B: Start building real data (patient approach)
./setup_scheduler.sh && ./auto_collector.sh

# Path C: Both (test now, replace later)
python3 generate_mock_data.py  # Test immediately
./setup_scheduler.sh            # Build real data over time
```

The dashboard is ready. The only limitation is the amount of data available.
