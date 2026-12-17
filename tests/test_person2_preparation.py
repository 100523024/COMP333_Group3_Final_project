"""Run from the repository root: python -m unittest discover -s tests -p 'test_person2_preparation.py' -v"""
import unittest
from pathlib import Path
import sys
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'notebooks'))
from person2_preparation import load_input, clean_matches, transform_matches, make_model, IDENTITY


class PreparationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw, cls.manifest, cls.targets = load_input()
        cls.clean = clean_matches(cls.raw, cls.manifest, cls.targets)
        cls.features = transform_matches(cls.clean)

    def test_whitespace_normalized(self):
        subset = self.raw.iloc[:2].copy()
        key = subset.index[0]
        subset.loc[key, 'HomeTeam'] = ' ' + subset.loc[key, 'HomeTeam'] + ' '
        fixed = clean_matches(subset, self.manifest.loc[subset.index], self.targets.loc[subset.index])
        self.assertEqual(fixed.loc[key, 'HomeTeam'], self.raw.loc[key, 'HomeTeam'])

    def test_invalid_target_rejected(self):
        subset = self.raw.iloc[:2].copy()
        subset.loc[subset.index[0], 'FTR'] = 'X'
        with self.assertRaisesRegex(ValueError, 'Invalid target'):
            clean_matches(subset, self.manifest.loc[subset.index], self.targets.loc[subset.index])

    def test_missing_target_rejected(self):
        subset = self.raw.iloc[:2].copy()
        subset.loc[subset.index[0], 'FTR'] = None
        with self.assertRaisesRegex(ValueError, 'Missing core'):
            clean_matches(subset, self.manifest.loc[subset.index], self.targets.loc[subset.index])

    def test_wrong_date_rejected(self):
        subset = self.raw.iloc[:2].copy()
        subset.loc[subset.index[0], 'Date'] = '01/01/1900'
        with self.assertRaisesRegex(ValueError, 'disagrees with manifest'):
            clean_matches(subset, self.manifest.loc[subset.index], self.targets.loc[subset.index])

    def test_duplicate_fixture_rejected(self):
        subset = self.raw.iloc[:2].copy()
        duplicate = pd.concat([subset, subset.iloc[[0]]])
        with self.assertRaisesRegex(ValueError, 'Duplicate fixture key'):
            clean_matches(duplicate, self.manifest.loc[subset.index].reindex(duplicate.index),
                          self.targets.loc[subset.index].reindex(duplicate.index))

    def test_leaking_feature_rejected(self):
        with self.assertRaisesRegex(ValueError, 'not approved'):
            make_model(IDENTITY + ['FTHG'])

    def test_manual_previous_five(self):
        # Independent calculation for both teams, using a training fixture only.
        key = 'E0_20210815_Newcastle_West Ham'
        game = self.clean.loc[key]
        for side, team in [('home', game.HomeTeam), ('away', game.AwayTeam)]:
            previous = self.clean[(self.clean.Div == game.Div) & (self.clean.date < game.date) &
                                  ((self.clean.HomeTeam == team) | (self.clean.AwayTeam == team))].sort_values('date')
            points, diffs = [], []
            for _, match in previous.tail(5).iterrows():
                home = match.HomeTeam == team
                points.append(1 if match.FTR == 'D' else 3 if (home and match.FTR == 'H') or (not home and match.FTR == 'A') else 0)
                diffs.append((match.FTHG - match.FTAG) * (1 if home else -1))
            self.assertAlmostEqual(self.features.loc[key, side + '_points_last5'], sum(points)/5)
            self.assertAlmostEqual(self.features.loc[key, side + '_goal_difference_last5'], sum(diffs)/5)
            self.assertEqual(self.features.loc[key, side + '_rest_days'], (game.date - previous.date.iloc[-1]).days)
            self.assertEqual(self.features.loc[key, side + '_prior_matches'], len(previous))


if __name__ == '__main__':
    unittest.main()
