#!/bin/bash
# Launch the lottery analysis dashboard v2 with date picker

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found!"
    echo "Run: ./setup_venv.sh"
    exit 1
fi

# Activate venv
source venv/bin/activate

# Check if streamlit is installed
if ! python3 -c "import streamlit" 2>/dev/null; then
    echo "Installing dashboard dependencies..."
    pip install streamlit plotly pandas
fi

# Launch dashboard
echo "Starting lottery analysis dashboard v2 (with date picker)..."
echo "Opening in your browser at http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the dashboard"
echo ""

streamlit run lottery_dashboard_v2.py
