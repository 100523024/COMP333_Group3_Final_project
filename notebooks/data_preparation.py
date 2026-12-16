# %% Setup: only fresh website downloads inside this repository
"""Run: python notebooks/data_preparation.py

First run download_sources.py and audit_sources.py.
Requires pandas, numpy and scikit-learn. No neighboring folder is read.
Prediction protocol: before each match, using results from earlier dates.
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, classification_report

ROOT = Path(__file__).resolve().parents[1] if '__file__' in globals() else Path.cwd()
if ROOT.name == 'notebooks':
    ROOT = ROOT.parent
RAW = ROOT / 'data' / 'raw_web'
OUT = ROOT / 'results' / 'preparation'
OUT.mkdir(parents=True, exist_ok=True)
LEAGUES = {'E0': 'GB1', 'F1': 'FR1', 'SP1': 'ES1', 'D1': 'L1', 'I1': 'IT1'}
checks = {}

# %% Cleaning: inspect individual CSVs before combining
parts = []
blank_records = []
files = sorted((RAW / 'football_data').glob('*/*.csv'))
assert len(files) == 55, 'Expected five top divisions across eleven completed seasons.'
for path in files:
    data = pd.read_csv(path, encoding='utf-8-sig', dtype='string')
    data.columns = data.columns.str.strip().str.removeprefix('\ufeff')
    assert data.columns.is_unique
    assert {'Div', 'Date', 'HomeTeam', 'AwayTeam', 'FTHG', 'FTAG', 'FTR'} <= set(data.columns)
    data = data.apply(lambda column: column.str.strip()).replace('', pd.NA)
    empty = data.isna().all(axis=1)  # Test BEFORE adding nonmissing provenance.
    blank_records.extend([{'file': str(path.relative_to(ROOT)), 'csv_row': int(i) + 2}
                          for i in data.index[empty]])
    data = data.loc[~empty].copy()
    assert data['Div'].eq(path.stem).all()
    dates = pd.to_datetime(data['Date'], format='%d/%m/%Y', errors='coerce')
    short_dates = pd.to_datetime(data['Date'], format='%d/%m/%y', errors='coerce')
    data['date'] = dates.fillna(short_dates)
    assert data['date'].notna().all(), f'Unparsed dates in {path}'
    data = data.assign(season_start=2000 + int(path.parent.name[:2]),
                       source_file=str(path.relative_to(ROOT)))
    parts.append(data)
fd = pd.concat(parts, ignore_index=True)
pd.DataFrame(blank_records).to_csv(OUT / 'removed_blank_records.csv', index=False)
checks['blank_source_records_removed'] = len(blank_records)
checks['match_rows'] = len(fd)
pd.DataFrame({'missing': fd.isna().sum(), 'fraction': fd.isna().mean()}).to_csv(
    OUT / 'football_data_combined_missing.csv', index_label='column')
fd.groupby(['Div', 'season_start']).size().to_csv(OUT / 'league_season_counts.csv')
fd.groupby(['Div', 'season_start'])[['Referee', 'B365H', 'AvgH']].agg(
    lambda values: values.isna().sum()).to_csv(OUT / 'missing_by_league_season.csv')

# Validate targets and counts; invalid labels are not imputed.
count_columns = ['FTHG', 'FTAG', 'HTHG', 'HTAG', 'HS', 'AS', 'HST', 'AST',
                 'HF', 'AF', 'HC', 'AC', 'HY', 'AY', 'HR', 'AR']
for column in count_columns:
    original = fd[column]
    parsed = pd.to_numeric(original, errors='coerce')
    assert not (original.notna() & parsed.isna()).any(), column
    assert (parsed.isna() | ((parsed >= 0) & parsed.mod(1).eq(0))).all(), column
    fd[column] = parsed
assert fd[['HomeTeam', 'AwayTeam', 'FTR', 'FTHG', 'FTAG']].notna().all().all()
assert fd['FTR'].isin(['H', 'D', 'A']).all()
assert fd['HomeTeam'].ne(fd['AwayTeam']).all()
expected = np.where(fd['FTHG'] > fd['FTAG'], 'H',
                    np.where(fd['FTHG'] < fd['FTAG'], 'A', 'D'))
assert (expected == fd['FTR']).all(), 'Investigate score/result disagreement.'
key = ['Div', 'season_start', 'HomeTeam', 'AwayTeam']
checks['duplicate_fixture_keys'] = int(fd.duplicated(key).sum())
assert not fd.duplicated(key).any(), 'Investigate replay/correction before dropping.'
fd['match_id'] = (fd['Div'] + '_' + fd['date'].dt.strftime('%Y%m%d') + '_' +
                  fd['HomeTeam'] + '_' + fd['AwayTeam'])
assert fd['match_id'].is_unique
fd['competition_id'] = fd['Div'].map(LEAGUES)
# Check observed 1X2 odds columns. Missing historical columns stay missing;
# do not silently equate AvgH with older BbAvH definitions.
odds_columns = ['B365H', 'B365D', 'B365A', 'AvgH', 'AvgD', 'AvgA',
                'BbAvH', 'BbAvD', 'BbAvA']
odds_issues = []
for column in odds_columns:
    parsed = pd.to_numeric(fd[column], errors='coerce')
    bad = ((fd[column].notna() & parsed.isna()) |
           (parsed.notna() & ((parsed <= 1) | ~np.isfinite(parsed))))
    if bad.any():
        issues = fd.loc[bad, ['match_id', column]].rename(columns={column: 'value'})
        issues['column'] = column
        odds_issues.append(issues)
odds_report = pd.concat(odds_issues, ignore_index=True) if odds_issues else pd.DataFrame(
    columns=['match_id', 'value', 'column'])
odds_report.to_csv(OUT / 'invalid_odds_REVIEW.csv', index=False)
checks['invalid_selected_1x2_odds'] = len(odds_report)
suspicious = ((fd['HST'] > fd['HS']) | (fd['AST'] > fd['AS']) |
              (fd['HTHG'] > fd['FTHG']) | (fd['HTAG'] > fd['FTAG'])).fillna(False)
checks['suspicious_statistic_rows'] = int(suspicious.sum())
fd.loc[suspicious].to_csv(OUT / 'statistics_REVIEW.csv', index=False)
season_from_date = fd['date'].dt.year - (fd['date'].dt.month < 7)
checks['july_season_rule_disagreements'] = int(fd['season_start'].ne(season_from_date).sum())
fd = fd.sort_values(['date', 'match_id']).reset_index(drop=True)
fd.to_csv(OUT / 'matches_cleaned_AUDIT_NOT_MODEL_INPUT.csv', index=False)

# %% Kaggle quality and integration: identities are not assumed to match
tm = pd.read_csv(RAW / 'transfermarkt' / 'games.csv')
clubs = pd.read_csv(RAW / 'transfermarkt' / 'clubs.csv')
competitions = pd.read_csv(RAW / 'transfermarkt' / 'competitions.csv')
players = pd.read_csv(RAW / 'transfermarkt' / 'players.csv')
valuations = pd.read_csv(RAW / 'transfermarkt' / 'player_valuations.csv')
transfers = pd.read_csv(RAW / 'transfermarkt' / 'transfers.csv')
for name, table, keys in [
    ('games', tm, ['game_id']), ('clubs', clubs, ['club_id']),
    ('competitions', competitions, ['competition_id']), ('players', players, ['player_id']),
    ('valuations', valuations, ['player_id', 'date']),
    ('transfers', transfers, ['player_id', 'transfer_date', 'from_club_id', 'to_club_id'])]:
    checks[name + '_duplicate_keys'] = int(table.duplicated(keys).sum())
    assert not table.duplicated(keys).any(), name
tm['date'] = pd.to_datetime(tm['date'], format='%Y-%m-%d', errors='raise')
valuations['date'] = pd.to_datetime(valuations['date'], format='%Y-%m-%d', errors='raise')
transfers['transfer_date'] = pd.to_datetime(transfers['transfer_date'], format='%Y-%m-%d', errors='raise')
assert valuations['market_value_in_eur'].ge(0).all()
checks['valuations_unknown_player'] = int((~valuations.player_id.isin(players.player_id)).sum())
checks['transfers_after_audit_date'] = int((transfers.transfer_date > pd.Timestamp('2026-12-16')).sum())
checks['games_unknown_competition'] = int((~tm.competition_id.isin(competitions.competition_id)).sum())
checks['games_unknown_home_club'] = int((~tm.home_club_id.isin(clubs.club_id)).sum())
checks['games_unknown_away_club'] = int((~tm.away_club_id.isin(clubs.club_id)).sum())
tm = tm[tm['competition_id'].isin(LEAGUES.values()) & tm['season'].between(2015, 2025)].copy()
checks['top5_games_unknown_home_club'] = int((~tm.home_club_id.isin(clubs.club_id)).sum())
checks['top5_games_unknown_away_club'] = int((~tm.away_club_id.isin(clubs.club_id)).sum())
tm = tm.rename(columns={'season': 'season_start'})
# Training-only unique-date fixtures generate REVIEW candidates, never use scores
# to discover aliases. Multiple fixtures per date are not suitable anchors.
keys = ['competition_id', 'season_start', 'date']
left = fd[fd['season_start'] <= 2022]
right = tm[tm['season_start'] <= 2022]
left = left[~left.duplicated(keys, keep=False)]
right = right[~right.duplicated(keys, keep=False)]
anchors = left.merge(right, on=keys, validate='one_to_one')
home = anchors[['competition_id', 'HomeTeam', 'home_club_id']].rename(
    columns={'HomeTeam': 'football_team', 'home_club_id': 'club_id'})
away = anchors[['competition_id', 'AwayTeam', 'away_club_id']].rename(
    columns={'AwayTeam': 'football_team', 'away_club_id': 'club_id'})
mapping = pd.concat([home, away]).groupby(
    ['competition_id', 'football_team', 'club_id']).size().reset_index(name='support')
mapping = mapping.merge(clubs[['club_id', 'name']], on='club_id', how='left', validate='many_to_one')
mapping['conflicting_ids'] = mapping.duplicated(['competition_id', 'football_team'], keep=False)
mapping['approved'] = False
mapping.to_csv(OUT / 'team_mapping_candidates_REVIEW.csv', index=False)
candidate = mapping[~mapping['conflicting_ids']]
linked = fd.copy()
for source, side in [('HomeTeam', 'home'), ('AwayTeam', 'away')]:
    lookup = candidate[['competition_id', 'football_team', 'club_id']].rename(
        columns={'football_team': source, 'club_id': side + '_club_id'})
    linked = linked.merge(lookup, on=['competition_id', source], how='left', validate='many_to_one')
keys = ['competition_id', 'season_start', 'home_club_id', 'away_club_id']
assert not tm.duplicated(keys).any()
linked = linked.merge(tm[keys + ['game_id', 'date', 'home_club_goals', 'away_club_goals']],
                      on=keys, how='left', validate='many_to_one', suffixes=('', '_tm'))
assert len(linked) == len(fd)
linked['date_agrees'] = linked['date'].eq(linked['date_tm'])
linked['score_agrees'] = (linked['FTHG'].eq(linked['home_club_goals']) &
                         linked['FTAG'].eq(linked['away_club_goals']))
matched = linked['game_id'].notna()
checks['candidate_aliases'] = len(mapping)
checks['unmatched_under_candidate_map'] = int((~matched).sum())
checks['matched_date_disagreements'] = int((matched & ~linked.date_agrees).sum())
checks['matched_score_disagreements'] = int((matched & ~linked.score_agrees).sum())
linked.loc[~matched | ~linked.date_agrees | ~linked.score_agrees].to_csv(
    OUT / 'integration_issues_REVIEW.csv', index=False)
# Candidate linkage is AUDIT ONLY until identity and date disagreements are reviewed.

# %% Transformation: earlier completed match history, target kept separate
def create_features(matches):
    home = matches[['match_id', 'date', 'Div', 'HomeTeam', 'FTHG', 'FTAG', 'FTR']].rename(
        columns={'HomeTeam': 'team', 'FTHG': 'goals_for', 'FTAG': 'goals_against'})
    away = matches[['match_id', 'date', 'Div', 'AwayTeam', 'FTAG', 'FTHG', 'FTR']].rename(
        columns={'AwayTeam': 'team', 'FTAG': 'goals_for', 'FTHG': 'goals_against'})
    home['side'], away['side'] = 'home', 'away'
    home['points'] = home['FTR'].map({'H': 3, 'D': 1, 'A': 0})
    away['points'] = away['FTR'].map({'H': 0, 'D': 1, 'A': 3})
    long = pd.concat([home, away], ignore_index=True).sort_values(['date', 'match_id'])
    assert not long.duplicated(['Div', 'team', 'date']).any(), 'Handle same-day team games explicitly.'
    long['goal_difference'] = long['goals_for'] - long['goals_against']
    groups = long.groupby(['Div', 'team'], sort=False)
    previous_date = groups['date'].shift(1)
    assert (previous_date.isna() | (previous_date < long['date'])).all()
    long['rest_days'] = (long['date'] - previous_date).dt.days
    long['prior_matches'] = groups.cumcount()
    for column in ['points', 'goal_difference']:
        long[column + '_last5'] = groups[column].transform(
            lambda values: values.shift(1).rolling(5, min_periods=1).mean())
    features = matches[['match_id', 'date', 'season_start', 'Div', 'HomeTeam', 'AwayTeam']].copy()
    history = ['rest_days', 'prior_matches', 'points_last5', 'goal_difference_last5']
    for side in ['home', 'away']:
        part = long[long['side'] == side][['match_id'] + history]
        part = part.rename(columns={c: side + '_' + c for c in history})
        features = features.merge(part, on='match_id', validate='one_to_one')
    features['month'] = features['date'].dt.month.astype(str)
    return features.set_index('match_id')

features = create_features(fd)
target = fd.set_index('match_id')['FTR'].rename('target')
assert features.index.equals(target.index)
features.to_csv(OUT / 'prematch_features.csv')
target.to_csv(OUT / 'targets_SEPARATE.csv')

# A meaningful leakage check: changing all outcomes on/after a TRAINING date
# must not alter any features on or before that date.
cutoff = pd.Timestamp('2021-01-01')
perturbed = fd.copy()
future = perturbed['date'] >= cutoff
perturbed.loc[future, ['FTHG', 'FTAG']] = [99, 0]
perturbed.loc[future, 'FTR'] = 'H'
changed = create_features(perturbed)
pd.testing.assert_frame_equal(features.loc[features.date <= cutoff], changed.loc[changed.date <= cutoff])
checks['current_and_future_outcome_invariance'] = 'passed'

# %% Feature selection: all learned preprocessing fitted within training folds
categorical = ['Div', 'HomeTeam', 'AwayTeam', 'month']
numeric = [f'{side}_{name}' for side in ['home', 'away']
           for name in ['rest_days', 'prior_matches', 'points_last5', 'goal_difference_last5']]
feature_sets = {'identity_calendar': [], 'identity_calendar_history': numeric}

def make_model(numeric_columns):
    category_steps = Pipeline([
        ('impute', SimpleImputer(strategy='constant', fill_value='Unknown')),
        ('encode', OneHotEncoder(handle_unknown='ignore'))])
    transforms = [('category', category_steps, categorical)]
    if numeric_columns:
        number_steps = Pipeline([
            ('impute', SimpleImputer(strategy='median', add_indicator=True)),
            ('scale', StandardScaler())])
        transforms.append(('number', number_steps, numeric_columns))
    return Pipeline([('prepare', ColumnTransformer(transforms, remainder='drop')),
                     ('classifier', LogisticRegression(max_iter=2000))])

X = features[categorical + numeric].copy()
X[categorical] = X[categorical].astype(object).fillna(np.nan)
X[numeric] = X[numeric].astype(float)
# This allowlist prevents scores, FTR, game IDs, odds and snapshots from entering X.
assert not {'FTR', 'FTHG', 'FTAG', 'HTHG', 'HTAG', 'HTR', 'match_id'} & set(X.columns)
fold_scores = []
for season in [2020, 2021, 2022]:
    training = features['season_start'] < season
    validation = features['season_start'] == season
    assert features.loc[training, 'date'].max() < features.loc[validation, 'date'].min()
    for name, columns in feature_sets.items():
        model = make_model(columns)
        model.fit(X.loc[training], target.loc[training])
        pred = model.predict(X.loc[validation])
        fold_scores.append({'validation_season': season, 'feature_set': name,
                            'macro_f1': f1_score(target.loc[validation], pred,
                              labels=['H', 'D', 'A'], average='macro', zero_division=0)})
folds = pd.DataFrame(fold_scores)
folds.to_csv(OUT / 'training_fold_comparison.csv', index=False)
means = folds.groupby('feature_set')['macro_f1'].mean()
chosen = means.idxmax()
# Feature choice uses training folds ONLY. 2023 is a separate validation season.
training = features['season_start'] <= 2022
validation = features['season_start'] == 2023
test = features['season_start'] >= 2024
assert features.loc[training, 'date'].max() < features.loc[validation, 'date'].min()
assert features.loc[validation, 'date'].max() < features.loc[test, 'date'].min()
model = make_model(feature_sets[chosen])
model.fit(X.loc[training], target.loc[training])
pred = model.predict(X.loc[validation])
report = classification_report(target.loc[validation], pred, labels=['H', 'D', 'A'],
                               output_dict=True, zero_division=0)
(OUT / 'validation_metrics.json').write_text(json.dumps(report, indent=2))
checks.update({'selected_group': chosen, 'training_rows': int(training.sum()),
               'validation_rows': int(validation.sum()), 'test_rows': int(test.sum()),
               'validation_macro_f1': report['macro avg']['f1-score'], 'test_scored': False})
(OUT / 'checks.json').write_text(json.dumps(checks, indent=2))
print(folds.to_string(index=False))
print(json.dumps(checks, indent=2))
# Do not tune on test. After decisions are fixed, refit on train+validation and
# evaluate test once. History updates from earlier dates are permitted by the
# user's match-by-match protocol; they never fit imputers, encoders or selectors.
