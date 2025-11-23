# ⚡ Quick Start Guide

## 🎯 What You Want to Do?

### Option 1: "I want to pick lottery numbers NOW!"

```bash
./start_dashboard.sh
```

1. Dashboard opens in browser
2. Go to "Suggestions" tab
3. Click "Generate Suggestions"
4. Copy your lucky numbers!

**That's it!** 🎰

---

### Option 2: "I want fresh lottery data first"

```bash
# Get latest results
./run_scraper.sh

# Then launch dashboard
./start_dashboard.sh
```

---

### Option 3: "First time setup"

```bash
# Complete setup (one-time)
./setup_venv.sh

# Get lottery data
./run_scraper.sh

# Launch dashboard
./start_dashboard.sh
```

---

## 📋 Complete Workflow

### Daily Lottery Routine:

```bash
# 1. Get latest lottery results (after draw nights)
./run_scraper.sh

# 2. Analyze and pick numbers
./start_dashboard.sh

# 3. In browser:
#    - Go to "Suggestions" tab
#    - Select "Balanced" strategy
#    - Generate 5 sets
#    - Pick your favorite!

# 4. Buy ticket with those numbers

# 5. Check results next draw
#    (Repeat from step 1)
```

---

## 🎰 Dashboard Features

### 📊 Overview
- Recent winning numbers
- Jackpot history
- Quick statistics

### 🔥 Hot & Cold
- Most frequent numbers
- Least frequent numbers
- Bonus number analysis

### 📈 Patterns
- Odd/even distribution
- High/low split
- Common number pairs

### 🎯 Suggestions ⭐
**THIS IS THE MAIN FEATURE!**
- Generate 1-10 number combinations
- 4 strategies: Hot, Cold, Balanced, Random
- Beautiful number display
- Ready to copy to your ticket

### 🎲 Simulation
- Monte Carlo simulations
- Probability distributions
- Statistical validation

---

## 🚀 Super Quick Commands

```bash
# Everything in one line
./run_scraper.sh && ./start_dashboard.sh

# Just dashboard
./start_dashboard.sh

# Just scrape
./run_scraper.sh

# Setup (first time only)
./setup_venv.sh
```

---

## 📂 Project Structure

```
lot/
├── 🎰 lottery_dashboard.py      # Dashboard app
├── 🕷️  alc_lottery_scraper.py   # Data scraper
├── 📁 lottery_data/             # Your data
│   ├── lotto_max.json
│   └── lotto_649.json
└── 📚 Documentation/
    ├── DASHBOARD_README.md      # Dashboard overview
    ├── DASHBOARD_GUIDE.md       # Detailed guide
    ├── README.md                # Scraper docs
    └── This file
```

---

## 🎯 Example: Picking Numbers for Tonight

```bash
# Terminal commands:
./run_scraper.sh           # Get latest data
./start_dashboard.sh       # Open dashboard

# In browser:
1. Select your game (Lotto MAX or 6/49)
2. Click "Suggestions" tab
3. Choose "Balanced" strategy
4. Set "5 suggestions"
5. Click "Generate Suggestions"

# Result: 5 sets of lucky numbers!
Set 1: 7, 12, 23, 31, 38, 42, 49 + Bonus 15
Set 2: 3, 8, 19, 27, 35, 41, 47 + Bonus 22
...

# Pick one set, buy your ticket, good luck! 🍀
```

---

## 💡 Pro Tips

### Tip 1: Build History
Run scraper after each draw to build a historical database:
```bash
# Add to crontab for automation
0 22 * * 2,5 cd ~/lot && ./run_scraper.sh --games max
0 22 * * 3,6 cd ~/lot && ./run_scraper.sh --games 649
```

### Tip 2: Try Multiple Strategies
Generate numbers with different strategies:
- 2 sets "Balanced"
- 1 set "Hot"
- 1 set "Cold"
- 1 set "Random"

Pick the one that "feels lucky"!

### Tip 3: Track Your Results
Keep a journal:
- Date
- Numbers picked
- Strategy used
- Numbers that won
- How many matched

Over time, see what works for you!

---

## 🆘 Troubleshooting

### "Command not found"
```bash
chmod +x *.sh
./setup_venv.sh
```

### "No lottery data found"
```bash
./run_scraper.sh
```

### "Dashboard won't start"
```bash
source venv/bin/activate
pip install streamlit plotly pandas
streamlit run lottery_dashboard.py
```

---

## 📚 Full Documentation

- **[DASHBOARD_README.md](DASHBOARD_README.md)** - Dashboard overview
- **[DASHBOARD_GUIDE.md](DASHBOARD_GUIDE.md)** - Complete dashboard guide
- **[README.md](README.md)** - Scraper documentation
- **[USAGE_EXAMPLES.md](USAGE_EXAMPLES.md)** - Advanced examples
- **[INDEX.md](INDEX.md)** - Full project index

---

## ⚠️ Important Reminder

- 🎰 Lottery is random chance
- 📊 Past results don't predict future
- 🎯 This tool helps you make informed picks
- 💰 Play responsibly
- 🍀 Have fun!

---

## 🎉 You're Ready!

```bash
./start_dashboard.sh
```

**Pick your numbers and good luck!** 🍀🎰

---

*Questions? Check the full guides or run `./run_scraper.sh --help`*
