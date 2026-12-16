# Website-based data preparation

This replaces the earlier analysis of neighboring exports. All inputs for this
run were downloaded directly from Football-Data and the specified Kaggle dataset.
No neighboring folder was read. Downloaded originals are in `data/raw_web`;
the download manifest records URLs, file sizes, timestamps and SHA-256 hashes.

**Scope assumption:** England E0, France F1, Spain SP1, Germany D1 and Italy I1;
eleven completed seasons, 2015/16 through 2025/26. The ongoing 2026/27 season was
not included. **User-confirmed protocol:** before each match, using results from
earlier dates. Same-day results and same-day valuation updates are excluded.

## Files actually downloaded and inspected

| Source/file | Observed rows | Contents |
|---|---:|---|
| Football-Data: 55 CSVs | 19,765 before removing 2 blank records | One file per division/season; 61–132 source columns depending on file. Fixtures, full/half-time outcomes, statistics and bookmaker odds. |
| Kaggle games.csv | 88,958 | Game IDs, competition, date, season, clubs, goals, positions, managers, attendance, formations and aggregate score. |
| clubs.csv | 796 | Club identities and current/snapshot attributes. |
| competitions.csv | 65 | Competition identity, type, country and metadata. |
| players.csv | 50,149 | Player identities, birth dates, positions and snapshot club/value attributes. |
| player_valuations.csv | 656,301 | Dated player values, player IDs and club associations recorded in valuation rows. |
| transfers.csv | 175,165 | Player movements, effective transfer dates, club IDs, fees and values. |
| appearances.csv | 1,894,350 | Player/game appearances, historical club IDs, minutes, goals, assists and cards. |
| club_games.csv | 177,916 | Two club perspectives per game, including own/opponent goals and win indicator. |
| game_events.csv | 1,274,469 | In-game goals, cards, substitutions and event times. |
| game_lineups.csv | 3,179,016 | Player/game/club lineups, starter/substitute type, position, number and captain flag. |
| countries.csv | 124 | Country identities and aggregate snapshot metadata. |
| national_teams.csv | 124 | National-team identities and snapshot attributes; outside the club-league task. |

There is no `squad_values.csv` in this Kaggle download. Any squad value must be
constructed with documented historical membership and cutoff rules. Raw schemas
are saved in `schemas.json`; full-table missingness profiles and row counts were
computed. Duplicate-key checks were performed for games, clubs, competitions,
players, valuations and transfers; no claim of exhaustive duplicate checking is
made for every large event/lineup table.

## Cleaning

### What you observed in my data

- Two entirely blank source records, in 2015/16 F1 and I1 files. Removing just
  those leaves 19,763 matches from 2015-08-07 through 2026-05-24.
- Source dates use both `dd/mm/yy` and `dd/mm/yyyy`. Seasons are taken from the
  downloaded file directory. There are 221 2019-season matches in July–August
  2020; a simplistic July boundary would misclassify them.
- After blank removal, no duplicate league/season/home/away fixture keys, missing
  core targets, invalid H/D/A labels, score/label disagreements, negative counts
  or fractional count values were found in the checked fields.
- One suspicious record: Newcastle–West Ham, 2021-08-15, has AS=8 and AST=9.
  It is flagged without guessing a corrected count.
- Referee is missing in 15,583 matches, all four non-English leagues. Time is
  missing in 7,304; halftime goals in 3; shots in 2; B365H in 6; AvgH in 7,305;
  BbAvH in 12,459. The average-odds gaps largely reflect different historical
  schemas. They are not automatically random missing observations.
- In clubs.csv, all 796 total_market_value values are missing. In players.csv,
  market_value_in_eur is missing in 8,621 rows. In transfers.csv, transfer_fee
  is missing in 61,526 rows. Unknown fees are not necessarily free transfers.
- No duplicate checked primary/composite keys in the six Kaggle tables named
  above. No negative historical valuation amounts; one is zero. All valuation
  player IDs are found in players.csv.
- Transfers include 444 dates after the audit date, 2026-12-16, and run through
  2030-06-30. These may be scheduled movements or loan returns, not corrupt data.
- Across all competitions, 1,214 games reference competition IDs absent from
  competitions.csv. Club coverage is also incomplete globally. After filtering
  to the five target leagues and chosen seasons, both club-ID references are
  completely covered by clubs.csv. Missing catalog rows are not a reason to
  discard valid target-league matches automatically.
- A training-period fixture-based crosswalk proposes 152 aliases, such as
  Alaves → Deportivo Alavés and Ath Bilbao → Athletic Bilbao. These are REVIEW
  candidates, not approved identities. It leaves 664 matches unmatched, plus
  six date and two score disagreements among matched fixtures. Do not describe
  those 664 as definitely absent from Kaggle: some aliases are unresolved.

### Your recommendation

