# Results: what is measured

- `preparation/`: website-based profiles, causal checks, integration exceptions,
  training-fold feature comparison, validation metrics and a valuation prototype.
- `improvement_table.csv`: one row per preparation stage, three rows in total. Empty
  numeric cells mean **not measured**, never zero. All three are filled in; the baseline
  column reads 0.407519 and the three stages score 0.407519, 0.399430 and 0.399430.
- `metrics_detail.csv`: macro-F1, accuracy and per-class figures for every stage on validation and test.
- `llm_stage_comparison.csv`: one row per stage. Modeling carries both models; the preparation stages still read `second_model_pending`. The `llm_a` and `llm_b` columns are filled per stage and do not define the team's LLM A and LLM B.
- `final_test_comparison.csv`: both trained-pipeline rows are measured on the same 3,504 test matches, 0.391076 for the baseline and 0.400184 for the final model. The two `direct_llm_*` rows are `not_run`.
- `preparation_effects_report.md`: the full argument stage by stage. `validation_metrics.json` and the two `test_predictions*.csv` files hold the metrics and the predictions behind it.

`preparation/validation_metrics.json` stores the preparation run's own score for the selected
history feature group: validation macro-F1 0.3998969 and draw recall 0.0345572. These are
**validation**, not test, scores.

The stage table reports 0.3994300 for the same stage instead, produced by
`notebooks/baseline_and_improvement.py` on the same 12 columns and the same 1,752
matches. The gap is one predicted draw out of 1,752, so quote one number, not an
average of both.

`data/feature_contract.json` records `test_scored: true` because the test set has
been scored. `preparation/checks.json` still shows false, because that file is the
record of the preparation run, written before any scoring took place.

For final prediction files, use unique `match_id,prediction` rows with H/D/A
values and exactly the test IDs from `data/split_manifest.csv`. Save predictions
before joining true targets to score them. Keep the same test IDs and macro-F1
definition across trained-model and direct-LLM results.
