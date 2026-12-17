"""Person 2: reproducible preparation and validation-only stage comparison.
Run from repository root: python notebooks/person2_preparation.py
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / 'results/preparation/matches_cleaned_AUDIT_NOT_MODEL_INPUT.csv'
IDENTITY = ['Div', 'HomeTeam', 'AwayTeam']
CATEGORIES = IDENTITY + ['month']
HISTORY = [f'{side}_{name}' for side in ['home', 'away'] for name in
           ['rest_days', 'prior_matches', 'points_last5', 'goal_difference_last5']]
FORM = [c for c in HISTORY if c.endswith('last5')]
CANDIDATES = {
    'all_history': CATEGORIES + HISTORY,
    'form_only': CATEGORIES + FORM,
    'form_and_rest': CATEGORIES + FORM + [c for c in HISTORY if c.endswith('rest_days')],
    'identity_calendar': CATEGORIES,
}
LABELS = ['H', 'D', 'A']
CORE = IDENTITY + ['FTR', 'FTHG', 'FTAG']


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_input(path=AUDIT):
    """Require Person 1's integrated input to match the team's fixed match IDs."""
    raw = pd.read_csv(path, low_memory=False, dtype={c: str for c in IDENTITY + ['FTR']})
    manifest = pd.read_csv(ROOT / 'data/split_manifest.csv', parse_dates=['date']).set_index('match_id')
    targets = pd.read_csv(ROOT / 'results/preparation/targets_SEPARATE.csv').set_index('match_id')['target']
    require(set(CORE + ['match_id', 'season_start']) <= set(raw), 'Missing core fields')
    require('Date' in raw or 'date' in raw, 'Missing date field')
    require(raw.match_id.notna().all() and raw.match_id.is_unique,
            'Resolve missing or duplicate match IDs with Person 1 before fixed-cohort comparison')
    require(manifest.index.is_unique and targets.index.is_unique, 'Duplicate manifest or target IDs')
    require(set(raw.match_id) == set(manifest.index) == set(targets.index), 'Match cohort differs from manifest')
    require(set(manifest.split) == {'train', 'validation', 'test'}, 'Invalid split names')
    for split, start, end in [('train', 2015, 2022), ('validation', 2023, 2023), ('test', 2024, 2025)]:
        require(manifest.loc[manifest.split == split, 'season_start'].between(start, end).all(), 'Wrong split season')
    require(manifest.loc[manifest.split == 'train', 'date'].max() < manifest.loc[manifest.split == 'validation', 'date'].min(), 'Train/validation overlap')
    require(manifest.loc[manifest.split == 'validation', 'date'].max() < manifest.loc[manifest.split == 'test', 'date'].min(), 'Validation/test overlap')
    return raw.set_index('match_id').loc[manifest.index], manifest, targets.loc[manifest.index]


def clean_matches(raw, manifest, targets):
    """Standardize key fields; report anomalies instead of guessing repairs."""
    clean = raw.copy()
    for c in IDENTITY + ['FTR']:
        clean[c] = clean[c].str.strip().replace('', np.nan)
    clean['FTR'] = clean['FTR'].str.upper()
    require(clean[CORE].notna().all().all(), 'Missing core match field; investigate instead of imputing targets')
    for c in ['FTHG', 'FTAG']:
        clean[c] = pd.to_numeric(clean[c], errors='coerce')
        require((clean[c].notna() & clean[c].ge(0) & clean[c].mod(1).eq(0)).all(), f'Invalid {c}')
    require(clean['Div'].isin(['E0', 'D1', 'F1', 'I1', 'SP1']).all(), 'Unknown league')
    require(clean.HomeTeam.ne(clean.AwayTeam).all(), 'Home and away teams coincide')
    require(clean.FTR.isin(LABELS).all(), 'Invalid target')
    expected = np.where(clean.FTHG > clean.FTAG, 'H', np.where(clean.FTHG < clean.FTAG, 'A', 'D'))
    require((expected == clean.FTR).all(), 'Score/result disagreement')
    require(clean.FTR.eq(targets).all(), 'Source labels disagree with team target file')
    for c in ['Date', 'date']:
        if c in clean:
            values = clean[c].astype('string').str.strip()
            parsed = pd.to_datetime(values, format='%d/%m/%Y', errors='coerce')
            for fmt in ['%d/%m/%y', '%Y-%m-%d']:
                parsed = parsed.fillna(pd.to_datetime(values, format=fmt, errors='coerce'))
            require(parsed.notna().all() and parsed.eq(manifest.date).all(), f'{c} disagrees with manifest')
    clean['date'] = manifest.date
    require(pd.to_numeric(clean.season_start, errors='coerce').eq(manifest.season_start).all(), 'Wrong source season')
    clean['season_start'] = manifest.season_start
    require(not clean.duplicated(['Div', 'season_start', 'HomeTeam', 'AwayTeam']).any(), 'Duplicate fixture key')
    ids = clean.Div + '_' + clean.date.dt.strftime('%Y%m%d') + '_' + clean.HomeTeam + '_' + clean.AwayTeam
    require((ids.to_numpy() == clean.index.to_numpy()).all(), 'Normalized IDs disagree with manifest')
    return clean


def transform_matches(clean):
    """Make earlier-date history, never use the current match result in X."""
    base = clean.reset_index()[['match_id', 'date', 'Div', 'HomeTeam', 'AwayTeam', 'FTHG', 'FTAG', 'FTR']]
    home = base.rename(columns={'HomeTeam': 'team', 'FTHG': 'gf', 'FTAG': 'ga'})
    away = base.rename(columns={'AwayTeam': 'team', 'FTAG': 'gf', 'FTHG': 'ga'})
    home['side'], away['side'] = 'home', 'away'
    home['points'] = home.FTR.map({'H': 3, 'D': 1, 'A': 0})
    away['points'] = away.FTR.map({'H': 0, 'D': 1, 'A': 3})
    cols = ['match_id', 'date', 'Div', 'team', 'side', 'gf', 'ga', 'points']
    long = pd.concat([home[cols], away[cols]], ignore_index=True).sort_values(['date', 'match_id'])
    require(not long.duplicated(['Div', 'team', 'date']).any(), 'Same-day history requires review')
    long['goal_difference'] = long.gf - long.ga
    grouped = long.groupby(['Div', 'team'], sort=False)
    previous = grouped.date.shift(1)
    require((previous.isna() | previous.lt(long.date)).all(), 'History must precede match')
    long['rest_days'] = (long.date - previous).dt.days
    long['prior_matches'] = grouped.cumcount()
    for c in ['points', 'goal_difference']:
        long[c + '_last5'] = grouped[c].transform(lambda s: s.shift(1).rolling(5, min_periods=1).mean())
    result = clean[IDENTITY].copy()
    result['month'] = clean.date.dt.month.astype(str)
    names = ['rest_days', 'prior_matches', 'points_last5', 'goal_difference_last5']
    for side in ['home', 'away']:
        history = long.loc[long.side == side].set_index('match_id')[names].add_prefix(side + '_')
        result = result.join(history, validate='one_to_one')
    return result[CATEGORIES + HISTORY]


def make_model(columns):
    """Identical estimator and required input encoding for all stages."""
    cats = [c for c in columns if c in CATEGORIES]
    nums = [c for c in columns if c in HISTORY]
    require(set(columns) == set(cats + nums), 'Feature not approved by allowlist')
    transformers = [('categorical', Pipeline([
        ('impute', SimpleImputer(strategy='constant', fill_value='Unknown')),
        ('encode', OneHotEncoder(handle_unknown='ignore'))]), cats)]
    if nums:
        transformers.append(('numeric', Pipeline([
            ('impute', SimpleImputer(strategy='median', add_indicator=True)),
            ('scale', StandardScaler())]), nums))
    return Pipeline([('prepare', ColumnTransformer(transformers, remainder='drop')),
                     ('classifier', LogisticRegression(max_iter=2000))])


def score(y, pred):
    return float(f1_score(y, pred, labels=LABELS, average='macro', zero_division=0))


def select_features(X, targets, manifest, model_factory=make_model):
    """Select using three expanding folds entirely inside the training split."""
    rows = []
    for season in [2020, 2021, 2022]:
        train = manifest.split.eq('train') & manifest.season_start.lt(season)
        valid = manifest.split.eq('train') & manifest.season_start.eq(season)
        require(manifest.loc[train, 'date'].max() < manifest.loc[valid, 'date'].min(), 'Fold overlap')
        for name, columns in CANDIDATES.items():
            model = model_factory(columns)
            model.fit(X.loc[train, columns], targets.loc[train])
            pred = model.predict(X.loc[valid, columns])
            rows.append({'validation_season': season, 'feature_set': name, 'macro_f1': score(targets.loc[valid], pred)})
    folds = pd.DataFrame(rows)
    means = folds.groupby('feature_set').macro_f1.mean().sort_values(ascending=False)
    # In a tie prefer the smaller set, then name for deterministic output.
    selected = sorted(means.index, key=lambda n: (-means[n], len(CANDIDATES[n]), n))[0]
    return selected, folds


def build_stages(path=AUDIT, model_factory=make_model):
    """Person 3 API: return all aligned stage matrices, y, manifest, selection evidence."""
    raw, manifest, targets = load_input(path)
    clean = clean_matches(raw, manifest, targets)
    transformed = transform_matches(clean)
    chosen, folds = select_features(transformed, targets, manifest, model_factory)
    stages = {'Baseline': raw[IDENTITY].copy(), 'Cleaning': clean[IDENTITY].copy(),
              'Transformation': transformed, 'Feature selection': transformed[CANDIDATES[chosen]].copy()}
    return stages, targets, manifest, chosen, folds


def run(path=AUDIT, out=ROOT / 'results/person2'):
    out.mkdir(parents=True, exist_ok=True)
    raw, manifest, targets = load_input(path)
    clean = clean_matches(raw, manifest, targets)
    stages, targets, manifest, chosen, folds = build_stages(path)
    X = stages['Transformation']
    # Change current/future results starting on a training date; earlier-date features must be identical.
    cutoff = pd.Timestamp('2021-01-01')
    changed = clean.copy()
    changed.loc[changed.date.ge(cutoff), ['FTHG', 'FTAG']] = [99, 0]
    changed.loc[changed.date.ge(cutoff), 'FTR'] = 'H'
    pd.testing.assert_frame_equal(X.loc[clean.date.le(cutoff)], transform_matches(changed).loc[clean.date.le(cutoff)])
    for side in ['home', 'away']:
        first = X[f'{side}_prior_matches'].eq(0)
        require(X.loc[first, [f'{side}_rest_days', f'{side}_points_last5', f'{side}_goal_difference_last5']].isna().all().all(), 'First match contains history')
        require(X[f'{side}_points_last5'].dropna().between(0, 3).all(), 'Invalid rolling points')
        require(X[f'{side}_rest_days'].dropna().gt(0).all(), 'Invalid rest days')
    snapshot = Path(path).resolve() == AUDIT.resolve()
    if snapshot:
        existing = pd.read_csv(ROOT / 'results/preparation/prematch_features.csv', dtype={'month': str}).set_index('match_id')
        pd.testing.assert_frame_equal(X, existing.loc[X.index, X.columns], check_dtype=False)
    raw_missing = raw.isna().sum().rename('missing').to_frame()
    raw_missing['fraction'] = raw_missing.missing / len(raw)
    raw_missing.to_csv(out / 'input_missingness.csv')
    pd.DataFrame({'missing': X.isna().sum(), 'fraction': X.isna().mean()}).to_csv(out / 'feature_missingness.csv')
    folds.to_csv(out / 'training_fold_selection.csv', index=False)
    train, valid = manifest.split.eq('train'), manifest.split.eq('validation')
    rows = []
    for name, matrix in stages.items():
        require(matrix.index.equals(targets.index), 'Stage rows misaligned')
        model = make_model(list(matrix.columns))
        model.fit(matrix.loc[train], targets.loc[train])
        pred = model.predict(matrix.loc[valid])
        rows.append({'stage': name, 'macro_f1': score(targets.loc[valid], pred),
                     'feature_count_before_encoding': len(matrix.columns), 'evaluation_split': 'validation_2023',
                     'baseline_status': 'already_cleaned_snapshot' if snapshot else 'supplied_input_unverified_raw_status'})
    scores = pd.DataFrame(rows)
    scores['delta_from_baseline'] = scores.macro_f1 - scores.macro_f1.iloc[0]
    scores.to_csv(out / 'validation_stage_scores.csv', index=False)
    checks = {'input': str(Path(path).resolve().relative_to(ROOT)) if Path(path).resolve().is_relative_to(ROOT) else str(path),
              'input_sha256': hashlib.sha256(Path(path).read_bytes()).hexdigest(),
              'input_rows': len(raw), 'input_columns_including_match_id': len(raw.columns) + 1,
              'versions': {'pandas': pd.__version__, 'numpy': np.__version__, 'scikit_learn': sklearn.__version__},
              'exact_duplicate_rows': int(raw.reset_index().duplicated().sum()),
              'duplicate_fixture_keys': int(clean.duplicated(['Div', 'season_start', 'HomeTeam', 'AwayTeam']).sum()),
              'missing_core_values': int(clean[CORE].isna().sum().sum()), 'invalid_targets': int((~clean.FTR.isin(LABELS)).sum()),
              'identity_cells_changed_by_cleaning': int((raw[IDENTITY] != clean[IDENTITY]).sum().sum()),
              'rows_removed': len(raw)-len(clean), 'score_label_consistency': 'passed',
              'date_and_manifest_consistency': 'passed', 'current_future_outcome_invariance': 'passed',
              'first_match_history_missing': 'passed', 'rolling_points_and_rest_ranges': 'passed',
              'matches_existing_features': 'passed' if snapshot else 'not_checked_different_input',
              'split_counts': {k: int(v) for k,v in manifest.split.value_counts().items()},
              'selected_group': chosen, 'stage_columns': {k: list(v.columns) for k,v in stages.items()},
              'test_scored': False, 'transfermarkt_included': False}
    if {'AS','AST','HS','HST'} <= set(clean):
        checks['shots_on_target_exceed_shots'] = int(((clean.AST > clean.AS) | (clean.HST > clean.HS)).sum())
    (out / 'checks.json').write_text(json.dumps(checks, indent=2) + '\n')
    print(scores.to_string(index=False))
    print('\nSelected on training folds:', chosen)
    return scores, checks, folds


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=AUDIT)
    parser.add_argument('--out', type=Path, default=ROOT / 'results/person2')
    args = parser.parse_args()
    run(args.input, args.out)
