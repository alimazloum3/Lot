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
    print("")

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
    print("")
    print(f"✓ Generated {len(six49_draws)} Lotto 6/49 draws")
    print(f"  Date range: {six49_draws[-1]['draw_date']} to {six49_draws[0]['draw_date']}")
    print("")
    print("=" * 60)
    print("Mock data saved to lottery_data/")
    print("")
    print("⚠️  IMPORTANT: This is SYNTHETIC data for TESTING ONLY")
    print("   Not real lottery results!")
    print("")
    print("You can now test the dashboard with historical date ranges:")
    print("  ./start_dashboard_v2.sh")
    print("")
    print("To replace with real data later:")
    print("  ./auto_collector.sh")
    print("=" * 60)

if __name__ == '__main__':
    main()
