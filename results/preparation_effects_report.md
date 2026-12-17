# Baseline and preparation effects

Rerun with `python notebooks/baseline_and_improvement.py`.

---

## 1. What this report answers

The submission requires a true pre-preparation baseline, then one score per preparation stage, all on the same fixed evaluation protocol, plus the test-set scores the course asks for on the same held-out set.

The protocol is fixed across every row:

- one metric, macro-F1 over H / D / A, `average="macro"`, `zero_division=0`
- one model: `OneHotEncoder(handle_unknown="ignore")` on the categorical columns, `SimpleImputer(median, add_indicator=True)` and `StandardScaler` on the numeric ones, then `LogisticRegression(max_iter=2000)`
- no hyperparameter tuning between rows, so the only thing changing is the input columns
- the same 1,752 validation matches for the improvement table
- the test set is used for final reporting only and never to choose between configurations

The season labels are start years, so the three sets are these date ranges and they do not overlap: train 2015-08-07 to 2023-06-04, validation 2023-08-11 to 2024-06-02, test 2024-08-15 to 2026-05-24. Checked against the `date` column of `data/split_manifest.csv`.

The feature set comes from `data/feature_contract.json` and nothing else: division, home team, away team, month and eight pre-match historical features. Every row in every table is built from those columns, so the comparison between stages is not confounded by a changing feature pool.

---

## 2. Headline results

### Improvement table, 2023 validation, 1,752 matches

| Stage | Baseline | New | Delta |
|---|---|---|---|
| Cleaning | 0.407519 | 0.407519 | 0.000000 |
| Transformation | 0.407519 | 0.399430 | −0.008089 |
| Feature selection | 0.407519 | 0.399430 | −0.008089 |

The feature selection row repeats the transformation row: dropping `Div` was rejected by two of the three training folds, so the final model keeps `Div` and the stage changes nothing.

The preparation run stored its own score for the transformation stage, validation macro-F1 0.3998969 in `results/preparation/validation_metrics.json`. The table above reports 0.399430 for the same stage, from `notebooks/baseline_and_improvement.py` on the same 12 columns and the same 1,752 matches. The gap is one predicted draw out of 1,752, and `results/README.md` keeps the two apart.

### Test set, 3,504 matches, scored after every choice was frozen

| Fitting window | Baseline | Final | Gap |
|---|---|---|---|
| Train + validation, 2015 to 2023 | 0.391076 | 0.400184 | +0.0091 |
| Train only, 2015 to 2022 | 0.385332 | 0.397786 | +0.0125 |

---

## 3. What the three stages show

### 3.1 The cleaning delta is zero for a structural reason

The raw download is 19,765 rows. Cleaning removes exactly two records, and both are completely blank rows with no teams, no score and no odds:

- `1516/F1.csv` row 382
- `1516/I1.csv` row 382

Those two rows have no label. Any model drops them at `dropna(subset=["target"])`, so no fit sees a single row that cleaning removed. The baseline reads all 19,765 rows, the cleaned path reads 19,763, and both yield the same 14,507-match training split, so the zero is structural rather than a missing measurement. The script prints both counts on every run so anyone can check it.

`data/raw_for_baseline_19765.csv` holds those rows reduced to the columns the baseline reads, because the downloaded originals are excluded from Git for size. Neither blank row has an id in the source, so they carry placeholder ids, `BLANK_1516_F1_row382` and `BLANK_1516_I1_row382`. The three odds columns are kept as they appear in the source, so nothing is invented for those rows. The model does not read them.

The real data quality work sat in integration, where 664 unmatched rows, 6 date disagreements and 2 score disagreements were recorded in `results/preparation/checks.json` instead of being forced into the model.

### 3.2 The transformation effect has opposite signs on validation and on test

The same eight historical features, the same model, two evaluation sets:

| Evaluation set | Baseline | Transformed | Delta |
|---|---|---|---|
| 2023 validation | 0.407519 | 0.399430 | −0.008089 |
| Test, fit on train + validation | 0.391076 | 0.400184 | +0.0091 |
| Test, fit on train only | 0.385332 | 0.397786 | +0.0125 |

The transform loses about 0.008 on validation and gains about 0.01 on test. A difference this small at 1,752 matches sits inside the noise band, and the sign depends on which set you look at.

### 3.3 Feature selection was rejected by the training folds

The decision to drop `Div` was made from the three training folds only, never from 2023:

| Training fold | Keep Div | Drop Div |
|---|---|---|
| 2020 | **0.4116** | 0.4108 |
| 2021 | **0.4131** | 0.4121 |
| 2022 | 0.4214 | **0.4225** |

Only one fold of three supports dropping the column. `Div` is also close to a function of `HomeTeam`, since each club plays in one division within a season, but redundancy alone is not enough to remove a column when the folds do not support it. The final model keeps `Div`, and that is why the feature selection row equals the transformation row.

This is recorded in the `notes` column of `improvement_table.csv`.

---

## 4. One data source we did not use

`data/feature_contract.json` has `transfermarkt_features_included: false`, so the model uses football-data only, one source out of the two we registered.

The reason is that there is no approved team-name mapping between Transfermarkt and football-data. Team names differ in spelling and in punctuation across the two sources, and a wrong join silently attaches another club's squad value to a match. A wrong join is worse than no join, so the column was dropped rather than guessed.

The model uses one of the two registered sources; `data/feature_contract.json` records why.

---

## 5. The per-class numbers

