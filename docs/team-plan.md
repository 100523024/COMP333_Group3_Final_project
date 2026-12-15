# Sequential team plan

Adrian is **Person 1** and starts now. Assign the remaining five names to Persons 2-6. Persons 5 and 6 are the presenters and have lighter technical workloads. These numbers describe the current phase, not the original Part 1 allocation.

Each person receives a complete, runnable package, extends it, and passes the new version forward. Everyone uses the same evolving notebook. The filenames below describe outputs to create; this plan does not claim that the experiments are already complete.

## Handoff order

| Order | Owner | Scope | Receives | Passes to the next person |
| --- | --- | --- | --- | --- |
| 1 | **Adrian** | Original inputs, awareness probes, integration, fixed splits, executable baseline | Part 1 sources, mapping and code | Runnable baseline package and frozen experiment contract |
| 2 | Name to assign | Cleaning and transformation | Adrian's baseline package | Baseline + cleaned + transformed variants, validation results and evidence |
| 3 | Name to assign | Feature selection and frozen pipeline variants | Person 2's complete package | Four frozen variants, test predictions without scores, and blind inputs for direct LLM prediction |
| 4 | Name to assign | Direct LLM prediction, final scoring and independent verification | Person 3's package and separate access to withheld labels | Verified final Colab, real result tables, prediction files and technical summary |
| 5 | Presenter A | Evidence synthesis and slides 1-4 | Person 4's verified outputs and all decision summaries | First half of the presentation, evidence summary and speaking notes |
| 6 | Presenter B | Slides 5-8, final deck and delivery checks | Person 5's complete package | Final slides.pdf, checked links/access, and rehearsed presentation with Person 5 |

Persons 1-4 have substantial technical roles. Persons 5-6 organize and explain completed evidence rather than developing new models. They can read the project and prepare the slide layout early, but their final work uses the verified package received from the previous person.

## Person 1 — Adrian: establish the starting point

Follow the detailed [first-part checklist](adrian-first-part.md).

1. Record both LLMs' names/versions and collect awareness probes in fresh sessions before revealing the information being probed. Presenter A will interpret these saved observations later.
2. Recover the original collected inputs, reviewed team mapping and Part 1 integration code. Preserve originals and document any earlier cleaning.
3. Reproduce and validate integration. Record joins, unmatched teams, missing values, duplicates, season alignment and valuation availability.
4. Define stable match IDs, H/D/A targets, allowed pre-match predictors and fixed chronological train/validation/test membership.
5. Keep held-out target labels separate from the files supplied to LLMs. Record the minimum baseline representation and any unavoidable conversions.
6. Choose and record a manageable classifier, fixed settings, random seed and macro-F1 convention with help from both LLMs.
7. Train the baseline on training data and score validation data. Save the working notebook, actual validation result and supporting evidence.

**Ready to hand off:** Person 2 can start a fresh Colab session, load the documented inputs and reproduce the baseline validation result without asking Adrian to repair the notebook. General cleaning, feature engineering and feature selection are still pending.

## Person 2 — cleaning and transformation

**Receives:** Adrian's notebook, original/baseline data references, mapping, split IDs, configuration, validation baseline and LLM records.

Consult both LLMs for cleaning and for transformation. Apply only justified corrections. Retrain the fixed classifier after cleaning, then after transformation, and record both validation scores and deltas from Adrian's validation baseline. Candidate transformations include pre-match squad-value differences or ratios. Learned transformations fit training data only.

Preserve the baseline and cleaned recipes when adding the transformed recipe. Do not overwrite a dataset or mutate notebook variables in a way that makes an earlier variant impossible to reproduce. Keep all held-out match IDs fixed.

**Delivers:** one notebook that runs baseline, cleaning and transformation in order; three reproducible variants; the updated `results/validation_progress.csv`; feature definitions; actual prompts/responses; and a short handoff note.

**Ready to hand off:** Person 3 can reproduce all three validation results and identify exactly what changed between variants.

## Person 3 — feature selection and frozen variants

**Receives:** all of Person 2's package.

Consult both LLMs about feature selection, compare the selected and full feature sets using training/validation only, and record the decision. Keep Adrian's classifier and settings fixed in the preparation comparison. If an additional classifier is tried, label it as a separate experiment.

Freeze the four preparation variants: baseline, cleaned, transformed, and selected. Generate their predictions for the fixed test matches without opening the held-out answers or calculating test scores. Prepare the approved final feature representation for direct LLM prediction, with a labeled training export, a test-features-only export, and a feature dictionary.

