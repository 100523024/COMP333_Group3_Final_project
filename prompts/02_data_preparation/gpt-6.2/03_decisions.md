# Data preparation decisions

Final implementation decisions, recorded at Person 2's request using the LLM's recommendations and validation results. Approved/Denied describes the chosen approach, not an independently performed human review.

| Suggestion | Decision | Reason / check |
|---|---|---|
| Normalize names, labels and dates | Approved | Match IDs and dates agree with the manifest. |
| Drop every incomplete row | Denied | Many optional fields are missing; valid matches should be kept. |
| Fill all missing values with zero | Denied | Missing history is not zero performance. |
| Use median imputation, missing indicators and training-only scaling | Approved | Handles missing history without fitting on test data. |
| Automatically keep the first duplicate | Denied | Conflicting fixtures need investigation; no duplicates found. |
| Flag inconsistent statistics instead of guessing corrections | Approved | One shots inconsistency found; the field is excluded from predictors. |
| Use current-match scores, shots or outcomes as predictors | Denied | These leak the result. |
| Add earlier-match form, rest, prior-match counts and month | Approved | Reproduced existing features; current/future-result leakage check passed. |
| Use unverified Transfermarkt values | Denied for now | Team/date joins are not yet approved. |
| Use one-hot encoding for teams and league | Approved | Avoids arbitrary numeric rankings. |
| Select using random splits or test results | Denied | Use chronological training folds instead. |
| Keep all 12 features after comparing four groups | Approved | Highest training-fold mean macro-F1: 0.414992. |
| Force feature removal or hide negative deltas | Denied | Validation delta of -0.008054 is reported as measured. |
| Treat the available snapshot as a true raw baseline | Denied | It was already cleaned; final raw comparison is pending. |

Evidence: `results/person2/checks.json`, `test_log.txt`, `input_missingness.csv`, `feature_missingness.csv`, `training_fold_selection.csv`, and `validation_stage_scores.csv`.

Second-LLM comparison remains open until Person 4 obtains the actual response.
