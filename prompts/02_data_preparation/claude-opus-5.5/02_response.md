# Preparation review response

Model: Claude Opus 5.5 (claude.ai)
Date: 2026-12-17

## Full response

I'll review the four files independently, check a few code-behaviour claims on small synthetic data, and write the review up as a doc your team can keep.

# Football H/D/A data preparation: independent review

2026-12-17

The preparation is sound and leak-safe for its stated protocol; its main weaknesses are stale history across seasons, a missing per-season round-robin check, and a feature comparison that cannot reward draw prediction.

## Scope and evidence basis

This review covers four supplied files: `data_preparation.py`, `PREPARATION_PLAN.md`, `checks.json` and `feature_contract.json`. The raw Football-Data CSVs, the Kaggle tables, the notebook, `valuation_example.py`, `split_manifest.csv` and the generated CSV reports were not supplied.

Three evidence levels are used throughout:

- **Observed**: stated in, or computed from, the supplied files.
- **Verified here**: checked by running code in a separate workspace on synthetic data or arithmetic only (pandas 3.0.5, numpy 2.5.3, scikit-learn 1.9.1, not the 3.1.2 / 2.5.5 / 1.10.0 your run used).
- **Assumption**: domain knowledge or inference that your team should confirm against the data.

No part of your pipeline was run on your data. No test labels were read, and nothing was tuned. The synthetic checks were: fixture-count arithmetic, the two explicit date formats, pandas merge behaviour on missing keys, and `create_features` copied verbatim from your script and run on an eight-match toy team.

## Verdict summary

Most of the pipeline should be kept. The changes below are ordered by pipeline stage; the sections after this one give the reasons and tests.

| Area | Item | Decision | Why |
| --- | --- | --- | --- |
| Cleaning | Blank-row test on all original columns, logged by file and line | Retain | Removes 2 rows only; cannot discard partial real matches |
| Cleaning | Explicit `%d/%m/%Y` then `%d/%m/%y` date parsing | Retain | Formats are mutually exclusive (verified here); add a season-window check |
| Cleaning | Season from file directory, July rule only as a diagnostic | Retain | Correctly keeps the 221 summer-2020 matches in 2019/20 |
| Integration | Expected count per league-season and double round-robin check | Add | Strongest proof that each row is one real match; currently only the total is asserted |
| Integration | Team-name continuity check across seasons in Football-Data | Add | A spelling change would split one club's history and one-hot column |
| Integration | Target definition for awarded or abandoned matches | Change | Two cross-source score disagreements; on-field vs official result is undecided |
| Integration | Alias anchors from training seasons only | Change | Identity uses dates and names, not labels; training-only leaves later promoted clubs unmapped |
| Integration | Score agreement computed on test seasons | Change | Reads test labels for QA; defer or restrict until the final evaluation |
| Integration | Non-null and dtype assertions on merge keys | Add | pandas joins missing keys to missing keys (verified here) |
| Integration | Hard-coded audit date 2026-12-16 | Change | Read it from the download manifest instead |
| Transformation | Last-5 points and goal difference after `shift(1)` | Retain | Causal; first match empty, sixth uses the first five (verified here) |
| Transformation | History carried across seasons and relegation gaps | Change | A promoted club's form comes from seasons ago (verified here: 700-day gap) |
| Transformation | `prior_matches` as a cumulative count since 2015 | Reject | Grows with calendar time, so test values exceed the training range |
| Transformation | Unclipped `rest_days` | Change | Summer breaks give 60–700+ days; linear model extrapolates |
| Transformation | In-pipeline median imputation, indicators, scaling, one-hot with `ignore` | Retain | Fitted on training rows only |
| Leakage | Allowlist for X and outcome-perturbation invariance test | Retain | Correct; add truncation and sensitivity tests |
| Leakage | Promoted-team flag and season-to-date form from the fixture list | Add | Known before the season; fixes staleness without leakage |
| Selection | Expanding folds 2020–2022, group ablation, 2023 held out once | Retain | Correct structure |
| Selection | Paired uncertainty on fold differences | Add | Gains of 0.010–0.020 macro-F1 need an interval |
| Selection | Argmax decision rule under macro-F1 | Change | Draw recall 0.0346 caps macro-F1; set the rule inside training folds |
| Baseline | Trivial and raw baselines under identical folds and rules | Add | Needed to show the preparation adds value |
| Features | Odds and Transfermarkt features excluded | Retain | Timing and identity not yet verified |
| Features | Snapshot fields (current club, market value) as historical predictors | Reject | Leak future state; the plan already prohibits them |

