# Experiment plan

## Task and scope

Predict home win, draw, or away win using Football-Data and Transfermarkt. Reuse Part 1 sources, mapping, and season-based joins. Validate the target mapping before adopting canonical labels `H`, `D`, and `A`.

Use **macro-F1** over all three classes and record it in the team sheet. These are planned experiments, not measured results.

## 1. Establish the starting data

Recover the collected inputs from before cleaning. Preserve those originals and record their source, version or retrieval date, schema, row counts, and checksums where practical. Reuse the established mapping without overwriting teammates' source tables.

Check join cardinality, unmatched teams, season alignment, duplicate matches, missing squad values, and disagreements between sources. Resolve discrepancies with evidence rather than silently choosing a value.

The baseline must precede the preparation being evaluated. Do not relabel an already-cleaned Part 1 export as raw data. Document any minimum parsing or encoding required to run the estimator. If the original inputs cannot be recovered, disclose that limitation and resolve the baseline definition before claiming the required comparison is complete.

Both LLMs can review existing integration now. Label this as a current review; never invent historical prompts.

## 2. Freeze the evaluation protocol

- Create stable match IDs and chronological training, validation, and test periods.
- Resolve the evaluation cohort before experiments; document exclusions such as missing target labels.
- Prevent duplicate instances of the same match from appearing in different splits.
- Save the split IDs and reuse the identical test matches for every reported comparison.
- Choose a test size that also permits direct LLM prediction. Batch requests if necessary; do not later score the LLM on an easier subset.
- Use training and validation for choices. Reserve the test set for the final evaluation of frozen variants.
- Fit learned transformations, imputers, and feature selectors on training data only.

Use only information available before kickoff. Exclude that match's final scores and in-match statistics from predictors. Rolling form must exclude the current match. Verify the availability date of valuations: a seasonal value calculated after a match is not a valid pre-match input for it.

## 3. Measure preparation effects

Keep classifier, hyperparameters, split, seed, and metric fixed during preparation comparisons. Compare classifiers separately.

| Variant | Cumulative preparation | Required comparison |
| --- | --- | --- |
| Baseline | Declared starting representation before preparation | Baseline macro-F1, B |
| Cleaning | Baseline plus documented quality corrections | C and C − B |
| Transformation | Cleaning plus justified transformations and derived features | T and T − B |
| Feature selection | Transformation plus selection learned without test data | S and S − B |

Candidates include squad-value differences, ratios, and scale transformations. Calculate recent form only from earlier matches. Record negative deltas and explain retained or rejected changes.

## 4. Compare two LLMs throughout

Compare both LLMs at integration, preparation, modeling, and testing. Record actual names and versions, dates, prompts, complete responses, supplied context, and relevant settings in `prompts/`.

For each stage, record each LLM's proposals, team checks, human changes and reasons, and measured effects. Use comparable starting prompts. Cross-critiques between LLMs do not replace independent verification.

## 5. Dataset-awareness check

In fresh conversations, before revealing the relevant data, ask both LLMs to describe the source or complete withheld details. Keep these probes separate from prediction conversations and do not disclose held-out test outcomes. Save the exact prompts and responses.

Report observations cautiously: recognizing a public dataset does not establish row-level memorization; failure to complete a row does not establish absence of prior exposure.

## 6. Direct LLM prediction

Supply labeled training examples and test predictors with their targets withheld. Ask the LLM to analyze the data and return one direct prediction per match in a structured format. Save predictions before comparing them with ground truth. Using both LLMs is the proposed scope; clearly identify which models actually completed this benchmark.

Use the same match IDs, predictor information, target definitions, and macro-F1 convention as the trained pipeline. Record any training-context sampling. Check prediction coverage, uniqueness, ordering, and allowed labels. Log formatting retries without revealing answers; do not drop failed or difficult cases to improve the score.

## 7. Verify and reproduce

An independent teammate checks splits, feature timing, join counts, target mapping, and prediction alignment, then recalculates scores and baseline deltas from saved predictions. Reconcile every slide figure with `results/`.

Run the final Colab from a clean session. It must load documented inputs and reproduce all reported metrics. Saved direct LLM outputs can be loaded and rescored with their recorded provenance; identify them as saved responses rather than new LLM calls.
