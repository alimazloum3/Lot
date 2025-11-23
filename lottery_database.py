#!/usr/bin/env python3
"""
Lottery Database Manager

Manages historical lottery data with date range filtering, merging, and export.
"""

import json
import csv
import argparse
from pathlib import Path
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import sys


class LotteryDatabase:
    """Manages lottery historical data."""

    def __init__(self, data_dir: str = "lottery_data"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)

        self.db_file_max = self.data_dir / "historical_lotto_max.json"
        self.db_file_649 = self.data_dir / "historical_lotto_649.json"

    def add_draw(self, game: str, draw: Dict) -> bool:
        """
        Add a new draw to the historical database.

        Args:
            game: "Lotto MAX" or "Lotto 6/49"
            draw: Draw data dictionary

        Returns:
            True if draw was added, False if it already exists
        """
        db_file = self.db_file_max if "MAX" in game else self.db_file_649

        # Load existing data
        db_data = self._load_database(db_file, game)

        # Check if draw already exists
        draw_date = draw['draw_date']
        existing_dates = {d['draw_date'] for d in db_data['draws']}

        if draw_date in existing_dates:
            return False  # Already exists

        # Add new draw
        db_data['draws'].append(draw)

        # Sort by date (newest first)
        db_data['draws'].sort(key=lambda x: x['draw_date'], reverse=True)

        # Update metadata
        db_data['total_draws'] = len(db_data['draws'])
        db_data['last_updated'] = datetime.now().isoformat()
        if db_data['draws']:
            db_data['date_range'] = {
                'earliest': db_data['draws'][-1]['draw_date'],
                'latest': db_data['draws'][0]['draw_date']
            }

        # Save
        self._save_database(db_file, db_data)
        return True

    def import_from_scraper(self, scraper_file: Path) -> int:
        """
        Import draws from scraper output file.

        Args:
            scraper_file: Path to JSON file from scraper

        Returns:
            Number of new draws added
        """
        with open(scraper_file, 'r') as f:
            data = json.load(f)

        game = data['lottery_type']
        added_count = 0

        for draw in data['draws']:
            if self.add_draw(game, draw):
                added_count += 1

        return added_count

    def filter_by_date_range(
        self,
        game: str,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None
    ) -> List[Dict]:
        """
        Filter draws by date range.

        Args:
            game: "Lotto MAX" or "Lotto 6/49"
            start_date: Start date (YYYY-MM-DD), None for no limit
            end_date: End date (YYYY-MM-DD), None for no limit

        Returns:
            List of draws in date range
        """
        db_file = self.db_file_max if "MAX" in game else self.db_file_649
        db_data = self._load_database(db_file, game)

        filtered = db_data['draws']

        if start_date:
            filtered = [d for d in filtered if d['draw_date'] >= start_date]

        if end_date:
            filtered = [d for d in filtered if d['draw_date'] <= end_date]

        return filtered

    def filter_by_period(self, game: str, period: str) -> List[Dict]:
        """
        Filter draws by predefined period.

        Args:
            game: "Lotto MAX" or "Lotto 6/49"
            period: Period string (last-week, last-month, last-year, etc.)

        Returns:
            List of draws in period
        """
        today = datetime.now().date()

        period_map = {
            'last-week': 7,
            'last-month': 30,
            'last-3-months': 90,
            'last-6-months': 180,
            'last-year': 365,
            'last-2-years': 730,
        }

        if period == 'all-time':
            return self.filter_by_date_range(game)

        if period not in period_map:
            raise ValueError(f"Unknown period: {period}")

        days = period_map[period]
        start_date = (today - timedelta(days=days)).strftime('%Y-%m-%d')

        return self.filter_by_date_range(game, start_date=start_date)

    def export_filtered(
        self,
        game: str,
        draws: List[Dict],
        output_file: Path,
        format: str = 'json'
    ) -> None:
        """
        Export filtered draws to file.

        Args:
            game: Game name
            draws: List of draws to export
            output_file: Output file path
            format: 'json' or 'csv'
        """
        if format == 'json':
            data = {
                'lottery_type': game,
                'exported_at': datetime.now().isoformat(),
                'total_draws': len(draws),
                'draws': draws
            }

            if draws:
                data['date_range'] = {
                    'earliest': draws[-1]['draw_date'],
                    'latest': draws[0]['draw_date']
                }

            with open(output_file, 'w') as f:
                json.dump(data, f, indent=2)

        elif format == 'csv':
            with open(output_file, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['Draw Date', 'Main Numbers', 'Bonus Number', 'Jackpot'])

                for draw in draws:
                    writer.writerow([
                        draw['draw_date'],
                        ','.join(map(str, draw['main_numbers'])),
                        draw.get('bonus_number', ''),
                        draw.get('jackpot_amount', '')
                    ])

    def get_stats(self, game: str) -> Dict:
        """Get statistics about the database."""
        db_file = self.db_file_max if "MAX" in game else self.db_file_649
        db_data = self._load_database(db_file, game)

        stats = {
            'game': game,
            'total_draws': db_data['total_draws'],
            'date_range': db_data.get('date_range'),
            'last_updated': db_data.get('last_updated'),
            'database_file': str(db_file)
        }

        return stats

    def _load_database(self, db_file: Path, game: str) -> Dict:
        """Load database file or create new one."""
        if db_file.exists():
            with open(db_file, 'r') as f:
                return json.load(f)
        else:
            return {
                'lottery_type': game,
                'total_draws': 0,
                'draws': [],
                'created_at': datetime.now().isoformat()
            }

    def _save_database(self, db_file: Path, data: Dict) -> None:
        """Save database to file."""
        with open(db_file, 'w') as f:
            json.dump(data, f, indent=2)