On 2023 validation the final model reaches F1 0.623 for home win, 0.060 for draw and 0.515 for away win. Draws are about 26 percent of the validation matches and the model almost never predicts one: it predicts 67 draws out of 1,752 matches while 463 draws actually occur, so recall on draws is 0.035. On the 3,504 test matches the same pattern holds, 182 predicted draws against 883 real ones.

Three fixed baselines on the same 1,752 matches show what that number means. Our model sits in the first row for comparison.

| Predictor | Accuracy | Macro-F1 | F1 draw |
|---|---|---|---|
| Our model | 0.502283 | 0.399430 | 0.060377 |
| Always home win | 0.430936 | 0.200771 | 0.000000 |
| Always draw | 0.264269 | 0.139353 | 0.418059 |
| Always away win | 0.304795 | 0.155731 | 0.000000 |

Four readings follow.

The model ranks draws low, it does not ignore them. Mean predicted draw probability is 0.244 against a base rate of 0.264, so the probabilities sit in roughly the right place, but draw is the largest of the three on only 3.8 percent of rows. An argmax rule cannot return a class that is almost never the maximum, and a class that is almost never predicted cannot earn a useful F1. That is the mechanism, and no extra feature changes it while the rule stays.

Draw F1 read alone is a trap. Always predicting draw scores draw F1 0.418, higher than our model, while accuracy falls to 0.264 and macro-F1 to 0.139. This is why every table in this report carries accuracy beside macro-F1.

The features help, narrowly. Log loss is 1.012 for our model against 1.077 for the training class prior, which is the cleanest single statement of what the whole preparation effort bought.

Always predicting a home win gives accuracy 0.431 and macro-F1 0.201, only 0.07 accuracy below our model while predicting nothing at all. On the same matches our model scores 0.502 and 0.399.

One limitation: 106 validation rows, 6.05 percent, contain a team that never appears in the training seasons, namely Heidenheim, Le Havre and Luton. `handle_unknown="ignore"` keeps the pipeline running, but those rows are scored on team effects the model has never seen.

Accuracy alone is 0.502, so the per-class breakdown is reported beside it.

---

## 6. Files

All under `results/`.

| File | What it is |
|---|---|
| `improvement_table.csv` | the improvement table, one row per preparation stage, with notes |
| `final_test_comparison.csv` | `baseline_pipeline` and `trained_pipeline` scored on the same test matches; the two `direct_llm_*` rows are `not_run` |
| `metrics_detail.csv` | macro-F1, accuracy and per-class F1 for every stage and split |
| `validation_metrics.json` | full 2023 metrics, including the training-fold comparison |
| `test_predictions.csv` | 3,504 test predictions of the final model, `match_id,prediction` |
| `test_predictions_baseline.csv` | same test matches, baseline model, the file the `baseline_pipeline` row points to |

Supporting inputs live at `notebooks/baseline_and_improvement.py`, `data/raw_for_baseline_19765.csv`, `prompts/modeling/gpt-6-luna/01_metric_and_baseline.md`, `prompts/modeling/claude-haiku-5.5/02_critique_of_gpt6_luna_answer.md`, `prompts/modeling/03_dataset_awareness_check.md` and `prompts/modeling/decisions_and_validation.md`.

The raw file must travel with the code. `data/raw_web/` is excluded by `.gitignore`, so the pre-cleaning rows cannot be rebuilt from the repository, and without them the baseline cannot run at all.

---

## 7. What the two models changed

Two models reviewed the metric choice and the baseline model. GPT-6 Luna answered first, and Claude Haiku 5.5 was asked to critique that answer, so the stage carries a comparison rather than two independent opinions.

The pipeline did not change. Both supported the fixed logistic regression, and the two suggestions that would have moved a score, class weights and tuned draw thresholds, were rejected because either one breaks the fixed-model comparison the assignment is built on.

The changes adopted from either model were in reporting only.

Macro-F1 stays the headline, because `data/feature_contract.json` fixes it and every stage has to be comparable on one number. Log loss is now reported beside it. Claude Haiku 5.5 argued that macro-F1 scores the argmax rule as much as the model and asked for log loss against the training prior. The measured pair, 1.012 against 1.077, makes that point better than either model made it in prose.

The always-draw baseline entered the report, because it shows a predictor reaching draw F1 0.418 while accuracy falls to 0.264.

The unseen-team count entered the report as a limitation, 106 rows or 6.05 percent of validation.

GPT-6 Luna's two checkable claims were tested. It said always predicting home gives about 0.43 accuracy, measured 0.431, and macro-F1 near 0.2, measured 0.201. Both hold exactly. It also said the low draw F1 is mostly the argmax rule, which our own probabilities support.

One claim was dropped. GPT-6 Luna cited a published study stating that a logistic model detected no draws. Neither model could confirm it and neither could we, so it is absent from this report.

The full record, with both prompts, both answers and every recomputation, is in `prompts/modeling/decisions_and_validation.md`.

---

## 8. Reproducing

From the repository root:

```
python notebooks/baseline_and_improvement.py
```

In Colab, set `ROOT` to `/content/COMP333_Group3_Final_project` first. The run rewrites every file listed in section 6 and prints each stage as it goes.

To check any single row independently:

```python
import pandas as pd
from sklearn.metrics import f1_score

y = pd.read_csv("results/preparation/targets_SEPARATE.csv", index_col=0)["target"]
p = pd.read_csv("results/test_predictions_baseline.csv", index_col=0)["prediction"]
print(f1_score(y.loc[p.index], p, labels=["H", "D", "A"], average="macro", zero_division=0))
# 0.39107585518173166, the value in the baseline row
```
