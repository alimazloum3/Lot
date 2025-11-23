#!/usr/bin/env python3
"""
ALC Lottery Historical Data Scraper

Scrapes historical winning numbers for Lotto MAX and Lotto 6/49 from the
Atlantic Lottery Corporation (ALC) website.
"""

import argparse
import json
import csv
import re
import logging
import time
from datetime import datetime
from typing import Dict, List, Optional, Tuple
from pathlib import Path
import requests
from bs4 import BeautifulSoup


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class LotteryDraw:
    """Represents a single lottery draw with validation."""

    def __init__(
        self,
        lottery_type: str,
        draw_date: str,
        main_numbers: List[int],
        bonus_number: Optional[int] = None,
        jackpot_amount: Optional[float] = None,
        prize_breakdown: Optional[Dict] = None
    ):
        self.lottery_type = lottery_type
        self.draw_date = draw_date
        self.main_numbers = sorted(main_numbers)
        self.bonus_number = bonus_number
        self.jackpot_amount = jackpot_amount
        self.prize_breakdown = prize_breakdown or {}

        self._validate()

    def _validate(self) -> None:
        """Validate draw data."""
        if self.lottery_type == "Lotto MAX":
            if len(self.main_numbers) != 7:
                raise ValueError(f"Lotto MAX must have 7 main numbers, got {len(self.main_numbers)}")
            if not all(1 <= n <= 50 for n in self.main_numbers):
                raise ValueError("Lotto MAX numbers must be between 1 and 50")
        elif self.lottery_type == "Lotto 6/49":
            if len(self.main_numbers) != 6:
                raise ValueError(f"Lotto 6/49 must have 6 main numbers, got {len(self.main_numbers)}")
            if not all(1 <= n <= 49 for n in self.main_numbers):
                raise ValueError("Lotto 6/49 numbers must be between 1 and 49")

        if self.bonus_number is not None:
            max_num = 50 if self.lottery_type == "Lotto MAX" else 49
            if not 1 <= self.bonus_number <= max_num:
                raise ValueError(f"Bonus number must be between 1 and {max_num}")

    def to_dict(self) -> Dict:
        """Convert draw to dictionary format."""
        return {
            "draw_date": self.draw_date,
            "main_numbers": self.main_numbers,
            "bonus_number": self.bonus_number,
            "jackpot_amount": self.jackpot_amount,
            "prize_breakdown": self.prize_breakdown
        }

    def __eq__(self, other) -> bool:
        """Check equality based on date and numbers."""
        if not isinstance(other, LotteryDraw):
            return False
        return (
            self.draw_date == other.draw_date and
            self.main_numbers == other.main_numbers and
            self.bonus_number == other.bonus_number
        )

    def __hash__(self) -> int:
        """Hash based on date and numbers for deduplication."""
        return hash((self.draw_date, tuple(self.main_numbers), self.bonus_number))