## Integration: 55 files, team names, dates, one row per match

The retained 19,763 rows match the expected number of league fixtures exactly, which is strong but aggregate evidence that each row is one real match.

### How the 55 files were combined (observed in code)

The script globs `football_data/*/*.csv`, asserts exactly 55 files, and checks every file's `Div` equals its file name. Each file is read as strings with BOM handling, headers and cells are stripped, and fully blank rows are dropped before provenance columns are added. Season comes from the folder name, then all files are concatenated on the union of columns. Columns absent from older schemas therefore become structurally missing, not randomly missing.

Two gaps: `int(path.parent.name[:2])` assumes four-digit folders such as `1516`, and nothing asserts that each of the 11 seasons has exactly five files. Add both assertions.

### Fixture-count reconciliation (verified here as arithmetic; formats are an assumption)

| League | Format assumed | Expected matches, 2015/16–2025/26 |
| --- | --- | ---: |
| E0, SP1, I1 | 20 teams, 380 per season | 4,180 each |
| D1 | 18 teams, 306 per season | 3,366 |
| F1 | 380 per season; 2019/20 curtailed at 279; 18 teams (306) from 2023/24 | 3,857 |
| Total | | 19,763 |

The same assumptions reproduce the partitions exactly: 14,507 training, 1,752 validation and 3,504 test rows. Confirm the league formats against official tables, then turn this into a per-league-season assertion rather than a single total.

### One row per real match

Observed: no duplicate (Div, season, home, away) keys, no same-team self-fixtures, and FTR agrees with FTHG/FTAG on every row. Missing: a check that each league-season is a complete double round-robin. For every Div-season with n teams, each ordered (home, away) pair should appear once, giving n(n−1) rows and n−1 home and n−1 away games per team. Ligue 1 2019/20 should be the only exception, with 279 distinct pairs.

Awarded and abandoned matches need a decision. The plan names Bastia–Lyon (2017-04-16) and Verona–Roma (2020-09-19) as score disagreements with Transfermarkt. My understanding, unverified, is that Verona–Roma finished 0–0 on the pitch and was later awarded 3–0 to Verona. Decide whether the target is the on-field or the official result, document it in the feature contract, and use the same definition for the target and for rolling points.

### Team names

Within Football-Data, no check exists that a club keeps one spelling across seasons, or that one spelling refers to one club. A renamed spelling would split a club's rolling history and its one-hot column. Test it with the season-to-season team sets: per Div, the teams leaving and arriving each summer should equal the known relegation and promotion counts. A name that appears in the same summer another disappears, outside that pattern, is a rename to review. Also assert no team string appears in two Divs.

Across sources, the alias crosswalk is correctly marked REVIEW and kept out of the model. Three changes:

- **Anchors**: unique-date anchors can pair two different games when one source shifts a date; the 6 date disagreements show shifts exist. Require support of at least 2 anchors per alias and a one-to-one mapping in both directions. The code only flags one Football-Data name mapping to several club IDs, not one club ID claimed by several names.
- **Training-only scope**: alias discovery uses dates and names, not outcomes, so restricting it to 2015–2022 protects nothing and leaves clubs first promoted after 2022 unmatched. Extend it to all seasons using dates and names only.
- **Unmatched rows**: report the 664 unmatched rows by Div-season and by team before judging coverage.

Keep the final link on (competition, season, home club, away club) rather than on date; it survives postponements.

### Dates

Verified here: `%d/%m/%Y` rejects `15/08/15` and `%d/%m/%y` rejects `15/08/2015`, so the fallback cannot silently mis-parse a two-digit year. Missing: a plausibility window. Assert every date lies between 15 July of the season's start year and 31 August of the next year, and flag any team with two matches less than two days apart. Inspect whether the 6 Transfermarkt date disagreements are one-day shifts (time zones or late kick-offs) or real reschedules.

## Cleaning

Cleaning is conservative and well logged; retain it, and treat the missingness as schema-driven because the counts reconcile almost exactly with season and league boundaries.

### Missingness

The reported gaps line up with schema boundaries (verified here as arithmetic from the expected fixture counts above):

