#!/usr/bin/env python3
"""
Enhanced Lottery CLI with Date Range Selection

Provides comprehensive CLI interface for lottery data collection and management.
"""

import argparse
import sys
from pathlib import Path
from datetime import datetime, timedelta
from lottery_database import LotteryDatabase
import subprocess


class LotteryCLI:
    """Interactive CLI for lottery operations."""

    def __init__(self):
        self.db = LotteryDatabase()

    def run_interactive(self):
        """Run interactive mode."""
        print("=" * 60)
        print("  ALC Lottery Data Manager - Interactive Mode")
        print("=" * 60)
        print()

        # Step 1: Select operation
        print("What would you like to do?")
        print("1. Collect new lottery data")
        print("2. Export data by date range")
        print("3. View database statistics")
        print("4. Setup automated collection")
        print("5. Exit")
        print()

        choice = input("Enter choice (1-5): ").strip()

        if choice == '1':
            self._interactive_collect()
        elif choice == '2':
            self._interactive_export()
        elif choice == '3':
            self._interactive_stats()
        elif choice == '4':
            self._interactive_setup_scheduler()
        elif choice == '5':
            print("Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice!")
            sys.exit(1)

    def _interactive_collect(self):
        """Interactive data collection."""
        print("\n--- Collect Lottery Data ---\n")

        # Select game
        print("Select lottery game:")
        print("1. Lotto MAX")
        print("2. Lotto 6/49")
        print("3. Both")
        game_choice = input("Enter choice (1-3): ").strip()

        game_map = {'1': 'max', '2': '649', '3': 'all'}
        game = game_map.get(game_choice, 'all')

        print("\nCollecting data...")
        result = subprocess.run(
            ['./auto_collector.sh', '--games', game],
            capture_output=False
        )

        if result.returncode == 0:
            print("\n✓ Collection complete!")
        else:
            print("\n✗ Collection failed!")

    def _interactive_export(self):
        """Interactive data export."""
        print("\n--- Export Data by Date Range ---\n")

        # Select game
        print("Select lottery game:")
        print("1. Lotto MAX")
        print("2. Lotto 6/49")
        game_choice = input("Enter choice (1-2): ").strip()

        game_code = 'max' if game_choice == '1' else '649'
        game_name = "Lotto MAX" if game_choice == '1' else "Lotto 6/49"

        # Select date method
        print("\nHow would you like to select the date range?")
        print("1. Predefined period (last week, month, year, etc.)")
        print("2. Specific date range (YYYY-MM-DD to YYYY-MM-DD)")
        print("3. All available data")
        date_choice = input("Enter choice (1-3): ").strip()

        draws = []

        if date_choice == '1':
            # Predefined period
            print("\nSelect period:")
            periods = [
                'last-week', 'last-month', 'last-3-months',
                'last-6-months', 'last-year', 'last-2-years'
            ]
            for i, period in enumerate(periods, 1):
                print(f"{i}. {period}")

            period_choice = input(f"Enter choice (1-{len(periods)}): ").strip()
            try:
                period = periods[int(period_choice) - 1]
                draws = self.db.filter_by_period(game_name, period)
            except (IndexError, ValueError):
                print("Invalid choice!")
                return

        elif date_choice == '2':
            # Specific dates
            start_date = input("Enter start date (YYYY-MM-DD): ").strip()
            end_date = input("Enter end date (YYYY-MM-DD): ").strip()

            try:
                # Validate dates
                datetime.strptime(start_date, '%Y-%m-%d')
                datetime.strptime(end_date, '%Y-%m-%d')
                draws = self.db.filter_by_date_range(game_name, start_date, end_date)
            except ValueError:
                print("Invalid date format!")
                return

        elif date_choice == '3':
            # All data
            draws = self.db.filter_by_date_range(game_name)

        else:
            print("Invalid choice!")
            return

        if not draws:
            print("\nNo draws found for the selected range!")
            return

        # Select format
        print(f"\nFound {len(draws)} draws")
        print("Select export format:")
        print("1. JSON")
        print("2. CSV")
        print("3. Both")
        format_choice = input("Enter choice (1-3): ").strip()

        formats = []
        if format_choice in ['1', '3']:
            formats.append('json')
        if format_choice in ['2', '3']:
            formats.append('csv')

        # Generate filename
        date_suffix = ""
        if draws:
            if len(draws) == 1:
                date_suffix = f"_{draws[0]['draw_date']}"
            else:
                date_suffix = f"_{draws[-1]['draw_date']}_to_{draws[0]['draw_date']}"

        # Export
        for fmt in formats:
            filename = f"lottery_export_{game_code}{date_suffix}.{fmt}"
            output_path = Path('exports') / filename
            output_path.parent.mkdir(exist_ok=True)

            self.db.export_filtered(game_name, draws, output_path, fmt)
            print(f"✓ Exported to {output_path}")

    def _interactive_stats(self):
        """Interactive stats display."""
        print("\n--- Database Statistics ---\n")

        for game_code in ['max', '649']:
            game_name = "Lotto MAX" if game_code == 'max' else "Lotto 6/49"
            stats = self.db.get_stats(game_name)

            print(f"{game_name}:")
            print(f"  Total draws: {stats['total_draws']}")
            if stats.get('date_range'):
                print(f"  Date range: {stats['date_range']['earliest']} to {stats['date_range']['latest']}")
            if stats.get('last_updated'):
                updated = datetime.fromisoformat(stats['last_updated'])
                print(f"  Last updated: {updated.strftime('%Y-%m-%d %H:%M:%S')}")
            print()

    def _interactive_setup_scheduler(self):
        """Interactive scheduler setup."""
        print("\n--- Setup Automated Collection ---\n")
        print("This will configure cron jobs to automatically collect")
        print("lottery data after each draw.")
        print()

        confirm = input("Continue? (yes/no): ").strip().lower()
        if confirm == 'yes':
            subprocess.run(['./setup_scheduler.sh'])
        else:
            print("Cancelled")


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='ALC Lottery Data Manager with Date Range Selection',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  # Interactive mode
  %(prog)s --interactive

  # Collect latest data
  %(prog)s collect --game max

  # Export last month
  %(prog)s export --game 649 --period last-month --format csv

  # Export specific date range
  %(prog)s export --game max --start-date 2024-01-01 --end-date 2024-12-31

  # View statistics
  %(prog)s stats

  # Setup automated collection
  %(prog)s setup-scheduler
        '''
    )

    parser.add_argument(
        '--interactive', '-i',
        action='store_true',
        help='Run in interactive mode'
    )

    subparsers = parser.add_subparsers(dest='command', help='Commands')

    # Collect command
    collect_parser = subparsers.add_parser('collect', help='Collect latest lottery data')
    collect_parser.add_argument(
        '--game',
        choices=['max', '649', 'all'],
        default='all',
        help='Game to collect'
    )

    # Export command
    export_parser = subparsers.add_parser('export', help='Export data by date range')
    export_parser.add_argument(
        '--game',
        required=True,
        choices=['max', '649'],
        help='Game to export'
    )

    date_group = export_parser.add_mutually_exclusive_group(required=True)
    date_group.add_argument(
        '--period',
        choices=['last-week', 'last-month', 'last-3-months', 'last-6-months',
                 'last-year', 'last-2-years', 'all-time'],
        help='Predefined period'
    )
    date_group.add_argument(
        '--date-range',
        nargs=2,
        metavar=('START', 'END'),
        help='Specific date range (YYYY-MM-DD YYYY-MM-DD)'
    )

    export_parser.add_argument(
        '--format',
        choices=['json', 'csv', 'both'],
        default='json',
        help='Export format'
    )
    export_parser.add_argument(
        '--output',
        help='Output file (default: auto-generated)'
    )
    export_parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Show what would be exported without saving'
    )

    # Stats command
    subparsers.add_parser('stats', help='Show database statistics')

    # Setup scheduler command
    subparsers.add_parser('setup-scheduler', help='Setup automated data collection')

    args = parser.parse_args()

    cli = LotteryCLI()

    # Interactive mode
    if args.interactive:
        cli.run_interactive()
        return

    # Command mode
    if args.command == 'collect':
        result = subprocess.run(['./auto_collector.sh', '--games', args.game])
        sys.exit(result.returncode)

    elif args.command == 'export':
        game_name = "Lotto MAX" if args.game == 'max' else "Lotto 6/49"

        # Get draws
        if args.period:
            draws = cli.db.filter_by_period(game_name, args.period)
        elif args.date_range:
            draws = cli.db.filter_by_date_range(
                game_name,
                args.date_range[0],
                args.date_range[1]
            )

        if not draws:
            print("No draws found for the selected range!")
            sys.exit(1)

        print(f"Found {len(draws)} draws")

        if args.dry_run:
            print(f"Date range: {draws[-1]['draw_date']} to {draws[0]['draw_date']}")
            print("Dry run - no files created")
            return

        # Determine output filename
        if args.output:
            output_base = Path(args.output)
        else:
            date_suffix = f"_{draws[-1]['draw_date']}_to_{draws[0]['draw_date']}"
            output_base = Path('exports') / f"lottery_{args.game}{date_suffix}"

        output_base.parent.mkdir(exist_ok=True)

        # Export
        formats = ['json', 'csv'] if args.format == 'both' else [args.format]
        for fmt in formats:
            output_file = output_base.with_suffix(f'.{fmt}')
            cli.db.export_filtered(game_name, draws, output_file, fmt)
            print(f"✓ Exported to {output_file}")

    elif args.command == 'stats':
        for game_code in ['max', '649']:
            game_name = "Lotto MAX" if game_code == 'max' else "Lotto 6/49"
            stats = cli.db.get_stats(game_name)

            print(f"\n{game_name}:")
            print(f"  Total draws: {stats['total_draws']}")
            if stats.get('date_range'):
                print(f"  Date range: {stats['date_range']['earliest']} to {stats['date_range']['latest']}")
            if stats.get('last_updated'):
                print(f"  Last updated: {stats['last_updated']}")

    elif args.command == 'setup-scheduler':
        subprocess.run(['./setup_scheduler.sh'])

    else:
        parser.print_help()


if __name__ == '__main__':
    main()
