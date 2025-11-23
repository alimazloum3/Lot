# 🎰 START HERE - ALC Lottery Project

## What Is This?

A complete lottery analysis system with:
1. **Data Scraper** - Gets latest lottery results from ALC
2. **Interactive Dashboard** - Analyzes data and suggests winning numbers

## Quick Start (3 Commands)

```bash
# 1. Setup (one-time only)
./setup_venv.sh

# 2. Get lottery data
./run_scraper.sh

# 3. Launch dashboard and pick numbers!
./start_dashboard.sh
```

**Dashboard opens at:** `http://localhost:8501`

## What Can You Do?

### 🎯 Main Feature: Number Suggestions
- Generate lottery number combinations
- 4 smart strategies (Hot, Cold, Balanced, Random)
- Get 1-10 sets of numbers instantly
- Beautiful visual display

### 📊 Data Analysis
- Hot & cold number tracking
- Frequency analysis with charts
- Pattern identification (odd/even, high/low)
- Common number pairs

### 🎲 Simulations
- Monte Carlo lottery simulations
- Probability distributions
- Statistical validation

## Your Workflow

```
Get Data → Analyze → Pick Numbers → Buy Ticket
   ↓           ↓          ↓             ↓
./run     ./start   "Suggestions"   Good Luck!
scraper   dashboard     Tab           🍀
```

## File Guide

### 🚀 Scripts (Just Run These)
- `./setup_venv.sh` - First-time setup
- `./run_scraper.sh` - Get latest lottery data
- `./start_dashboard.sh` - Launch analysis dashboard

### 📚 Read These First
- **[QUICK_START.md](QUICK_START.md)** - Fast instructions
- **[DASHBOARD_README.md](DASHBOARD_README.md)** - Dashboard overview
- **[DASHBOARD_GUIDE.md](DASHBOARD_GUIDE.md)** - Complete guide

### 📖 Reference Docs
- [README.md](README.md) - Scraper documentation
- [INDEX.md](INDEX.md) - Full file index
- [CURRENT_STATUS.md](CURRENT_STATUS.md) - Current limitations

## Example Session

```bash
$ ./run_scraper.sh
✓ Scraped Lotto MAX: 2025-11-21 ($50M jackpot)
✓ Scraped Lotto 6/49: 2025-11-22 ($5M jackpot)

$ ./start_dashboard.sh
Opening browser at http://localhost:8501...

# In browser:
# 1. Click "Suggestions" tab
# 2. Select "Balanced" strategy
# 3. Click "Generate Suggestions"
# 4. Get 5 sets of lucky numbers!

Your Numbers:
Set 1: 7, 12, 23, 31, 38, 42, 49 + Bonus 15
Set 2: 3, 8, 19, 27, 35, 41, 47 + Bonus 22
...

# Copy numbers → Buy ticket → Win! 🎰
```

## Dashboard Features

### Tab 1: 📊 Overview
Recent draws, statistics, jackpot history

### Tab 2: 🔥 Hot & Cold Numbers
Most/least frequent numbers with charts

### Tab 3: 📈 Patterns
Odd/even, high/low, number pairs

### Tab 4: 🎯 Suggestions ⭐ MAIN FEATURE
**Generate number combinations here!**
- Choose strategy
- Get instant suggestions
- Copy to your ticket

### Tab 5: 🎲 Simulation
Run Monte Carlo simulations

## Current Data

```bash
$ cat lottery_data/lotto_max.json | grep draw_date
"draw_date": "2025-11-21"

$ cat lottery_data/lotto_649.json | grep draw_date  
"draw_date": "2025-11-22"
```

You have real lottery data already! 🎉

## Build More History

Run after each draw to build a database:
```bash
# Lotto MAX: Tuesday & Friday nights
# Lotto 6/49: Wednesday & Saturday nights
./run_scraper.sh
```

## Important Notes

✅ Scraper works perfectly
✅ Dashboard fully functional
✅ Real data already collected
⚠️ Only gets latest draw per scrape
⚠️ Run regularly to build history

## Need Help?

### Quick Fixes
```bash
# Scraper issues
./validate_setup.py

# Dashboard won't start
source venv/bin/activate
pip install streamlit plotly pandas

# No data
./run_scraper.sh
```

### Documentation
- Problems with scraper? → [README.md](README.md)
- Dashboard questions? → [DASHBOARD_GUIDE.md](DASHBOARD_GUIDE.md)
- Quick reference? → [QUICK_START.md](QUICK_START.md)

## Disclaimer

⚠️ **Important:**
- Lottery is random chance
- Past results don't predict future
- This is for entertainment and informed selection
- Play responsibly
- No guarantees of winning

## Ready? Let's Go!

```bash
# If first time:
./setup_venv.sh

# Launch dashboard:
./start_dashboard.sh
```

**Pick your winning numbers!** 🎰🍀

---

*Full docs: [INDEX.md](INDEX.md) | Quick guide: [QUICK_START.md](QUICK_START.md)*
