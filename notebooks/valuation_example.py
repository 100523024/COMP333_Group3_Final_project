"""Demonstrate a dated valuation feature using a PREVIOUS game's squad.

This is a historical proxy, not the actual roster for the upcoming match.
It is not included in the fitted model until fixture mappings are reviewed.
"""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data' / 'raw_web' / 'transfermarkt'
OUT = ROOT / 'results' / 'preparation'

def previous_squad_value(club_id, kickoff_date, lineups, valuations):
    # The user permits only earlier-date information, so same-day rows are excluded.
    earlier = lineups[(lineups['club_id'] == club_id) & (lineups['date'] < kickoff_date)]
    if earlier.empty:
        raise ValueError('No earlier squad observation; keep this feature missing.')
    last_date = earlier['date'].max()
    roster = earlier[earlier['date'] == last_date]
    if roster['game_id'].nunique() != 1:
        raise ValueError('Ambiguous previous match; review rather than choose arbitrarily.')
    roster = roster[['player_id']].drop_duplicates()
    available = valuations[(valuations['date'] < kickoff_date) &
                            valuations['player_id'].isin(roster['player_id'])]
    assert not available.duplicated(['player_id', 'date']).any()
    latest = available.sort_values('date').groupby('player_id').tail(1)
    combined = roster.merge(latest[['player_id', 'date', 'market_value_in_eur']],
                             on='player_id', how='left', validate='one_to_one')
    combined['valuation_age_days'] = (kickoff_date - combined['date']).dt.days
    assert (combined['date'].isna() | (combined['date'] < kickoff_date)).all()
    return combined, {
        'club_id': int(club_id), 'kickoff_date': str(kickoff_date.date()),
        'previous_roster_date': str(last_date.date()),
        'previous_roster_players': len(combined),
        'valued_players': int(combined['market_value_in_eur'].notna().sum()),
        'coverage': float(combined['market_value_in_eur'].notna().mean()),
        'observed_previous_squad_value_eur': float(combined['market_value_in_eur'].sum(min_count=1)),
        'mean_valuation_age_days': float(combined['valuation_age_days'].mean()),
    }

if __name__ == '__main__':
    games = pd.read_csv(RAW / 'games.csv', parse_dates=['date'])
    # Select an actual training-period fixture, without using its score.
    fixture = games[(games['competition_id'] == 'GB1') &
                    (games['season'] == 2022)].sort_values('date').iloc[100]
    pieces = []
    for chunk in pd.read_csv(RAW / 'game_lineups.csv',
                             usecols=['game_id', 'date', 'club_id', 'player_id'], chunksize=100000):
        pieces.append(chunk[chunk['club_id'] == fixture['home_club_id']])
    lineups = pd.concat(pieces, ignore_index=True)
    lineups['date'] = pd.to_datetime(lineups['date'], format='%Y-%m-%d')
    valuations = pd.read_csv(RAW / 'player_valuations.csv',
                             usecols=['player_id', 'date', 'market_value_in_eur'])
    valuations['date'] = pd.to_datetime(valuations['date'], format='%Y-%m-%d')
    rows, summary = previous_squad_value(fixture['home_club_id'], fixture['date'], lineups, valuations)
    rows.to_csv(OUT / 'valuation_example_players.csv', index=False)
    (OUT / 'valuation_example.json').write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))
    # Timestamp caveat: this assumes a valuation's date is when it was available.
    # Publication/revision timestamps are not provided, so that is not fully verified.