class ALCLotteryScraper:
    """Scraper for ALC lottery data."""

    BASE_URL = "https://www.alc.ca"
    LOTTO_MAX_URL = f"{BASE_URL}/content/alc/en/our-games/lotto/lotto-max.html"
    LOTTO_649_URL = f"{BASE_URL}/content/alc/en/our-games/lotto/lotto-6-49.html"

    def __init__(
        self,
        max_retries: int = 3,
        retry_delay: int = 2,
        request_delay: float = 1.0
    ):
        """
        Initialize scraper.

        Args:
            max_retries: Maximum number of retry attempts for failed requests
            retry_delay: Delay in seconds between retries
            request_delay: Delay in seconds between requests
        """
        self.max_retries = max_retries
        self.retry_delay = retry_delay
        self.request_delay = request_delay
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })

    def _fetch_page(self, url: str) -> Optional[str]:
        """
        Fetch page content with retry logic.

        Args:
            url: URL to fetch

        Returns:
            Page content as string, or None if failed
        """
        for attempt in range(self.max_retries):
            try:
                logger.info(f"Fetching {url} (attempt {attempt + 1}/{self.max_retries})")
                response = self.session.get(url, timeout=30)
                response.raise_for_status()
                time.sleep(self.request_delay)
                return response.text
            except requests.RequestException as e:
                logger.warning(f"Request failed: {e}")
                if attempt < self.max_retries - 1:
                    time.sleep(self.retry_delay)
                else:
                    logger.error(f"Failed to fetch {url} after {self.max_retries} attempts")
        return None

    def _extract_game_data(self, html_content: str, game_id: str) -> Optional[Dict]:
        """
        Extract embedded JSON game data from page source.

        Args:
            html_content: HTML page content
            game_id: Game identifier (e.g., "LottoMax", "Lotto649")

        Returns:
            Extracted game data dictionary, or None if not found
        """
        try:
            # Find the GameDetailComponent initialization with gameData array
            pattern = r'gameData:\s*(\[.*?\])\s*,\s*drawDatesData'

            # Search for the pattern in the HTML
            match = re.search(pattern, html_content, re.DOTALL)
            if not match:
                logger.error(f"Could not find game data for {game_id}")
                return None

            # Extract the gameData JSON array
            game_data_str = match.group(1)

            # Parse the JSON
            game_data = json.loads(game_data_str)

            # Also extract drawDatesData
            dates_pattern = r'drawDatesData:\s*(\[\[.*?\]\])'
            dates_match = re.search(dates_pattern, html_content, re.DOTALL)

            result = {
                'draws': game_data,
                'drawDatesData': json.loads(dates_match.group(1)) if dates_match else []
            }

            return result

        except Exception as e:
            logger.error(f"Error extracting game data: {e}")
            return None

    def _parse_lotto_max_draws(self, game_data: Dict) -> List[LotteryDraw]:
        """
        Parse Lotto MAX draw data.

        Args:
            game_data: Game data dictionary from page

        Returns:
            List of LotteryDraw objects
        """
        draws = []

        try:
            # Extract arrays from game data
            draw_dates_data = game_data.get('drawDatesData', [[]])
            draw_list = game_data.get('draws', [])

            # drawDatesData is [[timestamps], [...]]
            draw_dates = draw_dates_data[0] if draw_dates_data else []

            # Iterate through draws
            for i, draw_obj in enumerate(draw_list):
                try:
                    draw_info = draw_obj.get('draw', {})

                    # Parse date from timestamp
                    if i < len(draw_dates):
                        date_str = draw_dates[i]
                        # Extract timestamp from /Date(timestamp)/ format
                        match = re.search(r'/Date\((\d+)', date_str)
                        if match:
                            timestamp = int(match.group(1))
                            draw_date = datetime.fromtimestamp(timestamp / 1000).strftime('%Y-%m-%d')
                        else:
                            logger.warning(f"Could not parse date: {date_str}")
                            continue
                    else:
                        logger.warning(f"No date for draw index {i}")
                        continue

                    # Get winning numbers - convert list of strings to list of ints
                    winning_nums = draw_info.get('winning_numbers', [])
                    main_nums = [int(n) for n in winning_nums if n]

                    # Get bonus number
                    bonus_num_str = draw_info.get('bonus_number', '')
                    bonus_num = int(bonus_num_str) if bonus_num_str and bonus_num_str.isdigit() else None

                    # Get jackpot from prize payouts
                    prize_payouts = draw_info.get('prize_payouts', [])
                    jackpot = None
                    if prize_payouts and len(prize_payouts) > 0:
                        jackpot = prize_payouts[0].get('prize_value')

                    # Create draw object
                    draw = LotteryDraw(
                        lottery_type="Lotto MAX",
                        draw_date=draw_date,
                        main_numbers=main_nums,
                        bonus_number=bonus_num,
                        jackpot_amount=jackpot,
                        prize_breakdown=prize_payouts
                    )
                    draws.append(draw)

                except (ValueError, IndexError, KeyError) as e:
                    logger.warning(f"Skipping invalid Lotto MAX draw: {e}")
                    continue

            logger.info(f"Parsed {len(draws)} Lotto MAX draws")

        except Exception as e:
            logger.error(f"Error parsing Lotto MAX draws: {e}")

        return draws

    def _parse_lotto_649_draws(self, game_data: Dict) -> List[LotteryDraw]:
        """
        Parse Lotto 6/49 draw data.

        Args:
            game_data: Game data dictionary from page

        Returns:
            List of LotteryDraw objects
        """
        draws = []

        try:
            # Extract arrays from game data
            draw_dates_data = game_data.get('drawDatesData', [[]])
            draw_list = game_data.get('draws', [])

            # drawDatesData is [[timestamps], [...]]
            draw_dates = draw_dates_data[0] if draw_dates_data else []

            # Iterate through draws
            for i, draw_obj in enumerate(draw_list):
                try:
                    draw_info = draw_obj.get('draw', {})

                    # Parse date from timestamp
                    if i < len(draw_dates):
                        date_str = draw_dates[i]
                        # Extract timestamp from /Date(timestamp)/ format
                        match = re.search(r'/Date\((\d+)', date_str)
                        if match:
                            timestamp = int(match.group(1))
                            draw_date = datetime.fromtimestamp(timestamp / 1000).strftime('%Y-%m-%d')
                        else:
                            logger.warning(f"Could not parse date: {date_str}")
                            continue
                    else:
                        logger.warning(f"No date for draw index {i}")
                        continue

                    # Get winning numbers - convert list of strings to list of ints
                    winning_nums = draw_info.get('winning_numbers', [])
                    main_nums = [int(n) for n in winning_nums if n]

                    # Get bonus number
                    bonus_num_str = draw_info.get('bonus_number', '')
                    bonus_num = int(bonus_num_str) if bonus_num_str and bonus_num_str.isdigit() else None

                    # Get jackpot from prize payouts
                    prize_payouts = draw_info.get('prize_payouts', [])
                    jackpot = None
                    if prize_payouts and len(prize_payouts) > 0:
                        jackpot = prize_payouts[0].get('prize_value')

                    # Create draw object
                    draw = LotteryDraw(
                        lottery_type="Lotto 6/49",
                        draw_date=draw_date,
                        main_numbers=main_nums,
                        bonus_number=bonus_num,
                        jackpot_amount=jackpot,
                        prize_breakdown=prize_payouts
                    )
                    draws.append(draw)

                except (ValueError, IndexError, KeyError) as e:
                    logger.warning(f"Skipping invalid Lotto 6/49 draw: {e}")
                    continue

            logger.info(f"Parsed {len(draws)} Lotto 6/49 draws")

        except Exception as e:
            logger.error(f"Error parsing Lotto 6/49 draws: {e}")

        return draws

    def scrape_lotto_max(self) -> List[LotteryDraw]:
        """
        Scrape Lotto MAX historical data.

        Returns:
            List of LotteryDraw objects
        """
        logger.info("Scraping Lotto MAX data...")
        html_content = self._fetch_page(self.LOTTO_MAX_URL)

        if not html_content:
            return []

        game_data = self._extract_game_data(html_content, "LottoMax")
        if not game_data:
            return []

        return self._parse_lotto_max_draws(game_data)

    def scrape_lotto_649(self) -> List[LotteryDraw]:
        """
        Scrape Lotto 6/49 historical data.

        Returns:
            List of LotteryDraw objects
        """
        logger.info("Scraping Lotto 6/49 data...")
        html_content = self._fetch_page(self.LOTTO_649_URL)

        if not html_content:
            return []

        game_data = self._extract_game_data(html_content, "Lotto649")
        if not game_data:
            return []

        return self._parse_lotto_649_draws(game_data)


