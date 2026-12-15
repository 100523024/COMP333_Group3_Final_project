# Data handoff

No source data has been added to this starter repository.

Reuse the Football-Data match records, Transfermarkt squad valuations, and reviewed team-name mapping from Part 1. Recover the original collected versions needed to evaluate cleaning; preserve your teammates' original tables.

## What the integration owner supplies

1. Fill `source_manifest.csv` with exact source locations, export dates, coverage, and reuse terms.
2. Preserve original inputs in `raw/` locally. This folder is ignored by Git except for its placeholder.
3. Document how to reproduce or retrieve the inputs without relying on a personal Databricks session.
4. Add the reviewed mapping and approved integrated exports to `processed/` when ready, or document a stable accessible download location.
5. Record row counts, unique matches, unmatched teams, missing valuations, duplicate keys, and any disagreements between the sources.
6. Agree on stable match IDs and column names before others begin implementing their sections.

The proposed analytical fields are a stable match ID, match date, competition, season, home team, away team, pre-match home/away squad valuations, and a target in `H`, `D`, `A`. Map actual source columns explicitly; these names are a proposal, not a claim about the current exports.

Exclude the current match's outcome and post-match statistics from predictors. Verify when each valuation became known. A season label alone does not establish that a valuation was available before kickoff.

Do not change the held-out match population after viewing predictions. Record the split IDs and date boundaries with the experiment results. Preserve withheld labels separately from files supplied to the direct-prediction LLMs.

Only publish data that the team may redistribute. If a source cannot be included or is too large, provide exact retrieval instructions or accessible links as permitted by the assignment.
