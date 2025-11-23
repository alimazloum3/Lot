# 🎰 Lottery Analysis Dashboard

## One Command to Launch

```bash
./start_dashboard.sh
```

Opens at: `http://localhost:8501`

## What You Get

### 📊 5 Interactive Tabs

```
┌─────────────────────────────────────────────────────────┐
│  📊 Overview | 🔥 Hot & Cold | 📈 Patterns | 🎯 Suggestions | 🎲 Simulation  │
└─────────────────────────────────────────────────────────┘
```

### Tab 1: Overview
```
Recent Draws
┌────────────┬──────────────────────────────────┬───────┬──────────┐
│ Date       │ Numbers                          │ Bonus │ Jackpot  │
├────────────┼──────────────────────────────────┼───────┼──────────┤
│ 2025-11-21 │ 7, 8, 20, 30, 39, 40, 47        │  34   │ $50M     │
│ 2025-11-18 │ 3, 12, 19, 25, 33, 41, 48       │  15   │ $45M     │
└────────────┴──────────────────────────────────┴───────┴──────────┘

Statistics:
  Total Draws: 1          Avg Jackpot: $50,000,000
  Latest Jackpot: $50M    Date Range: 0 days
```

### Tab 2: Hot & Cold Numbers
```
🔥 Hot Numbers (Most Frequent)     ❄️ Cold Numbers (Least Frequent)
┌───────────────────┐              ┌───────────────────┐
│                   │              │                   │
│  █████ 12 (45x)   │              │  ▌  1 (8x)        │
│  ████  7  (42x)   │              │  ▌  2 (9x)        │
│  ████  23 (40x)   │              │  ▌▌ 3 (10x)       │
│  ███   31 (38x)   │              │  ▌▌ 4 (11x)       │
│                   │              │                   │
└───────────────────┘              └───────────────────┘
```

### Tab 3: Patterns
```
Odd vs Even Distribution          High vs Low Distribution
┌─────────────┐                   ┌─────────────┐
│ Odd:  4.2   │                   │ Low:  3.5   │
│ Even: 2.8   │                   │ High: 3.5   │
└─────────────┘                   └─────────────┘

Most Common Pairs:
  7-12   (15 times)
  7-23   (14 times)
  12-23  (13 times)
```

### Tab 4: Suggestions ⭐ (MAIN FEATURE)
```
Strategy: [Balanced ▼]   Generate: [5 sets]   [Generate Suggestions]

Your Lucky Numbers:
─────────────────────────────────────────────────────────
Set 1:
  ⚫ 7   ⚫ 12  ⚫ 23  ⚫ 31  ⚫ 38  ⚫ 42  ⚫ 49    🔸 15

Set 2:
  ⚫ 3   ⚫ 8   ⚫ 19  ⚫ 27  ⚫ 35  ⚫ 41  ⚫ 47    🔸 22

Set 3:
  ⚫ 5   ⚫ 14  ⚫ 21  ⚫ 29  ⚫ 36  ⚫ 43  ⚫ 48    🔸 11

(Copy these numbers to your lottery ticket!)
─────────────────────────────────────────────────────────
```

### Tab 5: Simulation
```
Number of Simulations: [1000]   [Run Simulation]

✅ Completed 1000 simulations

Simulated Number Frequency:
┌────────────────────────────────────┐
│ All numbers converge to ~140       │
│ appearances (expected for 1000     │
│ draws with 7 numbers each)         │
│                                    │
│   █ █ █ █ █ █ █ █ █ █             │
│   ███████████████████              │
│  1  5  10 15 20 25 30 ... 50      │
└────────────────────────────────────┘
```

## How to Use for Your Next Ticket

### Step-by-Step Workflow:

1. **Get Latest Data**
   ```bash
   ./run_scraper.sh
   ```

2. **Launch Dashboard**
   ```bash
   ./start_dashboard.sh
   ```

3. **In Browser:**
   - Click **"Suggestions"** tab
   - Select **"Balanced"** strategy (recommended)
   - Set **5 suggestions**
   - Click **"Generate Suggestions"**

4. **Pick Your Favorite Set**
   - Review all 5 number combinations
   - Choose the one that feels lucky
   - Copy those numbers!

5. **Buy Your Ticket** 🎫
   - Use the suggested numbers
   - Good luck! 🍀