class DataExporter:
    """Handles exporting lottery data to various formats."""

    @staticmethod
    def deduplicate_draws(draws: List[LotteryDraw]) -> List[LotteryDraw]:
        """
        Remove duplicate draws.

        Args:
            draws: List of draws

        Returns:
            Deduplicated list
        """
        unique_draws = list(set(draws))
        if len(unique_draws) < len(draws):
            logger.info(f"Removed {len(draws) - len(unique_draws)} duplicate draws")
        return sorted(unique_draws, key=lambda d: d.draw_date, reverse=True)

    @staticmethod
    def filter_by_date_range(
        draws: List[LotteryDraw],
        start_date: Optional[str] = None,
        end_date: Optional[str] = None
    ) -> List[LotteryDraw]:
        """
        Filter draws by date range.

        Args:
            draws: List of draws
            start_date: Start date (YYYY-MM-DD format)
            end_date: End date (YYYY-MM-DD format)

        Returns:
            Filtered list
        """
        filtered = draws

        if start_date:
            filtered = [d for d in filtered if d.draw_date >= start_date]

        if end_date:
            filtered = [d for d in filtered if d.draw_date <= end_date]

        if start_date or end_date:
            logger.info(f"Filtered to {len(filtered)} draws in date range")

        return filtered

    @staticmethod
    def export_json(
        draws: List[LotteryDraw],
        output_path: Path,
        lottery_type: str
    ) -> None:
        """
        Export draws to JSON format.

        Args:
            draws: List of draws
            output_path: Output file path
            lottery_type: Type of lottery
        """
        data = {
            "lottery_type": lottery_type,
            "scraped_at": datetime.now().isoformat(),
            "total_draws": len(draws),
            "draws": [draw.to_dict() for draw in draws]
        }

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        logger.info(f"Exported {len(draws)} draws to {output_path}")

    @staticmethod
    def export_csv(
        draws: List[LotteryDraw],
        output_path: Path
    ) -> None:
        """
        Export draws to CSV format.

        Args:
            draws: List of draws
            output_path: Output file path
        """
        with open(output_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)

            # Write header
            writer.writerow([
                'Draw Date',
                'Main Numbers',
                'Bonus Number',
                'Jackpot Amount'
            ])

            # Write data
            for draw in draws:
                writer.writerow([
                    draw.draw_date,
                    ','.join(map(str, draw.main_numbers)),
                    draw.bonus_number or '',
                    draw.jackpot_amount or ''
                ])

        logger.info(f"Exported {len(draws)} draws to {output_path}")

    @staticmethod
    def generate_summary(draws: List[LotteryDraw], lottery_type: str) -> Dict:
        """
        Generate summary statistics.

        Args:
            draws: List of draws
            lottery_type: Type of lottery

        Returns:
            Summary dictionary
        """
        if not draws:
            return {
                "lottery_type": lottery_type,
                "total_draws": 0,
                "date_range": None,
                "data_quality_warnings": ["No draws found"]
            }

        dates = [d.draw_date for d in draws]
        warnings = []

        # Check for missing data
        missing_bonus = sum(1 for d in draws if d.bonus_number is None)
        missing_jackpot = sum(1 for d in draws if d.jackpot_amount is None)

        if missing_bonus > 0:
            warnings.append(f"{missing_bonus} draws missing bonus numbers")
        if missing_jackpot > 0:
            warnings.append(f"{missing_jackpot} draws missing jackpot amounts")

        return {
            "lottery_type": lottery_type,
            "total_draws": len(draws),
            "date_range": {
                "earliest": min(dates),
                "latest": max(dates)
            },
            "data_quality_warnings": warnings if warnings else None
        }


