# Preparation stages: Claude Opus 5.5 compared with GPT-6.2

Records compared:
- GPT-6.2: `prompts/02_data_preparation/gpt-6.2/02_response.md` and `03_decisions.md` (2026-12-16/17)
- Claude Opus 5.5: `prompts/02_data_preparation/claude-opus-5.5/02_response.md` (2026-12-17, new chat)

Claude Opus 5.5 received the team's prepared prompt (`second_llm_prompt_TO_RUN.md`) with one sentence added
for integration, and four files: `notebooks/data_preparation.py`, `results/preparation/PREPARATION_PLAN.md`,
`results/preparation/checks.json`, `data/feature_contract.json`. It did not see GPT-6.2's answer, so the two
answers are independent. (The prompt's last paragraph, meant for the team, was also pasted; Claude therefore
added a "comparison ledger" against the preparation plan. That ledger is not used here.)

Status words: **Checked** = Person 4 ran a test on the data (`results/person4/FINDINGS.md`, section 4).
**Not applied** = not implemented, with the reason.

## Integration

| Topic | GPT-6.2 | Claude Opus 5.5 | Agree? | Decision |
|---|---|---|---|---|
| Combining the 55 files | Validate fixture uniqueness and split alignment | Same, plus assert 11 seasons x 5 files and the expected count per league-season | Partly | **Checked:** every league-season has the expected count; keep as a documented check |
| One row = one real match | Unique fixture keys | Each league-season must be a complete double round-robin | Partly | **Checked:** all complete except F1 2019-20 (279, COVID). Confirms the 19,763 rows |
| Team names | Normalise strings | Check spelling continuity across seasons; no name in two leagues | Partly | **Checked:** 0 names in two leagues. Continuity check not run (time) |
| Transfermarkt aliases | Keep unverified joins out of the model | Same; also require 2 anchors per alias and one-to-one mapping | Yes | Keep Transfermarkt out (both agree). Extra alias rules: not applied, joins unused |
| Score agreement with Transfermarkt | Not mentioned | Do not read test-season labels for QA until the model is frozen | No | Noted for the report; model is now frozen, so no impact on results |
| Awarded/abandoned matches | Not mentioned | Decide on-field vs official result for 2 known cases | No | Keep Football-Data FTR (team rule); state it in the report |

## Cleaning

| Topic | GPT-6.2 | Claude Opus 5.5 | Agree? | Decision |
|---|---|---|---|---|
| Incomplete rows | Do not drop rows wholesale | Remove only fully blank rows (2) | Yes | Keep current cleaning |
| Dates | Normalise formats | Explicit two-format parsing is safe; add a season date-window check | Yes | Keep; window check not applied (time) |
| Missing values | Report; do not impute unrelated fields | Missingness is structural (columns added/removed by season); no imputation needed | Yes | Keep |
| Duplicates | Investigate, never keep first | Same | Yes | Keep (0 duplicates) |
| Inconsistent values | Flag, do not guess (1 shots record) | Same; add red-card and odds-overround flags | Yes | Keep; extra flags not applied (fields unused by the model) |

## Transformation

| Topic | GPT-6.2 | Claude Opus 5.5 | Agree? | Decision |
|---|---|---|---|---|
| Last-5 points and goal difference | Earlier-date only | Causal and correct (tested on toy data) | Yes | Keep |
| Imputation, scaling, one-hot | Fitted in training folds | Same | Yes | Keep |
| `prior_matches` | Approved | Reject: count since 2015 grows with time, test values exceed training range | **No** | **Checked: Claude is right.** 60.5% of test rows exceed the training maximum (303). Not applied: model already frozen and scored. Limitation |
| `rest_days` | Approved | Clip to 2-21 days plus a long-break flag | **No** | **Checked:** test max 3,009 vs training 1,191. Not applied, same reason. Limitation |
| Promoted teams / season resets | Not mentioned | Form carries over from years earlier; add promoted flag and season-to-date form | No | Not applied; suggested future work |

## Feature selection and leakage

| Topic | GPT-6.2 | Claude Opus 5.5 | Agree? | Decision |
|---|---|---|---|---|
| Fold design | Expanding training folds; no test-based choice | Same | Yes | Keep |
| Leakage tests | Allowlist; perturb current/future results | Same; add exact-allowlist assertion, truncation and sensitivity tests | Yes | Keep; extra tests not applied (time) |
| Uncertainty | Not mentioned | Bootstrap intervals on fold gains of 0.010-0.020 | No | Not applied; noted as limitation |
| Draw decision rule | Not mentioned | Class weights or a draw threshold, else draws are almost never predicted | No | Rejected, consistent with the team's modeling decision (`prompts/modeling/decisions_and_validation.md`): it would change every stage score |
| Raw baseline | Current snapshot is not a true raw baseline | Use a baseline ladder on identical folds | Yes | Team's Person 3 baseline kept |

## Summary

The two models agree on every core choice of the pipeline. They differ on transformation details, where
Claude Opus 5.5 was more critical, and the data supports its criticism of `prior_matches` and `rest_days`.
Neither change was applied because the final model had already been frozen and scored on test; both are
reported as limitations and future work.
