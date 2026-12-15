# Adrian's first part: integration and baseline

**Your role is Person 1.** Deliver a runnable starting point that Person 2 can extend with cleaning and transformations. You are responsible for the foundation and its evidence; later owners complete the preparation, final testing and presentation.

This is a task checklist. It does not claim that any dataset, model or result has already been produced in this phase.

## 1. Collect the inputs

Locate the original Football-Data match exports, original Transfermarkt valuation exports, reviewed team-name mapping, existing integration code and Part 1 integrated output. Keep original tables unchanged. Record exact retrieval/export locations in `data/source_manifest.csv`.

Use the cleaned Part 1 output as a reference, but recover the original collected versions needed for the before-preparation baseline. Do not invent a dirty dataset by changing clean records. If originals are inaccessible, document the missing input and resolve the baseline definition before declaring this package complete.

Load the files in Colab and inspect their schemas locally. Complete the awareness probes in the next step before sharing schemas or examples with the LLMs. Define the partitions before sharing examples; development conversations use training information and validation findings, not held-out test answers.

## 2. Record the two LLMs and awareness probes

Record actual model names/versions, date and available settings. In fresh sessions, before revealing the information being probed, ask each LLM what it already knows about Football-Data and Transfermarkt. Optional row-completion probes use non-test examples.

Save the complete conversations under `prompts/00_dataset_awareness/model_a/` and `model_b/`. Presenter A later summarizes what was observed, without treating source familiarity as proof of row memorization.

## 3. Reproduce and review integration

Give both LLMs the actual schemas and existing integration code. Ask for independent reviews of team identities, join keys, season alignment and valuation availability. Reuse the reviewed mapping where supported; do not silently approve fuzzy matches.

Record actual source and integrated row counts, unmatched teams, missing valuations, duplicate match identities, source disagreements, and any multiplication caused by non-unique club-season keys. Resolve structural integration problems before passing the dataset forward. Keep a clear record of any minimum integrity operation needed to define a valid evaluation cohort.

General preparation remains Person 2's job. Finding a missing value now does not mean silently imputing it before the baseline.

## 4. Freeze the experiment contract

Choose the actual target column and map it explicitly to H/D/A. Define stable match IDs and chronological training, validation and test membership. A repeated copy of the same real match must never cross partitions.

Record the admissible pre-match predictors. Final scores and current-match statistics are not predictors. Check when the squad values were available; a season label alone does not establish that timing.

Create the split-membership file and a data dictionary. Keep test labels separately from all LLM-facing data. Record the evaluation-label location in the handoff note so Person 4 can score predictions later without asking you to rebuild anything.

## 5. Build and validate the baseline

Ask both LLMs for a manageable baseline model compatible with the actual data, and inspect any required minimum input conversions. Record the chosen model, settings, seed, runtime versions and macro-F1 convention in `config/experiment.json`.

Train on the training set and score the validation set. Keep any fitted preparation confined to training. Document indispensable formatting or encoding; do not later claim an operation already in the baseline as a new preparation improvement.

Create one reusable model-construction function and one scoring function for later owners. Preserve the baseline recipe so it can be rerun unchanged after cleaning/transformation variants are added. Record the real validation score in `results/validation_progress.csv`.

Do not score the held-out test set yet. Person 3 will generate frozen predictions; Person 4 will score them after saving the direct LLM predictions.

## 6. Deliver these artifacts

The following are proposed output names to create during your implementation. If you retain existing filenames, record the exact equivalents in the handoff.

| Artifact | Contents |
| --- | --- |
| `notebooks/final_pipeline.ipynb` | Working sections through integration, split definition and baseline; clearly mark later sections pending |
| `data/source_manifest.csv` | Original sources, exact versions/locations, coverage and retrieval details |
| `data/processed/team_mapping.csv` | The reviewed identity mapping used in this run |
| `data/processed/train_baseline.csv` | Training inputs and labels in the declared baseline representation |
| `data/processed/validation_baseline.csv` | Validation inputs and labels, separate from training |
| `data/processed/test_features_baseline.csv` | Allowed test inputs and match IDs, without target or post-match information |
| `data/processed/split_membership.csv` | Fixed match IDs, partition membership and split ID |
| Separate evaluation-label file | Actual test labels, kept outside LLM-facing attachments and available to the final evaluator |
| `config/experiment.json` | Model configuration, labels, metric, seed, feature rules and split identifiers |
| `docs/data-dictionary.md` | Actual column meanings, units, sources and pre-match availability |
| `results/integration_checks.csv` | Checks and actual observed outcomes, including unresolved issues |
| `results/validation_progress.csv` | Baseline validation result; no fabricated test results |
| `prompts/00_dataset_awareness/`, `01_integration/`, `03_modeling/` | Both LLMs' actual responses, validation and your decisions |
| `docs/handoffs/01_adrian.md` | Commit, notebook, inputs, run steps, real checks/results and Person 2's next task |

Publish only data the team may redistribute; otherwise provide accessible retrieval instructions. Inputs must be usable by the next teammate, not stored solely behind your own personal path.

## 7. Your completion test

Start a fresh Colab session and run your completed sections. Confirm that the inputs load, integration checks are reproducible, split IDs do not overlap, predictors contain no current-match outcomes, and the baseline validation result can be reproduced with the recorded environment and seed.

Send the commit/notebook and completed handoff note to Person 2. Your message should make it possible to run the package without a meeting to reconstruct the setup.

## Prompt for the first coding stage

Run the awareness probes first. Then provide this prompt independently to both LLMs with your real schemas and existing code:

```text
I am Adrian, Person 1 in our COMP333 football prediction project.
My handoff must contain the integrated starting data, fixed partitions,
and a reproducible baseline. The next person will do general cleaning
and transformations.

Sources: Football-Data matches and Transfermarkt squad valuations.
We already have Part 1 team mapping and integration code.
Target: home win (H), draw (D), away win (A).
Main metric: macro-F1 over the fixed H/D/A labels.

Work one stage at a time. Use only the actual columns provided.
Do not invent counts, scores, data, or completed checks.
Preserve originals and reuse the reviewed mapping where justified.
Keep held-out answers out of development decisions and LLM inputs.

First inspect my schemas and integration code. Identify the join keys,
season rules, valuation timing, and ambiguities. Produce runnable
loading/integration code and checks for row counts, join multiplication,
unmatched teams, missing values and duplicate matches.
Do not perform general cleaning or feature engineering yet.
Stop after that section and tell me which outputs to inspect.

After we validate it, we will define chronological splits, separate
test labels, and build the fixed baseline with validation scoring only.

Schemas and existing code:
[PASTE ACTUAL INFORMATION]
```

Use the [interaction template](../prompts/TEMPLATE.md) for each actual exchange and the [handoff contract](handoff-contract.md) before passing the work forward.