| Field | Missing (observed) | Matching structural count | Reading |
| --- | ---: | ---: | --- |
| Referee | 15,583 | 15,583 non-English rows | Only E0 files carry a referee |
| Time | 7,304 | 7,304 rows in 2015/16–2018/19 | Column starts in 2019/20 |
| BbAvH | 12,459 | 12,459 rows from 2019/20 on | Column ends after 2018/19 |
| AvgH | 7,305 | 7,304 rows in 2015/16–2018/19 | Likely one genuine gap, if every pre-2019 row lacks AvgH |

None of these fields enter the model, so no imputation is needed now. If odds are added later, do not coalesce AvgH and BbAvH; build an era indicator and test whether the two series agree where both exist. The plan already says this; retain it.

Retain: no complete-case filtering, missingness indicators for numeric history, and labels never imputed. Add one test: every per-league-season missingness table should come only from training seasons when any threshold is chosen from it.

### Duplicates

Retain the fixture-key and match-ID uniqueness assertions and the rule to investigate rather than keep the first row. The six Kaggle key checks are adequate for tables actually used; the large event and lineup tables were not checked, which the plan states honestly. They are unused, so this is acceptable until they become feature sources.

### Inconsistent values

Retain: strict numeric conversion that fails on non-numeric text, non-negative integer counts, score versus FTR agreement, half-time goals not exceeding full-time goals, shots on target not exceeding shots, and decimal odds above 1. Flagging Newcastle–West Ham (AS 8, AST 9) without guessing a correction is right.

Add, as flags only, never clipping:

- Red cards of 5 or more for one side, which would force an abandonment.
- An overround check if odds are ever used: 1/H + 1/D + 1/A should sit roughly between 1.00 and 1.30; values outside suggest swapped or mis-typed prices.
- `match_id` built from raw team strings; keep it, but add a hash of the source row so a later source revision is detectable.

These statistics are not model inputs, so their cleaning is quality assurance, not a modelling decision.

## Transformations

The rolling form is causal and correct, but history never resets, so promoted clubs carry form from years earlier and two numeric features drift outside their training range.

### What the toy run shows (verified here)

`create_features` was copied from your script and run on one team playing six weekly home matches in 2015/16, missing 2016/17, and returning in August 2017. Results matched the design for the first six rows and exposed the staleness on row seven:

| Match | Date | rest_days | prior_matches | points_last5 |
| --- | --- | ---: | ---: | ---: |
| 1st | 2015-08-08 | missing | 0 | missing |
| 6th | 2015-09-12 | 7 | 5 | 1.00 (mean of the first five) |
| 7th, after relegation | 2017-08-12 | 700 | 6 | 1.60 (from 2015 matches) |

### Retain

- Last-5 points and goal difference over home and away appearances, computed after `shift(1)`, with `min_periods=1`.
- The assertions that a team never plays twice on one date and that each previous date is strictly earlier.
- Median imputation with missingness indicators, scaling and one-hot encoding with `handle_unknown='ignore'`, all inside the pipeline.
- Team one-hot as the identity baseline, while noting it assumes constant club strength across eight seasons.

### Change

- **Season boundaries.** Add a first-match-of-season flag, matches played this season, and points per game this season to date, all shifted. Add a promoted flag: a club absent from the previous season's team list in that Div. All are known before kick-off from the fixture list.
- **`prior_matches`.** Replace it. As a cumulative count since 2015 it rises with calendar time, so test-season values sit above anything seen in training, and a linear model extrapolates. Use matches played this season capped at 5, or matches in the previous 365 days.
- **`rest_days`.** Clip to 2–21 days and keep a long-break flag. Summer breaks and relegation gaps otherwise dominate the scaled feature. Remember it measures rest since the last league match only.
- **Promoted-club imputation.** A promoted club's missing or stale form is filled with the league median, which is probably optimistic. The promoted flag lets the model correct for it.

### Candidate groups to test, not to adopt blindly

- Venue-specific form: the home side's last 5 home games and the away side's last 5 away games.
- Home-minus-away differences of each form measure, which halve the numeric width.
- A recency-weighted rating, such as Elo updated after each earlier-date result, with partial regression to the mean between seasons. This is likely a stronger replacement for constant team one-hots.

Month one-hot is harmless but probably weak. A matchday index within the season, known from the fixture list, is a cleaner calendar feature. Months 6–8 likely come almost entirely from the 2019/20 restart, which is an assumption to check.

## Leakage prevention

No leak was found in the fitted pipeline; the remaining risks are weak guard tests and a few places where test labels were read for description or QA.

### Retain (observed)

