# COMP333: Football Prediction with an LLM-Assisted Pipeline

Predict football match outcomes using Football-Data match records and historical team-performance features. The project uses two different LLMs to support the data science workflow and compares a trained classifier with direct LLM predictions.

**Status:** Data preparation, baseline and final classifiers, improvement table, direct LLM predictions, model comparisons and the final integrated notebook are completed. Transfermarkt integration was investigated but excluded due to unreliable team identity mappings.

## Teammates: start here

Read [TEAM_START_HERE.md](TEAM_START_HERE.md) for the original work package distribution, then open
[the final notebook in Colab](https://colab.research.google.com/github/100523024/COMP333_Group3_Final_project/blob/main/COMP333_Group3_final_pipeline.ipynb).
The final notebook uses committed prepared inputs, so the pipeline can be executed without downloading
the raw archive. [The requirement checklist](FINAL_PROJECT_CHECKLIST.md) identifies
the completed project requirements. The final notebook includes the data preparation pipeline, model comparisons, direct LLM predictions, verification process and lessons learned.

## Website-based data preparation

- Sources: [Football-Data](https://www.football-data.co.uk/data.php) and the specified [Kaggle dataset](https://www.kaggle.com/datasets/davidcariboo/player-scores).
- Scope: five top divisions, completed seasons 2015/16–2025/26.
- Prediction timing: before each match, using results from earlier dates.
- Start with [the preparation notebook](notebooks/data_preparation.ipynb) and [the findings and plan](results/preparation/PREPARATION_PLAN.md).
- Download originals with `python notebooks/download_sources.py`; profile them with `python notebooks/audit_sources.py`; run preparation with `python notebooks/data_preparation.py`.
- The scripts require pandas, numpy and scikit-learn. Originals stay in `data/raw_web/`, excluded from Git; the download manifest is saved with the results.
- The prepared feature table and target table are separate. Transfermarkt candidate joins were reviewed and excluded from the final pipeline because reliable team mappings could not be established.
- The baseline and final classifiers were evaluated on the same 3,504 held-out test matches.
- Direct LLM predictions were evaluated on a fixed sample of 200 test matches.

## Folders

| Folder | Purpose |
| --- | --- |
| `data/` | Original source data, integrated and prepared datasets, or reproducible download links |
| `notebooks/` | Working notebooks, data preparation scripts and modeling experiments |
| `prompts/` | Actual prompts, full LLM responses, validation, and human decisions, organized by stage and model |
| `results/` | Evaluation tables, saved predictions, LLM comparisons, and dataset-awareness checks |
| `tests/` | Automated data preparation and verification tests |

Raw downloads are excluded from Git; `data/README.md` supplies source links and
reproduction instructions. Prepared features, separate targets and fixed splits
are committed. Prompt records include the source correction and full public responses.
The final integrated notebook is available at the repository root.

## Project approach

- Predict `H` (home win), `D` (draw), or `A` (away win).
- Document the original inputs and integration, then establish a baseline before the preparation being measured.
- Apply cleaning, transformation, and feature selection; record the effect of each step against the original baseline.
- Use both LLMs to support the technical stages, saving their suggestions, the team's checks, and the final human decisions.
- Keep a fixed chronological split and classifier configuration when comparing preparation steps. Use validation to make choices.
- Use macro-F1 as the primary evaluation metric for the baseline, prepared pipeline variants, and direct LLM predictions.
- Compare the baseline and final trained pipelines on the same complete test dataset.
- Compare direct LLM predictions and trained classifiers on the same fixed sample of 200 matches.
- Keep held-out answers and trained-model predictions out of direct LLM inputs. Save direct predictions before final test scoring.
- Check dataset awareness in fresh LLM conversations before exposing the details being tested.
- Verify historical feature construction through causal checks to prevent data leakage.
- Independently review LLM recommendations before accepting or rejecting them.
- Document the verification process, lessons learned, project limitations and potential future improvements.

The [improvement table](results/improvement_table.csv), [final model comparison](results/final_test_comparison.csv), [two-LLM comparison](results/llm_stage_comparison.csv) and [direct LLM prediction results](results/person4/) are available in the results directory.

## Team and submission

Team members: **Adrian Arribas Díez (40375243) · Idriss Benabdessadek (40248720) · Shenhuan Zhou (40312702) · Vlad Tita · Trinity Hanna (40287921) · Mark Tadros (40250850)**

- **LLM A:** GPT-6 in Codex; recorded model identifier `gpt-6-astra`. Additional GPT model variants are documented in the project records.
- **LLM B:** Claude Opus 5.5. Additional Claude model variants are documented in the project records.
- **Final shared Colab:** [Open the final notebook in Colab](https://colab.research.google.com/github/100523024/COMP333_Group3_Final_project/blob/main/COMP333_Group3_final_pipeline.ipynb).
- **Final notebook:** [COMP333_Group3_final_pipeline.ipynb](COMP333_Group3_final_pipeline.ipynb), available at the repository root.
- **Final presentation:** Completed.
- **Final submission:** Completed.

Repository: [100523024/COMP333_Group3_Final_project](https://github.com/100523024/COMP333_Group3_Final_project)
