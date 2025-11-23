#!/usr/bin/env python3
"""
ALC Lottery Analysis Dashboard v2 - With Date Range Picker

Interactive dashboard for analyzing lottery data with integrated date filtering.
Run with: streamlit run lottery_dashboard_v2.py
"""

import json
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
from collections import Counter
from datetime import datetime, timedelta
import random
from typing import Dict, List, Tuple


class LotteryAnalyzer:
    """Analyzes lottery data and provides insights."""

    def __init__(self, json_file: str):
        """Load lottery data from JSON file."""
        with open(json_file, 'r') as f:
            self.data = json.load(f)

        self.lottery_type = self.data['lottery_type']
        self.draws = self.data['draws']
        self.df = self._create_dataframe()

    def _create_dataframe(self) -> pd.DataFrame:
        """Convert draws to pandas DataFrame."""
        records = []
        for draw in self.draws:
            record = {
                'draw_date': pd.to_datetime(draw['draw_date']),
                'bonus_number': draw['bonus_number'],
                'jackpot': draw.get('jackpot_amount', 0)
            }
            # Add individual numbers
            for i, num in enumerate(draw['main_numbers'], 1):
                record[f'num_{i}'] = num
            # Store original draw for analysis
            record['main_numbers'] = draw['main_numbers']
            records.append(record)

        return pd.DataFrame(records)

    def filter_by_date_range(self, start_date: str, end_date: str) -> 'LotteryAnalyzer':
        """Filter analyzer data by date range."""
        # Create a filtered copy
        filtered_df = self.df[
            (self.df['draw_date'] >= start_date) &
            (self.df['draw_date'] <= end_date)
        ].copy()

        # Create new analyzer with filtered data
        filtered_analyzer = LotteryAnalyzer.__new__(LotteryAnalyzer)
        filtered_analyzer.lottery_type = self.lottery_type
        filtered_analyzer.df = filtered_df
        filtered_analyzer.draws = filtered_df.to_dict('records')

        return filtered_analyzer

    def get_number_frequency(self) -> pd.DataFrame:
        """Calculate frequency of each number."""
        all_numbers = []
        for _, row in self.df.iterrows():
            if 'main_numbers' in row and isinstance(row['main_numbers'], list):
                all_numbers.extend(row['main_numbers'])

        if not all_numbers:
            return pd.DataFrame(columns=['Number', 'Frequency'])

        frequency = Counter(all_numbers)
        df = pd.DataFrame(
            list(frequency.items()),
            columns=['Number', 'Frequency']
        ).sort_values('Frequency', ascending=False)

        return df

    def get_bonus_frequency(self) -> pd.DataFrame:
        """Calculate frequency of bonus numbers."""
        bonus_numbers = [b for b in self.df['bonus_number'].tolist() if pd.notna(b)]

        if not bonus_numbers:
            return pd.DataFrame(columns=['Bonus Number', 'Frequency'])

        frequency = Counter(bonus_numbers)
        df = pd.DataFrame(
            list(frequency.items()),
            columns=['Bonus Number', 'Frequency']
        ).sort_values('Frequency', ascending=False)

        return df

    def get_hot_cold_numbers(self, top_n: int = 10) -> Tuple[List[int], List[int]]:
        """Get hot and cold numbers."""
        freq_df = self.get_number_frequency()
        if freq_df.empty:
            return [], []

        hot = freq_df.head(top_n)['Number'].tolist()
        cold = freq_df.tail(top_n)['Number'].tolist()
        return hot, cold

    def get_number_pairs(self) -> pd.DataFrame:
        """Find most common number pairs."""
        pairs = []
        for _, row in self.df.iterrows():
            if 'main_numbers' in row and isinstance(row['main_numbers'], list):
                numbers = sorted(row['main_numbers'])
                for i in range(len(numbers)):
                    for j in range(i + 1, len(numbers)):
                        pairs.append((numbers[i], numbers[j]))

        if not pairs:
            return pd.DataFrame(columns=['Pair', 'Frequency'])

        pair_freq = Counter(pairs)
        df = pd.DataFrame(
            [(f"{p[0]}-{p[1]}", count) for p, count in pair_freq.most_common(20)],
            columns=['Pair', 'Frequency']
        )
        return df

    def get_odd_even_stats(self) -> Dict:
        """Calculate odd/even distribution statistics."""
        odd_counts = []
        even_counts = []

        for _, row in self.df.iterrows():
            if 'main_numbers' in row and isinstance(row['main_numbers'], list):
                odds = sum(1 for n in row['main_numbers'] if n % 2 == 1)
                evens = len(row['main_numbers']) - odds
                odd_counts.append(odds)
                even_counts.append(evens)

        if not odd_counts:
            return {
                'avg_odds': 0,
                'avg_evens': 0,
                'odd_counts': [],
                'even_counts': []
            }

        return {
            'avg_odds': sum(odd_counts) / len(odd_counts),
            'avg_evens': sum(even_counts) / len(even_counts),
            'odd_counts': odd_counts,
            'even_counts': even_counts
        }

    def get_high_low_stats(self, midpoint: int = None) -> Dict:
        """Calculate high/low number distribution."""
        if midpoint is None:
            midpoint = 25 if '6/49' in self.lottery_type else 26

        low_counts = []
        high_counts = []

        for _, row in self.df.iterrows():
            if 'main_numbers' in row and isinstance(row['main_numbers'], list):
                lows = sum(1 for n in row['main_numbers'] if n <= midpoint)
                highs = len(row['main_numbers']) - lows
                low_counts.append(lows)
                high_counts.append(highs)

        if not low_counts:
            return {
                'midpoint': midpoint,
                'avg_lows': 0,
                'avg_highs': 0,
                'low_counts': [],
                'high_counts': []
            }

        return {
            'midpoint': midpoint,
            'avg_lows': sum(low_counts) / len(low_counts),
            'avg_highs': sum(high_counts) / len(high_counts),
            'low_counts': low_counts,
            'high_counts': high_counts
        }

    def suggest_numbers(self, strategy: str = 'balanced') -> Tuple[List[int], int]:
        """Suggest numbers based on different strategies."""
        num_count = 7 if 'MAX' in self.lottery_type else 6
        max_num = 50 if 'MAX' in self.lottery_type else 49

        freq_df = self.get_number_frequency()
        bonus_freq = self.get_bonus_frequency()

        if freq_df.empty:
            # Random selection if no data
            numbers = sorted(random.sample(range(1, max_num + 1), num_count))
            bonus = random.randint(1, max_num)
            return numbers, bonus

        if strategy == 'hot':
            numbers = freq_df.head(num_count)['Number'].tolist()
            bonus = bonus_freq.head(1)['Bonus Number'].iloc[0] if not bonus_freq.empty else random.randint(1, max_num)

        elif strategy == 'cold':
            all_nums = set(range(1, max_num + 1))
            appeared = set(freq_df['Number'].tolist())
            never_appeared = list(all_nums - appeared)

            if len(never_appeared) >= num_count:
                numbers = random.sample(never_appeared, num_count)
            else:
                numbers = never_appeared + freq_df.tail(num_count - len(never_appeared))['Number'].tolist()

            bonus = random.randint(1, max_num)

        elif strategy == 'balanced':
            hot_count = num_count // 2
            cold_count = num_count - hot_count

            hot = freq_df.head(hot_count * 2)['Number'].tolist()
            cold = freq_df.tail(cold_count * 2)['Number'].tolist()

            numbers = random.sample(hot, min(hot_count, len(hot))) + random.sample(cold, min(cold_count, len(cold)))
            bonus = bonus_freq.head(3)['Bonus Number'].tolist() if not bonus_freq.empty else [random.randint(1, max_num)]
            bonus = random.choice(bonus) if bonus else random.randint(1, max_num)

        else:  # random
            numbers = random.sample(range(1, max_num + 1), num_count)
            bonus = random.randint(1, max_num)

        return sorted(numbers), bonus

    def simulate_draws(self, num_simulations: int = 1000) -> Dict:
        """Simulate lottery draws and analyze outcomes."""
        num_count = 7 if 'MAX' in self.lottery_type else 6
        max_num = 50 if 'MAX' in self.lottery_type else 49

        simulated_draws = []
        for _ in range(num_simulations):
            numbers = sorted(random.sample(range(1, max_num + 1), num_count))
            bonus = random.randint(1, max_num)
            simulated_draws.append({'numbers': numbers, 'bonus': bonus})

        all_nums = []
        for draw in simulated_draws:
            all_nums.extend(draw['numbers'])

        freq = Counter(all_nums)

        return {
            'draws': simulated_draws,
            'frequency': freq,
            'total_simulations': num_simulations
        }