- An explicit allowlist builds X; scores, FTR, odds, IDs and snapshot fields cannot enter.
- Targets are stored separately from features.
- Imputer, encoder, scaler and classifier are refitted inside every fold.
- Training data ends before validation starts in every fold, and 2023 ends before 2024 starts.
- The perturbation test changes every result on or after 2021-01-01 and confirms no feature on or before that date changes. Because the cutoff date itself is perturbed, it also covers same-day results.
- Odds and Transfermarkt features stay out until timing and identity are verified.

### Strengthen

- **Allowlist assertion.** The current check only rejects seven named columns. Assert that `X.columns` equals the feature contract's categorical plus numeric list exactly, in order.
- **Truncation test.** For 50 random match dates across all partitions, rebuild features from rows dated strictly before that date plus the fixture rows of that date with outcomes blanked. Those fixtures' features must equal the full-run features.
- **Sensitivity test.** Change one result on date d and assert that both teams' next-match features change. This proves features use the latest eligible result and are not accidentally lagged.
- **Several cutoffs.** Run the perturbation test at each fold boundary (2020, 2021, 2022, 2023, 2024 season starts), not just one date.

### Test-label exposure to stop

Nothing was tuned on test, and `test_scored` is false. Two places still read test labels:

- The plan reports H/D/A totals over all 19,763 rows, which includes 2024–2025. Report label distributions for training seasons only.
- The integration step compares scores with Transfermarkt for every season, including test. Restrict score agreement to 2015–2023 now and run the test-season comparison only after the model is frozen.

### Protocol note

Test-season features use earlier test-season results, which your walk-forward protocol allows. The final test score therefore describes match-by-match forecasting. If anyone later wants whole-season-ahead forecasts, history must be frozen at the season start and the score will be lower.

## Feature selection and a fair raw-baseline comparison

The fold design is right, but the comparison needs trivial baselines, a decision rule that can predict draws, and an uncertainty interval before history can be called an improvement.

### What the folds show (observed)

History beat identity-plus-calendar in all three training folds, by 0.0137 (2020), 0.0103 (2021) and 0.0195 (2022) macro-F1; the mean gain is 0.0145. On the held-out 2023 season, the chosen model scored 0.3999, below its fold mean of 0.4166, with accuracy 0.5029 and draw recall 0.0346. A consistent sign across three folds is encouraging, but no interval was computed, so the gain is not yet shown to exceed season-to-season noise.

### Retain

- Group ablation on an availability allowlist rather than automatic selection over many columns.
- Expanding folds that validate on 2020, 2021 and 2022, with fresh preprocessing per fold.
- 2023 used once for the chosen configuration; test sealed.

### Change: the decision rule

Macro-F1 weights draws equally with home and away wins, but argmax on a logistic model almost never predicts a draw. Feature groups are therefore compared under a rule that cannot reward draw signal. Pick one of these and apply it identically to every compared model:

1. Fixed `class_weight='balanced'`, chosen before any results; no tuning needed.
2. A draw threshold (predict D when P(D) ≥ t) chosen by inner expanding folds that use only seasons before the outer validation season.

Also report log loss and the ranked probability score as secondary metrics. They show whether history improves the probabilities regardless of where the threshold sits.

### Baseline ladder, all on identical rows, folds and rules

| Rung | Model | Purpose |
| --- | --- | --- |
| B0 | Always predict H | Floor: macro-F1 = (2p/(1+p))/3 for validation home-win share p, 0.20 if p = 0.44 |
| B1 | Random draws from training class shares | Floor for a model that predicts every class |
| B2 | Raw baseline: Div, HomeTeam, AwayTeam from minimally parsed files | Value of the preparation and feature work |
| B3 | Identity + month (current) | Value of calendar |
| B4 | B3 + last-5 history (current choice) | Value of form |
| B5 | B4 with season-aware fixes | Value of the transformation changes |
| B6 | B5 with a recency-weighted rating | Value of a dynamic strength measure |

The raw baseline can only use the 19,763 labelled rows, because the two blank records have no target. Since cleaning removed nothing else, B2 versus B4 mainly measures feature engineering, which is the honest reading of "raw versus prepared" here.

### Fairness rules

- Same rows, folds, classifier family, hyperparameters or equal tuning budget, decision rule, metric code and seed for every rung.
- All preprocessing fitted inside each fold for every rung, including the raw baseline.
- An experiment log of every configuration run on any fold and on 2023, so the number of looks is known.
- A paired block bootstrap by match date within each validation season, 2,000 resamples, for every rung-to-rung difference. Adopt a group only when the sign is consistent across folds and the pooled 95% interval excludes zero.
- After decisions are frozen, refit on 2015–2023 and score 2024–2025 once, reporting all rungs side by side.