def main():
    """CLI interface for lottery database."""
    parser = argparse.ArgumentParser(
        description='Lottery Database Manager - Filter and export historical data'
    )

    subparsers = parser.add_subparsers(dest='command', help='Commands')

    # Import command
    import_parser = subparsers.add_parser('import', help='Import from scraper output')
    import_parser.add_argument('file', help='JSON file from scraper')

    # Filter command
    filter_parser = subparsers.add_parser('filter', help='Filter and export by date range')
    filter_parser.add_argument('--game', required=True, choices=['max', '649'], help='Game to filter')
    filter_parser.add_argument('--start-date', help='Start date (YYYY-MM-DD)')
    filter_parser.add_argument('--end-date', help='End date (YYYY-MM-DD)')
    filter_parser.add_argument('--period', help='Period (last-week, last-month, last-year, etc.)')
    filter_parser.add_argument('--output', required=True, help='Output file')
    filter_parser.add_argument('--format', choices=['json', 'csv'], default='json', help='Output format')

    # Stats command
    stats_parser = subparsers.add_parser('stats', help='Show database statistics')
    stats_parser.add_argument('--game', choices=['max', '649', 'all'], default='all', help='Game to show stats for')

    args = parser.parse_args()

    db = LotteryDatabase()

    if args.command == 'import':
        added = db.import_from_scraper(Path(args.file))
        print(f"✓ Imported {added} new draws")

    elif args.command == 'filter':
        game = "Lotto MAX" if args.game == 'max' else "Lotto 6/49"

        if args.period:
            draws = db.filter_by_period(game, args.period)
        else:
            draws = db.filter_by_date_range(game, args.start_date, args.end_date)

        output_path = Path(args.output)
        db.export_filtered(game, draws, output_path, args.format)

        print(f"✓ Exported {len(draws)} draws to {output_path}")
        if draws:
            print(f"  Date range: {draws[-1]['draw_date']} to {draws[0]['draw_date']}")

    elif args.command == 'stats':
        games = ['max', '649'] if args.game == 'all' else [args.game]

        for game_code in games:
            game = "Lotto MAX" if game_code == 'max' else "Lotto 6/49"
            stats = db.get_stats(game)

            print(f"\n{game}:")
            print(f"  Total draws: {stats['total_draws']}")
            if stats.get('date_range'):
                print(f"  Date range: {stats['date_range']['earliest']} to {stats['date_range']['latest']}")
            if stats.get('last_updated'):
                print(f"  Last updated: {stats['last_updated']}")

    else:
        parser.print_help()


if __name__ == '__main__':
    main()