| Check before fixing | Action | Verify | Risk/loss |
|---|---|---|---|
| Are all original columns empty? | Remove only confirmed blank rows; log file/line. | Exactly two removals; no fixture removed. | Testing only a few columns could discard incomplete real matches. |
| Header whitespace/BOM and date formats | Read UTF-8 with BOM handling; strip whitespace; parse the two observed formats explicitly. | No unparsed dates or duplicate headers. | Broad text normalization can collapse different names. |
| Numeric conversion and valid ranges | Convert explicitly; flag nonnumeric, negative/fractional counts or decimal odds <=1. | Conversion failures and invalid values reported. | Do not clip legitimate extremes merely because they are unusual. |
| Duplicate identities and conflicting outcomes | Investigate duplicates and source revisions; never keep an arbitrary first row. | Unique fixture keys and consistent targets. | Replays and awarded scores may need separate treatment. |
| Missingness by training league/season | Apply domain rules first; fit imputation only on training. | Report retained rows and missingness indicators. | Complete-case filtering biases leagues, eras and promoted teams. |
| Team identity, dates and join cardinality | Review crosswalks; left join on validated IDs and fixture keys; inspect date discrepancies. | No row multiplication, explicit unmatched table. | Fuzzy matching and inner joins can silently create bias. |
| Historical membership and transfer dates | Keep effective and known-at dates separate; exclude later effective events at each cutoff. | Membership interval valid at kickoff. | Future scheduled returns must not rewrite historical rosters. |

### Code or checks

The cleaning and integration cells in `notebooks/data_preparation.ipynb` and the
equivalent `.py` implement these checks. Dates use explicit `%d/%m/%Y` with a
`%d/%m/%y` fallback. Every merge specifies its expected cardinality. Targets are
validated, never imputed. Blank rows, suspicious statistics, odds problems,
candidate aliases and integration exceptions have separate CSV reports.

### How I should validate the result

Check the removed-row log; all source fields must be empty. Confirm 19,763 unique
retained match IDs. Review aliases and every date/result discrepancy against the
source. Score disagreement examples are Bastia–Lyon on 2017-04-16 and Verona–Roma
on 2020-09-19. Decide whether the target means the on-field result or official
awarded result before resolving them; the current model consistently retains FTR.
Review missingness by league/season and check key uniqueness before every join.
Full-dataset structural auditing does not authorize tuning thresholds or feature
choices from test distributions or labels.

### Possible risks or limitations

Cross-source disagreements can reflect definitions rather than incorrect records.
The downloads are retrospective snapshots: games end on 2026-07-06 and player
valuations on 2026-06-12, so a December download does not imply December coverage.
Current club, contract, market value and highest-ever market value can disclose
future information for historical matches. Do not backfill such snapshot fields.

## Transformation

### What you observed in my data

Fixture identities, dates and past results support pre-match features. Current
match FTHG, FTAG, FTR, HTHG, HTAG, HTR and match statistics reveal information
unavailable at the prediction cutoff. Kaggle also contains the raw dated player
history needed to prototype valuation features.

Do not infer a field's historical meaning from its name alone: 238,618 valuation
rows have a club ID different from that player's snapshot current_club_id, and
many players have multiple club IDs across valuation dates. Conversely, a last
valuation club record is not proof of a complete roster on a later date. There
are 92,973 valuation rows whose club is outside clubs.csv's catalog.

### Your recommendation

- One-hot encode Div, HomeTeam, AwayTeam and match month, fitting categories on
  training only. Use handle_unknown='ignore' for newly seen teams. Do not assign
  ordinal meaning to numeric club IDs.
- Build average points and goal difference over the previous five observed
  matches, using both home and away appearances. Shift before rolling; permit
  only earlier dates. Add rest days and number of previous observations.
- Median-impute numeric history inside the training pipeline, retain missingness
  indicators, and standardize for logistic regression. Tree models generally do
  not need standardization. Do not impute missing labels.
- For historical player values, join each known historical player to the latest
  valuation strictly before the forecast date; retain valuation age and coverage.
  Do not join a season to all valuation records and sum repeated player values.
- A tested prototype uses the previous observed game's squad and dated values.
  This is a *previous-squad value proxy*, not the actual upcoming squad. It avoids
  using the current game's lineup and avoids assigning historical players through
  players.current_club_id. Consider log1p(value), home-away log differences,
  coverage and valuation age after the identity crosswalk is approved.
- Optional odds features require an explicit collection-time check. Implied
  probabilities are inverse decimal odds normalized to sum to one. Because the
  user selected earlier-date information, same-day prices cannot be presumed
  eligible. AvgH and BbAvH come from differing periods/definitions and should not
  be coalesced without source review. Odds are excluded from the fitted baseline.

### Code or checks