def main():
    """Main dashboard application."""
    st.set_page_config(
        page_title="ALC Lottery Analyzer",
        page_icon="🎰",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Custom CSS for better styling
    st.markdown("""
        <style>
        .stButton button {
            width: 100%;
        }
        .date-info-box {
            background-color: white;
            border: 1px solid #d1d5db;
            border-radius: 0.5rem;
            padding: 1rem;
            text-align: center;
            margin-top: 1rem;
        }
        </style>
    """, unsafe_allow_html=True)

    st.title("🎰 ALC Lottery Analysis Dashboard")
    st.markdown("Analyze historical data and generate number suggestions")

    # Check for data files
    data_dir = Path("lottery_data")

    # Try historical files first, then regular files
    max_file = data_dir / "historical_lotto_max.json"
    if not max_file.exists():
        max_file = data_dir / "lotto_max.json"

    six49_file = data_dir / "historical_lotto_649.json"
    if not six49_file.exists():
        six49_file = data_dir / "lotto_649.json"

    available_games = []
    if max_file.exists():
        available_games.append("Lotto MAX")
    if six49_file.exists():
        available_games.append("Lotto 6/49")

    if not available_games:
        st.error("No lottery data found! Please run the scraper first.")
        st.code("./auto_collector.sh")
        return

    # ==================== SIDEBAR ====================
    with st.sidebar:
        st.header("Settings")

        # Game Selection
        game_type = st.selectbox("Select Game", available_games)

        # Load full dataset
        if game_type == "Lotto MAX":
            full_analyzer = LotteryAnalyzer(str(max_file))
        else:
            full_analyzer = LotteryAnalyzer(str(six49_file))

        # Get current date for defaults
        today = datetime.now().date()

        # Get date range from data
        if not full_analyzer.df.empty:
            data_min_date = full_analyzer.df['draw_date'].min().date()
            data_max_date = full_analyzer.df['draw_date'].max().date()

            # Use wider range for date picker limits (allow selecting future dates for collection)
            min_date = min(data_min_date, today - timedelta(days=365))
            max_date = max(data_max_date, today)
        else:
            # No data yet, use sensible defaults
            min_date = today - timedelta(days=365)
            max_date = today

        # Initialize session state for dates if not exists
        # Use safe defaults that always fall within min/max range
        if 'start_date' not in st.session_state:
            # Default to 1 year ago or data start, whichever is more recent
            st.session_state.start_date = max(min_date, today - timedelta(days=365))
        if 'end_date' not in st.session_state:
            # Default to today or data end, whichever is earlier
            st.session_state.end_date = min(max_date, today)
        if 'show_date_picker' not in st.session_state:
            st.session_state.show_date_picker = False

        # Ensure session state dates are within valid range
        st.session_state.start_date = max(min_date, min(st.session_state.start_date, max_date))
        st.session_state.end_date = max(min_date, min(st.session_state.end_date, max_date))

        # Filter data by date range
        analyzer = full_analyzer.filter_by_date_range(
            str(st.session_state.start_date),
            str(st.session_state.end_date)
        )

        # Status boxes
        if not analyzer.df.empty:
            st.success(f"✓ Loaded {len(analyzer.df)} draws")
            st.info(f"Latest: {analyzer.df['draw_date'].max().strftime('%Y-%m-%d')}")
        else:
            st.warning("No draws in selected range")

        # Collapsible Date Range Section
        st.markdown("---")

        # Date Range Toggle Button
        if st.button("📅 Date Range " + ("▲" if st.session_state.show_date_picker else "▼")):
            st.session_state.show_date_picker = not st.session_state.show_date_picker

        # Show date picker when expanded
        if st.session_state.show_date_picker:
            with st.container():
                st.markdown("""
                    <div style='background-color: #f9fafb; padding: 1rem; border-radius: 0.5rem; margin-top: 0.5rem;'>
                    </div>
                """, unsafe_allow_html=True)

                st.markdown("**Quick Presets:**")

                # Quick preset buttons in 2 columns
                col1, col2 = st.columns(2)

                with col1:
                    if st.button("Last 7 days", use_container_width=True):
                        st.session_state.end_date = max_date
                        st.session_state.start_date = max_date - timedelta(days=7)
                        st.rerun()

                    if st.button("Last 90 days", use_container_width=True):
                        st.session_state.end_date = max_date
                        st.session_state.start_date = max_date - timedelta(days=90)
                        st.rerun()

                with col2:
                    if st.button("Last 30 days", use_container_width=True):
                        st.session_state.end_date = max_date
                        st.session_state.start_date = max_date - timedelta(days=30)
                        st.rerun()

                    if st.button("Last year", use_container_width=True):
                        st.session_state.end_date = max_date
                        st.session_state.start_date = max_date - timedelta(days=365)
                        st.rerun()

                st.markdown("**Custom Range:**")

                # Custom date inputs
                start_date = st.date_input(
                    "Start Date",
                    value=st.session_state.start_date,
                    min_value=min_date,
                    max_value=max_date,
                    key="start_date_input"
                )

                end_date = st.date_input(
                    "End Date",
                    value=st.session_state.end_date,
                    min_value=start_date,  # End date must be >= start date
                    max_value=max_date,
                    key="end_date_input"
                )

                # Update session state
                if start_date != st.session_state.start_date or end_date != st.session_state.end_date:
                    st.session_state.start_date = start_date
                    st.session_state.end_date = end_date
                    st.rerun()

                # Date range info display
                days_diff = (st.session_state.end_date - st.session_state.start_date).days

                st.markdown(f"""
                    <div style='background-color: white; border: 1px solid #d1d5db; border-radius: 0.5rem; padding: 0.75rem; text-align: center; margin-top: 1rem;'>
                        <div style='font-size: 0.75rem; color: #6b7280;'>Selected Range</div>
                        <div style='font-size: 1.125rem; font-weight: 600; color: #111827; margin: 0.25rem 0;'>{days_diff} days</div>
                        <div style='font-size: 0.75rem; color: #6b7280;'>{st.session_state.start_date} to {st.session_state.end_date}</div>
                    </div>
                """, unsafe_allow_html=True)

    # ==================== MAIN CONTENT ====================

    # Check if we have data
    if analyzer.df.empty:
        st.warning("⚠️ No draws found for the selected date range.")
        st.info("Try adjusting your date selection in the sidebar.")
        return

    # Main content tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Overview",
        "🔥 Hot & Cold",
        "📈 Patterns",
        "🎯 Suggestions",
        "🎲 Simulation"
    ])

    # Tab 1: Overview
    with tab1:
        st.header("Recent Draws")

        # Statistics
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total Draws", len(analyzer.df))

        with col2:
            avg_jackpot = analyzer.df['jackpot'].mean()
            st.metric("Avg Jackpot", f"${avg_jackpot:,.0f}")

        with col3:
            latest_jackpot = analyzer.df['jackpot'].iloc[0] if not analyzer.df.empty else 0
            st.metric("Latest Jackpot", f"${latest_jackpot:,.0f}")

        with col4:
            date_range_days = (analyzer.df['draw_date'].max() - analyzer.df['draw_date'].min()).days
            st.metric("Date Range", f"{date_range_days} days")

        # Display recent draws
        display_df = analyzer.df.head(20).copy()
        display_df['draw_date'] = display_df['draw_date'].dt.strftime('%Y-%m-%d')

        # Create display columns
        num_cols = 7 if 'MAX' in game_type else 6
        display_cols = ['draw_date'] + [f'num_{i}' for i in range(1, num_cols + 1)] + ['bonus_number', 'jackpot']
        display_df = display_df[[col for col in display_cols if col in display_df.columns]]

        st.dataframe(display_df, use_container_width=True)

    # Tab 2: Hot & Cold Numbers
    with tab2:
        st.header("Number Frequency Analysis")

        freq_df = analyzer.get_number_frequency()
        hot, cold = analyzer.get_hot_cold_numbers(10)

        if freq_df.empty:
            st.warning("Not enough data for frequency analysis")
        else:
            col1, col2 = st.columns(2)

            with col1:
                st.subheader("🔥 Hot Numbers (Most Frequent)")
                hot_df = freq_df.head(10)

                fig = px.bar(
                    hot_df,
                    x='Number',
                    y='Frequency',
                    color='Frequency',
                    color_continuous_scale='Reds'
                )
                fig.update_layout(showlegend=False)
                st.plotly_chart(fig, use_container_width=True)
                st.dataframe(hot_df, use_container_width=True)

            with col2:
                st.subheader("❄️ Cold Numbers (Least Frequent)")
                cold_df = freq_df.tail(10)

                fig = px.bar(
                    cold_df,
                    x='Number',
                    y='Frequency',
                    color='Frequency',
                    color_continuous_scale='Blues_r'
                )
                fig.update_layout(showlegend=False)
                st.plotly_chart(fig, use_container_width=True)
                st.dataframe(cold_df, use_container_width=True)

            # All numbers heatmap
            st.subheader("Complete Frequency Distribution")
            fig = px.bar(
                freq_df,
                x='Number',
                y='Frequency',
                color='Frequency',
                color_continuous_scale='viridis'
            )
            st.plotly_chart(fig, use_container_width=True)

            # Bonus numbers
            st.subheader("Bonus Number Frequency")
            bonus_df = analyzer.get_bonus_frequency()
            if not bonus_df.empty:
                fig = px.bar(bonus_df.head(15), x='Bonus Number', y='Frequency', color='Frequency')
                st.plotly_chart(fig, use_container_width=True)

    # Tab 3: Patterns
    with tab3:
        st.header("Pattern Analysis")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Odd vs Even Distribution")
            odd_even = analyzer.get_odd_even_stats()

            fig = go.Figure(data=[
                go.Bar(name='Odd', x=['Average'], y=[odd_even['avg_odds']]),
                go.Bar(name='Even', x=['Average'], y=[odd_even['avg_evens']])
            ])
            fig.update_layout(barmode='group')
            st.plotly_chart(fig, use_container_width=True)
            st.info(f"Avg Odd: {odd_even['avg_odds']:.2f} | Avg Even: {odd_even['avg_evens']:.2f}")

        with col2:
            st.subheader("High vs Low Distribution")
            high_low = analyzer.get_high_low_stats()

            fig = go.Figure(data=[
                go.Bar(name='Low', x=['Average'], y=[high_low['avg_lows']]),
                go.Bar(name='High', x=['Average'], y=[high_low['avg_highs']])
            ])
            fig.update_layout(barmode='group')
            st.plotly_chart(fig, use_container_width=True)
            st.info(f"Low (1-{high_low['midpoint']}): {high_low['avg_lows']:.2f} | High ({high_low['midpoint']+1}+): {high_low['avg_highs']:.2f}")

        # Number pairs
        st.subheader("Most Common Number Pairs")
        pairs_df = analyzer.get_number_pairs()

        if not pairs_df.empty:
            col1, col2 = st.columns([2, 1])
            with col1:
                fig = px.bar(pairs_df, x='Pair', y='Frequency', color='Frequency')
                st.plotly_chart(fig, use_container_width=True)
            with col2:
                st.dataframe(pairs_df, use_container_width=True)

    # Tab 4: Number Suggestions
    with tab4:
        st.header("🎯 Number Suggestions")

        st.markdown("""
        Get number suggestions based on different strategies:
        - **Hot**: Most frequently drawn numbers
        - **Cold**: Least frequently drawn numbers
        - **Balanced**: Mix of hot and cold numbers
        - **Random**: Completely random selection
        """)

        col1, col2 = st.columns([1, 2])

        with col1:
            strategy = st.selectbox(
                "Select Strategy",
                ["balanced", "hot", "cold", "random"],
                format_func=lambda x: x.capitalize()
            )

            num_suggestions = st.slider("Number of suggestions", 1, 10, 5)

            if st.button("Generate Suggestions", type="primary"):
                st.session_state['suggestions'] = [
                    analyzer.suggest_numbers(strategy)
                    for _ in range(num_suggestions)
                ]

        with col2:
            if 'suggestions' in st.session_state:
                st.subheader("Your Lucky Numbers")

                for i, (numbers, bonus) in enumerate(st.session_state['suggestions'], 1):
                    st.markdown(f"**Set {i}:**")

                    # Display numbers with styling
                    num_cols = st.columns(len(numbers) + 1)
                    for j, num in enumerate(numbers):
                        num_cols[j].markdown(
                            f"<div style='background-color: #4CAF50; color: white; "
                            f"padding: 10px; text-align: center; border-radius: 50%; "
                            f"width: 50px; height: 50px; line-height: 30px; font-size: 20px; "
                            f"font-weight: bold;'>{num}</div>",
                            unsafe_allow_html=True
                        )

                    num_cols[-1].markdown(
                        f"<div style='background-color: #FF9800; color: white; "
                        f"padding: 10px; text-align: center; border-radius: 50%; "
                        f"width: 50px; height: 50px; line-height: 30px; font-size: 20px; "
                        f"font-weight: bold;'>{bonus}</div>",
                        unsafe_allow_html=True
                    )

                    st.markdown("---")

    # Tab 5: Simulation
    with tab5:
        st.header("🎲 Lottery Simulation")

        st.markdown("""
        Run simulations to see probability distributions and test your luck!
        """)

        col1, col2 = st.columns([1, 2])

        with col1:
            num_sims = st.select_slider(
                "Number of Simulations",
                options=[100, 500, 1000, 5000, 10000],
                value=1000
            )

            if st.button("Run Simulation", type="primary"):
                with st.spinner(f"Running {num_sims} simulations..."):
                    st.session_state['simulation'] = analyzer.simulate_draws(num_sims)

        with col2:
            if 'simulation' in st.session_state:
                sim = st.session_state['simulation']

                st.success(f"Completed {sim['total_simulations']} simulations")

                # Show frequency distribution
                freq_df = pd.DataFrame(
                    list(sim['frequency'].items()),
                    columns=['Number', 'Frequency']
                ).sort_values('Frequency', ascending=False)

                fig = px.bar(
                    freq_df,
                    x='Number',
                    y='Frequency',
                    title="Simulated Number Frequency",
                    color='Frequency',
                    color_continuous_scale='plasma'
                )
                st.plotly_chart(fig, use_container_width=True)

                # Expected vs actual
                num_count = 7 if 'MAX' in game_type else 6
                max_num = 50 if 'MAX' in game_type else 49
                expected_freq = (num_sims * num_count) / max_num

                st.info(f"Expected frequency per number: {expected_freq:.2f}")
                st.dataframe(freq_df.head(20), use_container_width=True)


if __name__ == "__main__":
    main()