**Delivers:** the notebook through feature selection; all four frozen recipes and their validation results; `results/pipeline_test_predictions.csv`; `data/processed/llm_train_context.csv`; `data/processed/llm_test_features.csv`; feature definitions; and the selection/modeling evidence.

**Ready to hand off:** Person 4 can generate direct predictions and perform final scoring without changing the frozen model choices or redesigning the experiment. Rerunning the notebook may retrain the same frozen variants. Training context and test features are clearly separated from test labels and trained-model predictions.

## Person 4 — direct prediction, scoring and verification

**Receives:** Person 3's frozen package and the separate evaluation-label location established in Person 1's handoff.

Work in this order:

1. Obtain direct predictions from the chosen LLMs in independent conversations that have no test answers or trained-model predictions. Use only the approved training context and test features. If training-context sampling is necessary, record the exact rule and rows; retain the full fixed test set.
2. Save the full responses and check identifiers, coverage, duplicates and valid H/D/A labels. Resolve formatting issues without revealing outcomes or dropping difficult matches.
3. Only after saving those outputs, use the held-out labels to score all four pipeline variants and the direct predictions with the same macro-F1 function.
4. Fill `results/improvement_table.csv` and `results/direct_llm_comparison.csv`. Deltas in the improvement table are relative to the original baseline on the same test set.
5. Compare both LLMs' testing recommendations, independently verify the checks, and rerun the complete notebook from a clean Colab session. Fix implementation errors transparently; do not tune the approach after seeing test scores.
6. Finalize the shared Colab and produce a short factual technical summary for the presenters. Preserve all actual evidence and document unresolved limitations.

**Delivers:** the complete `notebooks/final_pipeline.ipynb`, actual test predictions and scores, verification evidence, final Colab link, and results summary. Earlier owners supply working sections; Person 4 does not rebuild disconnected contributions.

**Ready to hand off:** every reported score can be recomputed from the saved outputs, all comparisons use the identical test match IDs, and the final notebook runs independently of the original author's session.

## Person 5 — Presenter A: evidence and first half

**Receives:** Person 4's verified package, the awareness probes collected by Adrian, and the short decision notes from all technical owners.

Summarize how the two LLMs helped at each stage, what the team accepted or corrected, and what was verified. Describe awareness findings cautiously. Complete the evidence-based comparison summary in `results/llm_comparison.csv` using the actual records.

Prepare slides 1-4 and speaker notes: task/data, LLMs and awareness, pipeline/human decisions, and the preparation improvement table. Provide the evidence summary to Person 6 for the remaining slides. Use the [presentation outline](presentation-outline.md).

**Ready to hand off:** the first four slides contain real numbers and traceable examples; all claims match the saved technical outputs. No experiments are invented or reconstructed from memory.

## Person 6 — Presenter B: final presentation and delivery

**Receives:** Person 5's first four slides, speaking notes, evidence summary and the complete technical package.

Prepare slides 5-8: comparison of LLMs, trained pipeline versus direct prediction, verification, and lessons learned. Combine the deck, check every figure and link, and export the final root `slides.pdf`. Verify that the README has all six names, actual model identities and the final Colab link. Check instructor/TA view access with the team.

Rehearse with Person 5 for a total of ten minutes, approximately five minutes each. Complete the [submission checklist](submission-checklist.md) and coordinate the Moodle upload with the team.

**Ready for submission:** the public GitHub and Colab links appear in the PDF, the deck uses verified results, and at least two members are prepared to present.

## Required handoff packet

Every handoff follows the [handoff contract](handoff-contract.md): a specific commit, the current notebook, accessible input/output locations, actual evidence, run instructions and a short completion note. The next person first checks the incoming package from a fresh session, then adds their own work.

## Suggested schedule

Adjust work windows to actual availability. Planning timezone is Montreal/Toronto; the brief states December 18 at 9:00 a.m.

| Target window in 2026 | Handoff |
| --- | --- |
| December 15 evening | Adrian finishes the integration/baseline package |
| December 16 morning | Person 2 finishes cleaning and transformation |
| December 16 afternoon/evening | Person 3 freezes variants and blind exports |
| December 17 morning/early afternoon | Person 4 completes direct predictions and verification |
| December 17 afternoon | Person 5 finishes evidence summary and slides 1-4 |
| December 17 evening | Person 6 completes the deck and both presenters rehearse |
| Before December 18, 9:00 a.m. | Submit the slides PDF on Moodle |
