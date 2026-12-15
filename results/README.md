# Experiment results

The CSV files currently contain **headers only**. No model scores, LLM comparisons, or completed verification findings have been recorded yet.

| File | Purpose |
| --- | --- |
| `improvement_table.csv` | Baseline and cumulative cleaning, transformation, and feature-selection results. |
| `llm_comparison.csv` | Evidence comparing the two LLMs at integration, preparation, modeling, and testing. |
| `direct_llm_comparison.csv` | Baseline, final trained pipeline, and direct LLM scores on the same held-out matches. |
| `dataset_awareness.csv` | Actual awareness probes performed before revealing the requested answers. |

## Recording results

- Use `macro_f1` as the metric name consistently. Fix the three outcome labels H/D/A and the scoring convention before comparing experiments.
- Give each fixed split a stable `split_id` and save or reference its match IDs. Matching test counts alone does not prove that two experiments used the same matches.
- Record the baseline row and then the cumulative stages `cleaning`, `transformation`, and `feature_selection` in `improvement_table.csv`.
- Compute `delta_vs_baseline = new_score - baseline_score`. A negative F1 delta is a deterioration. Preserve actual results even when a change does not help.
- Keep the classifier and settings fixed for the preparation comparison. Document an additional classifier comparison as a separate experiment.
- In `direct_llm_comparison.csv`, identify each predictor and its actual model version or saved model configuration. Link to prediction files containing one output for every frozen test match.
- Save exact prompts and responses under `prompts/`. Link comparison rows to those records and to the relevant code or verification evidence.
- Save prediction files and supporting charts here when they exist. Do not fill missing evidence with sample scores.

Use training/validation results to choose the pipeline, then evaluate the agreed variants on the common final test set. Keep validation results distinguishable from final test results.
