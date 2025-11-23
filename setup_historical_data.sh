#!/bin/bash
# Setup Historical Data - Interactive Helper

echo "============================================================"
echo "  Lottery Dashboard - Historical Data Setup"
echo "============================================================"
echo ""
echo "CURRENT SITUATION:"
echo "  - You have only 1 draw per game (latest from ALC website)"
echo "  - ALC website does NOT provide historical data"
echo "  - Date picker works but shows only recent draws"
echo ""
echo "SOLUTIONS AVAILABLE:"
echo ""
echo "1. Generate Mock Data (TESTING ONLY)"
echo "   - Creates ~1 year of synthetic lottery data"
echo "   - Use this to TEST dashboard features immediately"
echo "   - NOT real lottery results"
echo "   - Instant (takes 1 second)"
echo ""
echo "2. Start Automated Collection (REAL DATA)"
echo "   - Collects real draws after each lottery drawing"
echo "   - Builds historical database over time"
echo "   - 100% authentic official results"
echo "   - Takes weeks/months to build history"
echo ""
echo "3. Both (Recommended)"
echo "   - Generate mock data now for testing"
echo "   - Setup automated collection for real data"
echo "   - Replace mock data as real data accumulates"
echo ""
echo "4. Exit"
echo ""

read -p "Enter choice (1-4): " choice

case $choice in
    1)
        echo ""
        echo "Generating mock data for testing..."
        python3 generate_mock_data.py
        echo ""
        read -p "Launch dashboard now? (y/n): " launch
        if [ "$launch" = "y" ]; then
            ./start_dashboard_v2.sh
        fi
        ;;
    2)
        echo ""
        echo "Setting up automated collection..."
        ./setup_scheduler.sh
        echo ""
        echo "Running first collection..."
        ./auto_collector.sh
        echo ""
        python3 lottery_cli.py stats
        echo ""
        echo "Automated collection is now active!"
        echo "Database will grow with each draw (2x per week per game)"
        ;;
    3)
        echo ""
        echo "Step 1: Generating mock data for immediate testing..."
        python3 generate_mock_data.py
        echo ""
        echo "Step 2: Setting up automated collection for real data..."
        ./setup_scheduler.sh
        echo ""
        echo "Step 3: Running first real data collection..."
        ./auto_collector.sh
        echo ""
        echo "✓ Setup complete!"
        echo ""
        echo "You can now:"
        echo "  - Test dashboard with mock data immediately"
        echo "  - Real data will accumulate over time"
        echo "  - Mock data will be replaced as real data grows"
        echo ""
        read -p "Launch dashboard now? (y/n): " launch
        if [ "$launch" = "y" ]; then
            ./start_dashboard_v2.sh
        fi
        ;;
    4)
        echo "Exiting..."
        exit 0
        ;;
    *)
        echo "Invalid choice!"
        exit 1
        ;;
esac

echo ""
echo "For more information, see: HISTORICAL_DATA_SOLUTION.md"
