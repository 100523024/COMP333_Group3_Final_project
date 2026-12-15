# Handoff contract

Use this contract for the sequential workflow in [team-plan.md](team-plan.md). These are agreed working conventions to implement; the planned filenames are not claims that the data or results already exist.

## One evolving notebook

Adrian starts from `notebooks/00_project_starter.ipynb` and creates the working `notebooks/final_pipeline.ipynb`, explicitly marked incomplete until Person 4 finishes it. Each person extends the latest accepted version. Do not send six unrelated notebooks for another person to reconstruct.

Only the current owner edits the main notebook during their stage. Use a focused branch if needed, then make the completed package available through a commit on the agreed shared branch. Record that exact commit in the handoff note. Do not overwrite another member's newer work.

## Freeze these decisions in Person 1's package

| Contract item | Required record |
| --- | --- |
| Match identity | Stable match ID; repeated copies of the same fixture cannot cross partitions |
| Target | Explicit mapping to H, D and A |
| Metric | Macro-F1 over the fixed H/D/A labels, with a declared zero-division convention |
| Partitions | Chronological boundaries, stable split ID and saved match membership |
| Predictor eligibility | Only information available before the match; documented valuation timestamps |
| Baseline | Original source versions and exact starting representation, with minimum conversions disclosed |
| Classifier | Model class, hyperparameters, random seed and runtime versions |
| LLMs | Actual names/versions, or an explicit note when a version is not exposed |
| Input access | Locations another teammate can access, plus filenames/checksums where practical |

Record the machine-readable choices in `config/experiment.json` when implementing the baseline, with the same settings used by the notebook. Changes to the shared contract require updating all affected variants, not silently changing the rules for later stages.

## Validation and test are different handoffs

Persons 1-3 use validation results to make decisions and record them in `results/validation_progress.csv`. Give every metric row its stage, split ID and predictor configuration.

Person 3 freezes the four pipeline variants and exports test predictions without opening test labels. Person 4 first obtains and saves direct LLM predictions, then scores every frozen predictor on the same test match IDs. The official test tables are `results/improvement_table.csv` and `results/direct_llm_comparison.csv`.

The direct-prediction conversations receive labeled training context, approved test features and definitions. They must not receive withheld labels, post-match information, trained-model predictions, or notebook outputs revealing those answers. Keep evaluation-only files separately from LLM-facing inputs.

For final reproducibility, document how the completed notebook retrieves the evaluation labels after direct predictions have been saved. Do not leave reviewers dependent on an undocumented personal folder or an expired session.

## What every person passes forward

- A link to the exact repository commit and current notebook.
- Data/output locations with actual access instructions; retain original source tables.
- The relevant prompts, full responses, real checks, human decisions and metrics.
- A short summary of changes, assumptions, and any remaining limitations.
- The exact cells to run and expected checks/output filenames.
- An explicit statement of which later stages remain pending.

Use `docs/handoffs/01_adrian.md`, `02_preparation.md`, `03_selection.md`, `04_verification.md`, `05_presenter_a.md`, and `06_presenter_b.md` as planned handoff-note names. Each owner creates their note when their work is actually ready.

## Copyable handoff note

```text
Owner and stage:
Recipient:
Repository commit:
Notebook / shared Colab:
Input data locations and versions:
Output files:
How to run from a fresh session:
Checks performed and actual outcomes:
Validation or test scores (label the partition):
LLM evidence paths:
Human decisions and reasons:
Known limitations:
Next person's task:
```

## Acceptance gate

The recipient loads the documented input and reruns the incoming notebook through the completed stage before building on it. The sender resolves broken paths, missing files and execution failures in their own work. Later work should not depend on guessing the previous person's column names or reconstructing hidden decisions.

Every technical owner compares both LLMs for their own stage and saves the evidence immediately. Presenters receive decision summaries and real transcripts; they are not responsible for recreating missing experiments.
