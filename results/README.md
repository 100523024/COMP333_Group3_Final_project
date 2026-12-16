# Results: what is measured

- `preparation/`: website-based profiles, causal checks, integration exceptions,
  training-fold feature comparison, validation metrics and a valuation prototype.
- `improvement_table.csv`: assignment-format template. Empty numeric cells mean
  **not measured**, never zero. The raw baseline and three stage deltas are pending.
- `llm_stage_comparison.csv`: actual first-model evidence with second-model gaps.
- `final_test_comparison.csv`: final same-test comparison template; no test has run.

The selected history feature group achieved validation macro-F1 0.3998969 and
draw recall 0.0345572. These are **validation**, not test, scores. Do not report
them as evidence of final success or an improvement over a raw-data baseline.

For final prediction files, use unique `match_id,prediction` rows with H/D/A
values and exactly the test IDs from `data/split_manifest.csv`. Save predictions
before joining true targets to score them. Keep the same test IDs and macro-F1
definition across trained-model and direct-LLM results.