def main():
    """Main execution function."""
    parser = argparse.ArgumentParser(
        description='Scrape historical lottery data from ALC website'
    )
    parser.add_argument(
        '--games',
        nargs='+',
        choices=['max', '649', 'all'],
        default=['all'],
        help='Which lottery games to scrape (default: all)'
    )
    parser.add_argument(
        '--start-date',
        type=str,
        help='Start date for filtering (YYYY-MM-DD format)'
    )
    parser.add_argument(
        '--end-date',
        type=str,
        help='End date for filtering (YYYY-MM-DD format)'
    )
    parser.add_argument(
        '--format',
        choices=['json', 'csv', 'both'],
        default='json',
        help='Output format (default: json)'
    )
    parser.add_argument(
        '--output-dir',
        type=str,
        default='./lottery_data',
        help='Output directory (default: ./lottery_data)'
    )
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Scrape but do not save files'
    )
    parser.add_argument(
        '--max-retries',
        type=int,
        default=3,
        help='Maximum retry attempts (default: 3)'
    )
    parser.add_argument(
        '--retry-delay',
        type=int,
        default=2,
        help='Delay between retries in seconds (default: 2)'
    )
    parser.add_argument(
        '--request-delay',
        type=float,
        default=1.0,
        help='Delay between requests in seconds (default: 1.0)'
    )

    args = parser.parse_args()

    # Create output directory
    output_dir = Path(args.output_dir)
    if not args.dry_run:
        output_dir.mkdir(parents=True, exist_ok=True)

    # Initialize scraper
    scraper = ALCLotteryScraper(
        max_retries=args.max_retries,
        retry_delay=args.retry_delay,
        request_delay=args.request_delay
    )

    # Determine which games to scrape
    games_to_scrape = args.games
    if 'all' in games_to_scrape:
        games_to_scrape = ['max', '649']

    all_summaries = []

    # Scrape Lotto MAX
    if 'max' in games_to_scrape:
        max_draws = scraper.scrape_lotto_max()

        if max_draws:
            # Deduplicate and filter
            max_draws = DataExporter.deduplicate_draws(max_draws)
            max_draws = DataExporter.filter_by_date_range(
                max_draws, args.start_date, args.end_date
            )

            # Generate summary
            summary = DataExporter.generate_summary(max_draws, "Lotto MAX")
            all_summaries.append(summary)

            # Export data
            if not args.dry_run:
                if args.format in ['json', 'both']:
                    DataExporter.export_json(
                        max_draws,
                        output_dir / 'lotto_max.json',
                        "Lotto MAX"
                    )

                if args.format in ['csv', 'both']:
                    DataExporter.export_csv(
                        max_draws,
                        output_dir / 'lotto_max.csv'
                    )

    # Scrape Lotto 6/49
    if '649' in games_to_scrape:
        draws_649 = scraper.scrape_lotto_649()

        if draws_649:
            # Deduplicate and filter
            draws_649 = DataExporter.deduplicate_draws(draws_649)
            draws_649 = DataExporter.filter_by_date_range(
                draws_649, args.start_date, args.end_date
            )

            # Generate summary
            summary = DataExporter.generate_summary(draws_649, "Lotto 6/49")
            all_summaries.append(summary)

            # Export data
            if not args.dry_run:
                if args.format in ['json', 'both']:
                    DataExporter.export_json(
                        draws_649,
                        output_dir / 'lotto_649.json',
                        "Lotto 6/49"
                    )

                if args.format in ['csv', 'both']:
                    DataExporter.export_csv(
                        draws_649,
                        output_dir / 'lotto_649.csv'
                    )

    # Print summary
    print("\n" + "=" * 60)
    print("SCRAPING SUMMARY")
    print("=" * 60)

    for summary in all_summaries:
        print(f"\n{summary['lottery_type']}:")
        print(f"  Total draws: {summary['total_draws']}")
        if summary['date_range']:
            print(f"  Date range: {summary['date_range']['earliest']} to {summary['date_range']['latest']}")
        if summary['data_quality_warnings']:
            print(f"  Warnings:")
            for warning in summary['data_quality_warnings']:
                print(f"    - {warning}")

    if args.dry_run:
        print("\n[DRY RUN MODE] No files were saved.")
    else:
        print(f"\nData saved to: {output_dir.absolute()}")

    print("=" * 60)


if __name__ == '__main__':
    main()
