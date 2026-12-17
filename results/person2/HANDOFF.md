# Person 2 — Data preparation

## What was done

- **Cleaning:** checked 19,763 matches for missing values, duplicates, invalid dates and outcomes. No duplicate fixtures or missing core fields were found. Kept valid matches even when optional fields were missing (e.g., referee: 15,583). Flagged one inconsistent shots record rather than guessing a correction.
- **Transformation:** encoded team and league names, added month, and calculated each team's rest days, prior matches, average points and goal difference over its last five matches. History uses strictly earlier dates, across seasons within each league. Missing numeric history is median-imputed with an indicator; numeric features are scaled. All fitted preprocessing uses training data only.
- **Leakage:** excluded current-match scores, outcomes, shots, cards, odds and unverified valuations from model inputs. Earlier completed matches can update history during sequential prediction. Changing current/future results did not change earlier or same-date features. All 7 unit tests passed; generated features matched the existing feature table.
- **Selection:** compared four feature groups on expanding training folds (2020–2022). All 12 features won (mean macro-F1: 0.4150), ahead of form + rest (0.4072), form (0.4069) and identity + month (0.4020). All groups include identity and month. No test results were used to select features.

## Results (2023 validation only)

| Stage | Macro-F1 | Delta vs. baseline |
|---|---:|---:|
| Baseline | 0.407373 | 0.000000 |
| Cleaning | 0.407373 | 0.000000 |
| Transformation | 0.399319 | -0.008054 |
| Feature selection | 0.399319 | -0.008054 |

The snapshot was already cleaned, so cleaning changed nothing. Historical features won the training-fold comparison but did not improve the separate 2023 validation score. The negative delta is kept as evidence. The baseline uses league and team identities only, not the raw integrated dataset. No test scores were calculated; Transfermarkt joins remain unapproved.

## Run

From the repository root:

```bash
python -m pip install -r requirements.txt
python notebooks/person2_preparation.py
python -m unittest discover -s tests -p "test_person2_preparation.py" -v
```

The executed development notebook is `notebooks/person2_preparation.ipynb`. Checks, missingness, feature-selection scores and validation scores are in `results/person2/`. LLM records and decisions are in `prompts/02_data_preparation/`.

## Handoff to Person 3

Use `build_stages()` from `notebooks/person2_preparation.py` to get the four aligned feature tables, targets and split. For example, from the repository root:

```python
import sys
sys.path.insert(0, 'notebooks')
from person2_preparation import build_stages, make_model

stages, y, split, chosen, folds = build_stages()
```

Use the same classifier and macro-F1 for every stage. The split is train 2015–2022 (14,507), validation 2023 (1,752), test 2024–2025 (3,504), by season start. Pass the final integrated CSV with `build_stages(path='path/to/integrated.csv')`; it must match the approved manifest and targets and contain match_id, Div, HomeTeam, AwayTeam, season_start, Date/date, FTHG, FTAG and FTR. The current allowlist excludes valuations; add and validate any approved new predictors explicitly. If the classifier changes, pass the agreed `model_factory` and rerun selection. Freeze choices before scoring the same held-out matches at each stage and filling `results/improvement_table.csv`.

Person 1 still needs to provide the raw integrated input or agree on the reduced data scope. Person 4 still needs to save the genuine second-LLM critique and comparison. These provisional scores are not the official final test results.