## Features at a Glance

| Feature | What It Does |
|---------|-------------|
| 🔥 Hot Numbers | Shows most frequently drawn numbers |
| ❄️ Cold Numbers | Shows least frequently drawn numbers |
| 📊 Frequency Charts | Visual analysis of all numbers |
| 📈 Pattern Analysis | Odd/even, high/low distributions |
| 🎯 Smart Suggestions | Generate number sets with 4 strategies |
| 🎲 Simulations | Run Monte Carlo lottery simulations |
| 📱 Interactive | Zoom, hover, filter all charts |
| 🚀 Fast | Instant analysis and suggestions |

## Suggestion Strategies Explained

### 1. 🔥 Hot Strategy
Uses numbers that appear most frequently
```
Numbers: [7, 12, 23, 31, 38, 42, 49]
Logic: "Winners keep winning"
```

### 2. ❄️ Cold Strategy
Uses numbers that appear least frequently
```
Numbers: [1, 2, 3, 4, 5, 6, 13]
Logic: "These are due to come up"
```

### 3. ⚖️ Balanced Strategy (Recommended)
Mixes hot and cold numbers
```
Numbers: [7, 12, 23, 1, 2, 3, 48]
Logic: "Best of both worlds"
```

### 4. 🎲 Random Strategy
Completely random selection
```
Numbers: [Random each time]
Logic: "Pure luck"
```

## Real Data Example

With the current data (1 draw), you'll see:
- Latest draw from Nov 21, 2025
- Numbers: 7, 8, 20, 30, 39, 40, 47 + Bonus 34
- $50M jackpot
- Basic frequency analysis

**Build More Data:**
Run `./run_scraper.sh` after each draw (Tue/Fri for MAX, Wed/Sat for 6/49)

## Quick Commands

```bash
# Launch dashboard
./start_dashboard.sh

# Get latest lottery data first
./run_scraper.sh && ./start_dashboard.sh

# Stop dashboard
Press Ctrl+C in terminal

# Update data while dashboard is running
# (in another terminal)
./run_scraper.sh
# Then click "Rerun" in browser
```

## Requirements

All automatically installed by `./start_dashboard.sh`:
- ✅ Streamlit (web framework)
- ✅ Plotly (interactive charts)
- ✅ Pandas (data analysis)

## Screenshots

### Main View
```
┌─────────────────────────────────────────────┐
│ 🎰 ALC Lottery Analysis Dashboard          │
│ Analyze historical data and generate        │
│ number suggestions                          │
├─────────────────────────────────────────────┤
│ Settings                                    │
│ ├─ Select Game: [Lotto MAX ▼]             │
│ └─ ✅ Loaded 1 draws                       │
├─────────────────────────────────────────────┤
│                                             │
│  [Tab Content Here]                         │
│                                             │
└─────────────────────────────────────────────┘
```

## Tips for Best Results

### ✅ Do:
- Run scraper regularly to build historical data
- Try different strategies
- Generate multiple sets and choose your favorite
- Have fun with the analysis!

### ⚠️ Remember:
- Past draws don't predict future results
- Lottery is random - patterns are for entertainment
- Play responsibly
- This is a tool, not a guarantee

## Troubleshooting

### Dashboard won't start?
```bash
source venv/bin/activate
pip install streamlit plotly pandas
streamlit run lottery_dashboard.py
```

### No data found?
```bash
./run_scraper.sh
```

### Want to see more history?
Run the scraper after each draw to build a database over time.

## What Makes This Special?

✨ **Instant Analysis**: No manual calculations needed
✨ **Visual Insights**: See patterns at a glance
✨ **Smart Suggestions**: 4 different strategies to choose from
✨ **Interactive**: Click, zoom, hover for details
✨ **Beautiful**: Clean, modern interface
✨ **Fast**: Instant number generation
✨ **Free**: Open source, no subscription

## Summary

```bash
./run_scraper.sh        # Get data
./start_dashboard.sh    # Analyze & pick numbers
# Copy numbers → Buy ticket → Win? 🎰
```

---

**Ready to pick your winning numbers?**

```bash
./start_dashboard.sh
```

See full guide: [DASHBOARD_GUIDE.md](DASHBOARD_GUIDE.md)

🍀 Good luck! 🎰
