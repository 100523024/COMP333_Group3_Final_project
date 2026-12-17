# COMP333: Football Prediction with an LLM-Assisted Pipeline

Predict football match outcomes using Football-Data match records and Transfermarkt squad valuations. The project uses two different LLMs to support the data science workflow and compares a trained classifier with direct LLM predictions.

**Status:** Website-based preparation and a team starter are included. Transfermarkt identity mappings still require review; the final model and submission remain to be completed.

## Teammates: start here

Read [TEAM_START_HERE.md](TEAM_START_HERE.md), claim a work package, then open
[the team starter in Colab](https://colab.research.google.com/github/100523024/COMP333_Group3_Final_project/blob/main/notebooks/team_starter.ipynb).
The starter uses committed prepared inputs, so modeling can begin without downloading
the raw archive. [The requirement checklist](FINAL_PROJECT_CHECKLIST.md) identifies
what is delivered and what remains. The starter is not the final submitted Colab.

## Website-based data preparation

- Sources: [Football-Data](https://www.football-data.co.uk/data.php) and the specified [Kaggle dataset](https://www.kaggle.com/datasets/davidcariboo/player-scores).
- Scope assumption: five top divisions, completed seasons 2015/16–2025/26.
- Prediction timing: before each match, using results from earlier dates.
- Start with [the preparation notebook](notebooks/data_preparation.ipynb) and [the findings and plan](results/preparation/PREPARATION_PLAN.md).
- Download originals with `python notebooks/download_sources.py`; profile them with `python notebooks/audit_sources.py`; run preparation with `python notebooks/data_preparation.py`.
- The scripts require pandas, numpy and scikit-learn. Originals stay in `data/raw_web/`, excluded from Git; the download manifest is saved with the results.
- The prepared feature table and target table are separate. Transfermarkt candidate joins are for review and are excluded from the fitted baseline. No test score has been computed.

## Folders

| Folder | Purpose |
| --- | --- |
| `data/` | Original source data, integrated and prepared datasets, or reproducible download links |
| `notebooks/` | Working pipeline and the final exported Colab notebook |
| `prompts/` | Actual prompts, full LLM responses, validation, and human decisions, organized by stage and model |
| `results/` | Evaluation tables, saved predictions, LLM comparisons, and dataset-awareness checks |

Raw downloads are excluded from Git; `data/README.md` supplies source links and
reproduction instructions. Prepared features, separate targets and fixed splits
are committed. Prompt records include the source correction and full public responses.

## Project approach

- Predict `H` (home win), `D` (draw), or `A` (away win).
- Document the original inputs and integration, then establish a baseline before the preparation being measured.
- Apply cleaning, transformation, and feature selection; record the effect of each step against the original baseline.
- Use both LLMs at each technical stage, saving their suggestions, the team's checks, and the final human decisions.
- Keep a fixed chronological split and classifier configuration when comparing preparation steps. Use validation to make choices.
- Use macro-F1 on the same held-out matches for the baseline, prepared pipeline variants, and direct LLM predictions.
- Keep held-out answers and trained-model predictions out of direct LLM inputs. Save direct predictions before final test scoring.
- Check dataset awareness in fresh LLM conversations before exposing the details being tested.

## Team and submission

Known team members: **Adrian, Idriss Benabdessadek (student ID: 40248720), and Shenhuan**. Add the remaining three members before submission.

- **LLM A:** GPT-6 in Codex; recorded model identifier `gpt-6-astra`.
- **LLM B:** A different model; name and version to be added.
- **Final shared Colab:** Link to be added; share access with the instructor and TAs.
- **Final notebook:** Add the agreed pipeline under `notebooks/` and verify it runs from top to bottom.
- **Final presentation:** Add `slides.pdf` at the repository root after the results are complete.

Repository: [100523024/COMP333_Group3_Final_project](https://github.com/100523024/COMP333_Group3_Final_project)