The main notebook creates causal history with
`groupby(...).transform(lambda s: s.shift(1).rolling(5, min_periods=1).mean())`.
It checks previous dates are strictly earlier and rejects same-team/same-date
fixtures requiring special handling. Metadata/IDs remain available for auditing,
but an explicit allowlist determines X. `targets_SEPARATE.csv` contains y only.

`notebooks/valuation_example.py` selects a prior lineup, then each player's most
recent valuation before kickoff, and validates a one-to-one player merge. The
executed example used club 31, kickoff 2022-10-19, and its 2022-10-16 squad:
20 players, 19 valued (95% coverage), EUR 730m observed total, mean valuation age
103.53 days. The missing player is not assumed worthless. This prototype is
excluded from the model and does not establish full-dataset roster correctness.

### How I should validate the result

Trace a team's first six matches; the first has missing history and the sixth
uses only the first five. The executed invariance test changed all results on
and after 2021-01-01 and confirmed no features on or before that date changed.
For valuation features, assert every valuation date and roster date precedes the
forecast date, inspect transfer cases and report coverage, not just totals.

### Possible risks or limitations

Rest is since a recorded league game, not necessarily the last cup/international
match. Prior squad membership is stale after transfers, injuries and rotation.
A valuation date is not a publication/revision timestamp; contemporaneous
availability remains an assumption requiring source documentation. Same-day
updates are conservatively excluded. Full-season means, bfill/interpolation from
future dates and the current match's statistics are prohibited predictors.

## Feature selection

### What you observed in my data

There are H=8,710, D=4,959 and A=6,094 retained labels. Current scores/results,
event statistics, is_win, aggregate, attendance and unverified snapshot fields
are unsuitable inputs regardless of their apparent correlation with the target.

### Your recommendation

First apply the availability allowlist. Then compare meaningful feature groups
using expanding chronological folds. Fit a fresh imputer, encoder, scaler,
selector (if used) and classifier within each fold; do not pre-fit them on the
whole dataset. Selection by importance/correlation must also stay inside these
folds. Prefer group ablation to automatic selection over thousands of raw columns.
Validation permutation importance is an optional diagnostic, but correlated
features may substitute for one another. Never select on test performance.

### Code or checks

The executed code compares team/league/month features with and without recent
history. Expanding folds validate on seasons 2020, 2021 and 2022, each trained on
earlier seasons. A separate validation uses 2023; test is 2024–2025. These are
start-year labels. Whole dates remain within one partition:

| Partition | Rows |
|---|---:|
| Training seasons 2015–2022 | 14,507 |
| Validation season 2023 | 1,752 |
| Test seasons 2024–2025 | 3,504 |

Pipelines fit medians, category vocabularies, scaling and classifier parameters
only from the training portion. Missingness thresholds/outlier caps, if added,
must be defined from domain rules or estimated only inside training folds.
After model choices are frozen, refit on training+validation and score test once.

### How I should validate the result

| Validation season within training period | Identity/calendar macro-F1 | Plus history macro-F1 |
|---|---:|---:|
| 2020 | 0.3979 | 0.4116 |
| 2021 | 0.4068 | 0.4171 |
| 2022 | 0.4015 | 0.4210 |

History was selected from these training folds. Its separate 2023 validation
macro-F1 was **0.3999**, accuracy **0.5029**, and draw recall only **0.0346**.
This is a modest baseline with poor draw detection, not a successful final model.
Class weights/model tuning can be explored within training folds, keeping the
test sealed. No test predictions or test scores were computed.

### Possible risks or limitations

Multiple validation experiments can overfit validation. Results depend on the
forecast protocol and seasons. Previous validation/test outcomes may update
causal history once they become earlier-date observations, as the user allowed;
they never refit preprocessing or select features. A forecast of an entire season
at once would require frozen history instead. The Transfermarkt crosswalk remains
provisional, so the fitted models use only verified Football-Data feature inputs.

## Reproduction and actual execution

From the repository root, install pandas, numpy and scikit-learn, then run:

```bash
python notebooks/download_sources.py
python notebooks/audit_sources.py
python notebooks/data_preparation.py
python notebooks/valuation_example.py
```

The scripts ran with pandas 3.1.2, numpy 2.5.5 and scikit-learn 1.10.0.
The notebook contains the same preparation code with explanatory cells; it has
not been separately executed in Jupyter. Downloads, table profiles, structural
checks, the causal invariance check, seven classifier fits and the valuation
prototype ran. Integration exceptions remain unresolved; no results are fabricated.
Large raw downloads and the superseded local-export work are excluded from Git.
No remote repository changes were made.

Sources: [Football-Data](https://www.football-data.co.uk/data.php),
[column definitions](https://www.football-data.co.uk/notes.txt),
[specified Kaggle dataset](https://www.kaggle.com/datasets/davidcariboo/player-scores),
[scikit-learn leakage guidance](https://scikit-learn.org/stable/common_pitfalls.html).
