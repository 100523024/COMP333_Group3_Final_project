# Data access and model handoff

The originals were downloaded from:

- https://www.football-data.co.uk/data.php — E0, F1, SP1, D1, I1, seasons 2015/16–2025/26.
- https://www.kaggle.com/datasets/davidcariboo/player-scores — the public archive's 12 CSV tables.

The raw archive and extracted files are too large for normal Git commits. They
are excluded from Git, as allowed by the assignment's data-or-links requirement.
Run `python notebooks/download_sources.py` from the repository root to recreate
`data/raw_web/`. It downloads over HTTPS and records SHA-256 hashes. The recorded
snapshot is identified by [download_manifest.json](../results/preparation/download_manifest.json).
Kaggle's latest archive can change; compare its hash with this manifest before
claiming exact reproduction. A new snapshot requires rerunning the audit.

## Start without downloading raw data

Use [team_starter.ipynb](../notebooks/team_starter.ipynb). The committed working
tables are sufficient for model exploration:

- [prematch_features.csv](../results/preparation/prematch_features.csv): engineered features plus audit metadata.
- [targets_SEPARATE.csv](../results/preparation/targets_SEPARATE.csv): match_id and H/D/A target.
- [split_manifest.csv](split_manifest.csv): frozen match membership in train/validation/test.
- [feature_contract.json](feature_contract.json): allowed categorical/numeric inputs.

These are prepared inputs, **not the assignment's pre-preparation baseline**.
Do not select every numeric column or train directly on the cleaned audit table.
Always align features, labels and split rows by match_id; check unique keys.
Keep held-out labels out of direct-LLM input packages.

To rebuild everything, install pandas/numpy/scikit-learn, then run download_sources.py,
audit_sources.py, data_preparation.py and valuation_example.py in that order.
Recorded environment: pandas 3.1.2, numpy 2.5.5, scikit-learn 1.10.0.
