# Start here: team handoff

The website-based preparation is available. You can start modeling and reviewing
the LLM work without downloading the 1 GB raw archive. The final submission is
not complete; the checklist below distinguishes delivered evidence from remaining work.

## Open the working notebook

[Open the team starter in Colab](https://colab.research.google.com/github/100523024/COMP333_Group3_Final_project/blob/main/notebooks/team_starter.ipynb)

The starter loads the committed features, targets and fixed splits, fits an example
classifier on training data and scores validation. It does not score test. It is
a development notebook, not the final team-agreed Colab required for submission.

For local work:

```bash
git clone https://github.com/100523024/COMP333_Group3_Final_project.git
cd COMP333_Group3_Final_project
python -m venv .venv
source .venv/bin/activate
pip install pandas numpy scikit-learn
git switch -c your-name/your-part
```

Before continuing an existing branch, fetch current main and merge it into your
branch. Push your branch and open a pull request describing the inputs, changes,
checks, results and unresolved issues. Do not overwrite another member's notebook.

## Shared choices and files

- Task: pre-match H/D/A prediction for E0, F1, SP1, D1 and I1.
- Forecast timing confirmed by Adrian: before each match, using earlier-date results.
- Working season scope: 2015/16–2025/26. This remains a team-review assumption.
- Main metric: **macro-F1**, labels H/D/A. Add this metric to the team sheet.
- [Feature contract](data/feature_contract.json): exact model columns and metadata exclusions.
- [Fixed split manifest](data/split_manifest.csv): train 2015–2022, validation 2023,
  test 2024–2025; 14,507 / 1,752 / 3,504 matches.
- [Features](results/preparation/prematch_features.csv) and
  [targets](results/preparation/targets_SEPARATE.csv) join one-to-one by match_id.
- [Preparation plan](results/preparation/PREPARATION_PLAN.md),
  [checks](results/preparation/checks.json), and
  [source reproduction instructions](data/README.md).

Do not feed match_id, date, season_start, current scores, outcomes, or in-game
statistics to the model. The cleaned audit CSV contains these fields and is NOT
the ready-to-use predictor table. Do not send held-out labels or trained-model
predictions to an LLM that will predict those matches.

## Work packages: claim an owner, then start

These are suggested work packages, not invented assignments. Known members from
the repository are Adrian, Idriss and Shenhuan; add the other names and claim rows.
Several packages can be worked on simultaneously; the final notebook needs one coordinator.

| Part | Owner/status | Start with | Deliver | Dependencies |
|---|---|---|---|---|
| Preparation handoff | Adrian's current work delivered; team review pending | Preparation notebook and plan | Reviewed cleaning/transformation rules; explicit accepted/rejected decisions | Available now |
| Integration and historical values | To claim | Mapping candidates, integration exceptions, valuation prototype | Approved crosswalk, corrected fixture dates/policy, timestamp-safe valuation features with coverage checks | Raw downloads only if recomputing |
| Baseline and preparation effects | To claim | Raw download script, preparation code, improvement-table template | True pre-preparation baseline plus cleaning/transformation/selection scores and deltas using fixed evaluation protocol | Do not mislabel current feature-group experiment as raw baseline |
| Modeling and final evaluation | To claim | Team starter, feature contract, fixed splits | Train-only tuning, per-class metrics, frozen model and predictions keyed by match_id | Can explore now; final test after team choices are frozen |
| Second LLM, direct prediction and verification | To claim | Actual prompt records and comparison templates | Actual second-model identity/version, stage comparisons, fresh awareness checks, held-out LLM predictions and same-test comparison | Fresh awareness checks before exposing dataset details; final direct prediction after test protocol is frozen |
| Final Colab and presentation | To claim | Starter, evidence, checklist | One agreed final Colab, instructor/TA view access, approximately 8 slides exported as slides.pdf | Draft structure now; insert measured results when ready |

## Immediate review items

1. Review 152 proposed aliases. There are 664 unmatched records under the current
   candidate map, six matched date differences and two matched score differences.
   These are not approved joins. Keep row counts stable and report missingness.
2. Choose the target policy for awarded/abandoned matches. The current target is
   Football-Data FTR. Do not silently replace it with Transfermarkt scores.
3. Agree on the raw-baseline implementation. Necessary model input encoding is
   different from the cleaning/transformation being measured; document that boundary.
4. Claim the missing second-LLM comparisons. The current GPT-6 session has already
   seen the dataset: its dataset-awareness test cannot be retrospectively called blind.
5. Record actual team decisions in the decision log. Suggestions in these files
   are not automatically evidence of human acceptance.

## Definition of done for a contribution

- Code runs on the fixed inputs/split, and any assumptions are stated.
- All prompts AND full public LLM responses are saved under the stage/model folder.
- Checks and observed results are saved; unexecuted suggestions are labeled.
- Human changes and reasons are written by/reviewed with the responsible member.
- No test-driven feature selection, refitting on test, or current-match leakage.
- Changes are reviewed before being combined into the final notebook.

See [FINAL_PROJECT_CHECKLIST.md](FINAL_PROJECT_CHECKLIST.md) for deliverables.