## Validation tests to add

Each test below has a pass criterion and none needs test labels except where stated.

| # | Stage | Test | Pass criterion |
| ---: | --- | --- | --- |
| 1 | Combining | Folder names are four digits, consecutive, 2015–2025, five files each | 11 folders × 5 files |
| 2 | Combining | Rows per Div-season equal the official fixture count | 380 / 306 / 279 as per the reconciliation table |
| 3 | One match per row | Each Div-season is a double round-robin | n(n−1) distinct ordered pairs; n−1 home and away games per team; only F1 2019/20 short |
| 4 | Team names | Teams leaving and arriving per Div each summer | Counts equal official relegations and promotions; others reviewed |
| 5 | Team names | No team string in two Divs | Zero collisions |
| 6 | Dates | Every date inside 15 July of start year to 31 August of next year | Zero out-of-window rows |
| 7 | Dates | Minimum gap between a team's league matches | No gap under 2 days without a documented reason |
| 8 | Target | Awarded or abandoned matches listed with the chosen definition | Definition in the feature contract; points and target agree |
| 9 | Crosswalk | Every alias has support ≥ 2 and is one-to-one in both directions | Zero violations, or each reviewed |
| 10 | Joins | No null or float-cast keys before any merge | Assertion passes; row count unchanged |
| 11 | Features | X columns equal the contract list, in order | Exact match |
| 12 | Leakage | Truncation rebuild at 50 random dates | Identical features |
| 13 | Leakage | Perturbation at each fold boundary | No change on or before each cutoff |
| 14 | Leakage | One changed result alters both teams' next features | Change detected |
| 15 | Transformation | Numeric feature ranges in validation versus training | No feature more than 10% outside the training range after the fixes |
| 16 | Selection | Paired block bootstrap of each rung difference | Pooled 95% interval excludes zero before adoption |
| 17 | Reproducibility | Re-run from raw files reproduces `checks.json` and the contract hashes | Byte-identical outputs |

## GPT-6.2 comparison ledger

No separate GPT-6.2 output was supplied, so this ledger compares this review with the recommendations in `PREPARATION_PLAN.md` and their evidence in the code and `checks.json`. If the plan is not GPT-6.2's work, send GPT-6.2's list and the rows will be re-mapped.

Nothing in this review was applied to your repository or data, so no row has a measured effect from this review. "Measured effect" quotes only numbers already in the supplied files.

| Recommendation | Raised by | Status in supplied code | Verification | Measured effect or reason not applied |
| --- | --- | --- | --- | --- |
| Remove only fully blank rows, logged by file and line | Both | Implemented | `blank_source_records_removed` = 2; log CSV written | 2 rows removed; 19,763 retained, matching expected fixtures |
| Explicit two-format date parsing | Both | Implemented | Assertion of no unparsed dates; formats verified exclusive here | No unparsed dates. Season-window check from this review not applied: no data access |
| Season from file directory | Both | Implemented | `july_season_rule_disagreements` = 221 explained | 221 summer-2020 matches kept in 2019/20 |
| Investigate duplicates; never keep the first row | Both | Partly | Fixture keys unique (0 duplicates) | Total only; per-season round-robin test not applied: no data access |
| Transfermarkt crosswalk as REVIEW only | Both | Implemented | 152 candidates, 664 unmatched, 6 date and 2 score disagreements | Excluded from model. Support ≥ 2, two-way uniqueness and all-season anchors not applied: no data access |
| Causal last-5 form with shift before rolling | Both | Implemented | Perturbation test passed; toy run verified here | Mean fold gain +0.0145 macro-F1 versus identity + calendar |
| Rest days and prior matches as features | Both | Partly | Implemented as raw values | This review advises clipping and replacing; not applied: needs a re-run on data |
| Class weights or tuning inside training folds | Both | Not implemented | None in code | Draw recall stays at 0.0346 on 2023; needs a re-run |
| Fit all preprocessing inside folds; group ablation; 2023 once; test sealed | Both | Implemented | Code inspection; `test_scored` = false | 2023 macro-F1 0.3999, accuracy 0.5029 |
| Decide on-field versus awarded target | Plan only | Partly | Plan raises it; code keeps FTR | Decision outstanding; affects the 2 known disagreements |
| Team-name continuity across seasons in Football-Data | This review only | Not implemented | None | Not applied: no data access |
| Season-aware form and promoted flag | This review only | Not implemented | Staleness verified on toy data only | Not applied: needs a re-run and fold comparison |
| Exact allowlist assertion and truncation and sensitivity tests | This review only | Not implemented | None | Not applied: no repository access |
| Baseline ladder B0–B6 with paired bootstrap | This review only | Not implemented | None | Not applied: needs data; no numbers estimated |
| Stop reading test labels in reports and QA | This review only | Not implemented | Plan reports all-season label counts; QA compares test scores | Not applied: process change for your team |
| Read audit date from the download manifest | This review only | Not implemented | Hard-coded 2026-12-16 | Not applied: manifest not supplied |

