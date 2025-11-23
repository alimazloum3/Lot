# 📅 Dashboard Date Picker Guide

## What's New

The **Dashboard v2** now includes an integrated date range picker directly in the sidebar with:

✅ **Collapsible Date Range Section**
✅ **4 Quick Preset Buttons** (Last 7/30/90/365 days)
✅ **Custom Date Selection** (Start & End dates)
✅ **Real-time Data Filtering** (All charts update instantly)
✅ **Date Range Info Display** (Shows selected days and range)

## Launch the New Dashboard

```bash
./start_dashboard_v2.sh
```

Or directly:
```bash
source venv/bin/activate
streamlit run lottery_dashboard_v2.py
```

## Features Overview

### 📍 Sidebar Layout

```
┌─────────────────────────┐
│ Settings                │
├─────────────────────────┤
│ Select Game             │
│ [Lotto MAX ▼]          │
├─────────────────────────┤
│ ✓ Loaded X draws       │
│ (green status)          │
├─────────────────────────┤
│ Latest: YYYY-MM-DD     │
│ (blue info)             │
├─────────────────────────┤
│ [📅 Date Range ▼]      │
│                         │
│ Quick Presets:          │
│ [Last 7]  [Last 30]    │
│ [Last 90] [Last year]  │
│                         │
│ Custom Range:           │
│ Start: [picker]         │
│ End:   [picker]         │
│                         │
│ ┌─────────────────────┐ │
│ │ Selected Range      │ │
│ │ 365 days            │ │
│ │ 2024-01-01 to...    │ │
│ └─────────────────────┘ │
└─────────────────────────┘
```

### 🎯 Quick Presets

Click any button to instantly filter data:

| Button | Date Range |
|--------|------------|
| **Last 7 days** | Today - 7 days → Today |
| **Last 30 days** | Today - 30 days → Today |
| **Last 90 days** | Today - 90 days → Today |
| **Last year** | Today - 365 days → Today |

**Example:**
- Click "Last 30 days"
- Dashboard shows only draws from last month
- All charts, stats, and analysis update instantly

### 📆 Custom Date Selection

For precise date ranges:

1. Expand date picker (click "📅 Date Range")
2. Scroll to "Custom Range" section
3. Select **Start Date** using date picker
4. Select **End Date** using date picker
5. Dashboard updates automatically

**Use Cases:**
- Analyze specific months: Jan 1 to Jan 31
- Quarter analysis: Q1, Q2, Q3, Q4
- Year-over-year: 2024 vs 2023
- Custom periods: Summer draws only

### 📊 Date Range Info

Shows your current selection:

```
┌─────────────────────┐
│ Selected Range      │
│    90 days          │
│ 2024-08-24 to       │
│ 2024-11-22          │
└─────────────────────┘
```

**Displays:**
- Number of days in range
- Start date
- End date

### 🔄 Real-Time Updates

When you change dates, **everything updates instantly**:

✅ **Stats Cards**
- Total Draws (filtered count)
- Average Jackpot (from filtered data)
- Latest Jackpot (most recent in range)
- Date Range (days selected)

✅ **Overview Tab**
- Table shows only draws in range
- Sorted by date (newest first)

✅ **Hot & Cold Tab**
- Frequency analysis on filtered data only
- Hot numbers from selected period
- Cold numbers from selected period

✅ **Patterns Tab**
- Odd/even distribution (filtered)
- High/low splits (filtered)
- Number pairs (filtered)

✅ **Suggestions Tab**
- Generated from filtered data
- More relevant to recent trends

✅ **Simulation Tab**
- Based on selected game (not affected by date)

## Usage Examples

### Example 1: Analyze Last Month

```
1. Launch dashboard: ./start_dashboard_v2.sh
2. Click "📅 Date Range" to expand
3. Click "Last 30 days" button
4. View updated stats and charts
```

**Result:**
- Shows draws from last 30 days only
- Hot numbers from last month
- Patterns from last month
- Generate numbers based on recent trends

### Example 2: Year-over-Year Comparison

**First Period:**
```
1. Expand date picker
2. Start Date: 2023-01-01
3. End Date: 2023-12-31
4. Note hot numbers
```

**Second Period:**
```
1. Start Date: 2024-01-01
2. End Date: 2024-12-31
3. Compare hot numbers
```

**Analysis:**
- Which numbers were hot in 2023?
- Which numbers are hot in 2024?
- Any pattern changes?

### Example 3: Summer vs Winter

**Summer (June-August):**
```
Start: 2024-06-01
End: 2024-08-31
```

**Winter (Dec-Feb):**
```
Start: 2023-12-01
End: 2024-02-28
```

**Compare:**
- Seasonal patterns?
- Different hot numbers?

### Example 4: Last 7 Days for Fresh Picks

```
1. Click "Last 7 days"
2. Go to "Suggestions" tab
3. Select "Hot" strategy
4. Generate numbers
```

**Result:**
- Numbers based on very recent draws
- Current trends
- Fresh picks for tonight

## Tips & Best Practices

### ✅ Do:

**1. Start with Quick Presets**
- Easy to use
- Common time periods
- Instant updates

**2. Use Custom Dates for Analysis**
- Compare specific periods
- Quarter-by-quarter analysis
- Seasonal trends

**3. Combine with Strategies**
- Filter to last month
- Generate "Balanced" suggestions
- Based on recent trends

**4. Check Date Range Info**
- Verify you selected correct period
- See exact dates
- Know how many draws included

**5. Use Different Ranges for Different Tabs**
- Last 7 days → Suggestions
- Last year → Patterns
- All time → Historical trends

