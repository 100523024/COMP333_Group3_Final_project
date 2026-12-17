# Preparation review prompt

Model: Claude Opus 5.5 (claude.ai, new chat)
Date: 2026-12-17

Attached files: notebooks/data_preparation.py, results/preparation/PREPARATION_PLAN.md, results/preparation/checks.json, data/feature_contract.json

## Prompt

Also review the integration: how the 55 Football-Data files were combined, how team names and dates were checked, and whether each row is one real match. We are predicting H (home win), D (draw) and A (away win) in five European football leagues before each match using strictly earlier-date results. Our team uses macro-F1 and chronological train/validation/test splits (2015–2022 / 2023 / 2024–2025 season starts). The currently available audit CSV already underwent initial cleaning, and Transfermarkt joins are not approved. Review the preparation code and evidence independently. Recommend and critique cleaning (missingness, duplicates, dates and inconsistent values), transformations (historical rolling form, calendar, rest and prior matches, encoding and imputation), leakage prevention, feature selection using training-only chronological folds, and a fair raw-baseline comparison. Explain what to retain, change, or reject, with reasons and concrete validation tests. Do not claim that you ran code if you did not. Do not use test labels or tune on test. Distinguish what is observed in the supplied files from assumptions.

After receipt, compare the actual recommendations with GPT-6.2 and document whether each led to an implemented change, its verification, and measured effect or reason it was not applied.