When changes are applied, add three columns per row: the commit, the test that verifies it, and the fold-level macro-F1 change with its bootstrap interval.

## Documentation and contract gaps

The plan's numbers agree with `checks.json` and with each other; the gaps are in what the contract leaves undefined and in files that could not be checked.

- **Consistent (observed):** 19,763 rows, the 14,507 / 1,752 / 3,504 split, H 8,710 + D 4,959 + A 6,094 = 19,763, the 0.3999 validation macro-F1, and seven classifier fits (six fold fits plus one validation fit).
- **Split file provenance:** the contract names `data/split_manifest.csv`, but `data_preparation.py` does not write it. Add the script that creates it, and assert its seasons equal the contract's.
- **Season ranges:** `[2015, 2022]` reads as a range but could be misread as two seasons. Store explicit season lists.
- **Undefined in the contract:** the target definition for awarded matches, the window length and `min_periods` of rolling features, that rest is league-only, and library versions. Add them so any refit reproduces the same features.
- **Unverifiable here:** the SHA-256 hashes, the notebook (stated as not executed in Jupyter), `download_sources.py`, `audit_sources.py` and `valuation_example.py`. The plan's valuation figures (20 players, EUR 730m, 95% coverage) were not checked.
- **Single-cutoff label:** `current_and_future_outcome_invariance: passed` covers one date. Rename it to include the cutoff, or run it at every fold boundary.

Suggested order of work: tests 2–5 and 8 first, because they can change the row set or target; then the transformation fixes; then the baseline ladder under one decision rule.

I've written the review as a doc: "Football H/D/A data preparation: independent review". You can edit it directly or comment, and I'll revise.

Overall: keep most of the pipeline. I found no leakage in the fitted model. The main problems are below.

Each row is one real match, but only the total is checked. The 19,763 retained rows match the expected league fixtures exactly: 380 per season for 20-team leagues, 306 for 18-team leagues, and 279 for the shortened Ligue 1 2019/20 season. The same arithmetic gives your 14,507 / 1,752 / 3,504 split exactly. Those league formats come from my own knowledge, so confirm them. The doc adds a per-season check that every home/away pairing appears exactly once.
Team names are never checked across seasons. If a club's spelling changed, its form history and its team column would split in two. The doc includes a test for this.
Form history never resets between seasons. I ran create_features on a toy team that was relegated for one season. When it came back, its "last 5" form used matches from two years earlier, and rest days showed 700. Separately, prior_matches keeps rising every season, so test-season values go beyond anything seen in training.
The model almost never predicts a draw. Draw recall on 2023 was 0.0346, which holds macro-F1 down. I'd pick one fixed way of deciding predictions, inside the training folds, and use it for every model compared.
The history gain needs an error range. It averages +0.0145 macro-F1 across the three folds, which isn't yet shown to be more than season-to-season noise. The doc sets out a ladder of baselines, from "always predict home win" upwards, all on the same folds and rules.
Test labels were read twice, though nothing was tuned on them. The plan's H/D/A totals include 2024–25, and the Transfermarkt score check covers test seasons.

What I actually ran:

Count and missingness arithmetic. The Referee, Time and BbAvH gaps line up exactly with league and season boundaries, which shows they come from changes in the file columns over the seasons.
The date-format behaviour and how pandas merges rows with missing keys.
Your create_features on toy data.

That was all in my own workspace, with slightly different library versions from yours. I didn't run your pipeline or touch your raw data, so none of the recommended changes is applied or measured.

GPT-6.2 comparison: no separate GPT-6.2 output was attached. I assumed PREPARATION_PLAN.md holds its recommendations and compared against that. If GPT-6.2 produced a different list, send it and I'll update the comparison table.