# COMP333: Football Prediction with an LLM-Assisted Pipeline

Predict football match outcomes using Football-Data match records and Transfermarkt squad valuations. The project uses two different LLMs to support the data science workflow and compares a trained classifier with direct LLM predictions.

**Status:** Empty project workspace. Data, notebooks, prompt records, results, and the final presentation will be added by the team.

## Folders

| Folder | Purpose |
| --- | --- |
| `data/` | Original source data, integrated and prepared datasets, or reproducible download links |
| `notebooks/` | Working pipeline and the final exported Colab notebook |
| `prompts/` | Actual prompts, full LLM responses, validation, and human decisions, organized by stage and model |
| `results/` | Evaluation tables, saved predictions, LLM comparisons, and dataset-awareness checks |

Each folder contains only a `.gitkeep` placeholder so Git can retain it.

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

Known team members: **Adrian, Idriss, and Shenhuan**. Add the remaining three members before submission.

- **LLM A:** Name and version to be added.
- **LLM B:** A different model; name and version to be added.
- **Final shared Colab:** Link to be added; share access with the instructor and TAs.
- **Final notebook:** Add the agreed pipeline under `notebooks/` and verify it runs from top to bottom.
- **Final presentation:** Add `slides.pdf` at the repository root after the results are complete.

Repository: [100523024/comp333](https://github.com/100523024/comp333)