### ⚠️ Don't:

**1. Select Empty Ranges**
- If you see "No draws found"
- Adjust date selection
- Ensure data exists for period

**2. Forget Date Context**
- Remember: more data = better patterns
- Very short ranges = less reliable stats
- Balance recency vs sample size

**3. Ignore the Info Box**
- Shows exactly what's selected
- Verify days count
- Check date range

## Understanding the Data

### Filtered vs Total Data

**Total Data:**
- All draws in database
- Complete history
- Shown when no filter applied

**Filtered Data:**
- Only draws in selected range
- Subset of total
- Updates all analysis

### Stats Calculation

**Total Draws:** Count of draws in range
**Avg Jackpot:** Mean of jackpots in range
**Latest Jackpot:** Most recent draw in range
**Date Range:** Days between start and end

**Example:**
```
Last 30 days selected:
- Total Draws: 8 (4 per week × 4 weeks, roughly)
- Avg Jackpot: Average of those 8 draws
- Latest Jackpot: Most recent of the 8
- Date Range: 30 days
```

### Hot/Cold Numbers

**Changes with date range!**

**All-time hot:** Numbers frequent over entire history
**Last month hot:** Numbers frequent in last 30 days

**These can be different!**

Example:
- Number 7 might be all-time hot
- But cold in last month
- Use recent range for fresh picks

## Troubleshooting

### "No draws found for the selected date range"

**Cause:** Selected range has no data

**Solutions:**
1. Click a quick preset button
2. Widen the date range
3. Check if data exists for that period
4. Run collector: `./auto_collector.sh`

### Dashboard not updating

**Cause:** Streamlit caching

**Solution:**
1. Click date input again
2. Or click "Rerun" button (top-right)
3. Or refresh browser

### Dates won't change

**Cause:** Min/max limits

**Solution:**
- Can only select dates where data exists
- Check status box for available range
- Collect more data to extend range

### Wrong data showing

**Verify:**
1. Check "Loaded X draws" count
2. Check "Latest" date
3. Check "Selected Range" info box
4. Ensure dates are what you intended

## Advanced Usage

### Batch Analysis

**Script for multiple periods:**
```python
periods = [
    ('2024-01-01', '2024-03-31', 'Q1'),
    ('2024-04-01', '2024-06-30', 'Q2'),
    ('2024-07-01', '2024-09-30', 'Q3'),
    ('2024-10-01', '2024-12-31', 'Q4'),
]

for start, end, name in periods:
    # Set dates in dashboard
    # Export hot numbers
    # Save to file
```

### Export Filtered Data

**Using CLI:**
```bash
# Export last month
python3 lottery_cli.py export --game max \
  --period last-month --format csv

# Then view in dashboard
./start_dashboard_v2.sh
```

### Compare Strategies by Period

**Recent (Last 7 days):**
- Use "Hot" strategy
- Fresh trending numbers

**Medium (Last 90 days):**
- Use "Balanced" strategy
- Mix of patterns

**Long-term (Last year):**
- Use "Balanced" or "Cold" strategy
- Statistical equilibrium

## Keyboard Shortcuts

**In dashboard:**
- `R` - Rerun/refresh
- `C` - Clear cache
- `ESC` - Close dialogs

**Date pickers:**
- Arrow keys - Navigate dates
- `Tab` - Switch between inputs
- `Enter` - Confirm selection

## Technical Details

### Data Filtering

**Method:** Pandas date filtering
```python
filtered = df[
    (df['draw_date'] >= start_date) &
    (df['draw_date'] <= end_date)
]
```

**Performance:** Instant for 100s of draws

### State Management

**Session state variables:**
- `start_date` - Selected start
- `end_date` - Selected end
- `show_date_picker` - Expanded/collapsed
- `suggestions` - Generated numbers
- `simulation` - Simulation results

**Persistent across interactions**

### Date Calculations

**Days difference:**
```python
days = (end_date - start_date).days
```

**Quick presets:**
```python
end = today
start = today - timedelta(days=N)
```

## Comparison: v1 vs v2

### Original Dashboard (v1)

**Features:**
- Fixed date range (all data)
- No filtering
- Static analysis
- Launch: `./start_dashboard.sh`

**Use for:**
- Complete historical view
- All-time analysis
- Stable version

### New Dashboard (v2)

**Features:**
- ✅ Date range picker
- ✅ Quick presets
- ✅ Custom dates
- ✅ Real-time filtering
- Launch: `./start_dashboard_v2.sh`

**Use for:**
- Period analysis
- Recent trends
- Comparisons
- Flexible filtering

**Both versions available!**

## Summary

### Quick Start

```bash
# 1. Launch v2 dashboard
./start_dashboard_v2.sh

# 2. Click "📅 Date Range"
# 3. Click "Last 30 days"
# 4. Analyze filtered data!
```

### Key Benefits

✅ **Flexible Analysis** - Any time period
✅ **Recent Trends** - Focus on latest draws
✅ **Comparisons** - Period vs period
✅ **Better Predictions** - Current patterns
✅ **Easy to Use** - Click and filter

### Remember

- Dashboard v1 still available (all-time view)
- Dashboard v2 adds date filtering
- All analysis updates with date range
- Use quick presets for convenience
- Use custom dates for precision

🎰 **Happy analyzing!** 🍀

---

**Need help?**
- Check [DASHBOARD_GUIDE.md](DASHBOARD_GUIDE.md) for general dashboard features
- See [COMPLETE_SYSTEM_GUIDE.md](COMPLETE_SYSTEM_GUIDE.md) for full system overview
