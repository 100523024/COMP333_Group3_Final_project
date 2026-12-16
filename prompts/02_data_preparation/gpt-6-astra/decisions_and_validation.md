# Actual decisions and validation

| Item | Who/evidence | Decision/status |
|---|---|---|
| Initial use of neighboring exports | User correction preserved in transcript | Rejected. Redownload from the named websites; obsolete generated datasets excluded. |
| Prediction timing | User's explicit answer | Before each match, using results from earlier dates. |
| Eleven completed seasons | Assistant proposal | Working assumption; team confirmation remains. |
| Blank records | Executed source checks | Remove only two all-empty records; retain source-row log. |
| Current-match information | User's explicit restriction plus executed allowlist/invariance checks | Excluded from X; target separated. |
| Recent form features | Assistant proposal plus expanding training folds | Included in development example; team acceptance remains. |
| Transfermarkt mapping and valuation proxy | Assistant output | Provisional; excluded from fitted baseline pending review. |
| Baseline improvement table | Assignment requires raw baseline | Not measured; current feature-group comparison cannot substitute. |
| Upload and teammate handoff | User explicitly requested | Publish current evidence and actionable work packages. |

Validation evidence: `results/preparation/checks.json`, individual data profiles,
integration/statistic exception CSVs, `training_fold_comparison.csv`,
`validation_metrics.json`, and the valuation example. These are executed results.
Final testing, two-LLM comparisons and direct LLM predictions remain outstanding.

Team members: append your actual judgments and reasons here or in your stage log.
Do not describe assistant-generated decisions as personal team decisions unless
you have reviewed and accepted them.
