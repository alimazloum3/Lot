# Installation Guide for Ubuntu 24.04+

Ubuntu 24.04 uses "externally-managed" Python environments for safety. Here's how to set up the scraper properly:

## Option 1: Virtual Environment (Recommended)

### Step 1: Install python3-venv
```bash
sudo apt install python3.12-venv
```

### Step 2: Create and activate virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the scraper
```bash
python3 alc_lottery_scraper.py --dry-run
```

### Daily usage:
```bash
# Activate the virtual environment first
source venv/bin/activate

# Then run the scraper
python3 alc_lottery_scraper.py

# When done, deactivate
deactivate
```

---

## Option 2: System Package (Simpler but limited)

Install BeautifulSoup4 using apt:
```bash
sudo apt install python3-bs4
```

Then run directly:
```bash
python3 alc_lottery_scraper.py --dry-run
```

---

## Option 3: Override Protection (Not recommended)

Only if you understand the risks:
```bash
pip install --break-system-packages beautifulsoup4
```

---

## Recommended: Option 1 (Virtual Environment)

This is the cleanest and safest approach. Run these commands:

```bash
sudo apt install python3.12-venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 alc_lottery_scraper.py --dry-run
```

When you see `(venv)` in your prompt, the virtual environment is active.
