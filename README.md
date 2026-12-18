# COMP333: Football Prediction with an LLM-Assisted Pipeline

Predict football match outcomes using Football-Data match records and historical team-performance features. The project uses two different LLMs to support the data science workflow and compares a trained classifier with direct LLM predictions.

**Status:** Data preparation, baseline and final classifiers, improvement table, direct LLM predictions, model comparisons and the final integrated notebook are completed. Transfermarkt integration was investigated but excluded due to unreliable team identity mappings.

## Teammates: start here

Read [TEAM_START_HERE.md](TEAM_START_HERE.md) for the original work package distribution, then open
[the final notebook in Colab](https://colab.research.google.com/github/100523024/COMP333_Group3_Final_project/blob/main/COMP333_Group3_final_pipeline.ipynb).
The final notebook uses committed prepared inputs, so the pipeline can be executed without downloading
the raw archive. [The requirement checklist](FINAL_PROJECT_CHECKLIST.md) identifies
the completed project requirements. The final notebook includes the data preparation pipeline, model comparisons, direct LLM predictions, verification process and lessons learned.

## Grading guide 

Everything below is in this repository or the final Colab. Links open the exact file.

- **Final Colab:** [Open in Colab](https://colab.research.google.com/github/100523024/COMP333_Group3_Final_project/blob/main/COMP333_Group3_final_pipeline.ipynb) (same notebook as [COMP333_Group3_final_pipeline.ipynb](COMP333_Group3_final_pipeline.ipynb)). It clones this repo and runs top to bottom with **Runtime > Run all**; no raw download needed.
- **Task:** predict the full-time result H / D / A (3-class classification) of top-5 European league matches before kickoff.
- **Metric:** macro-F1. **Split by time:** train 2015/16–2022/23, validation 2023/24, test 2024/25–2025/26 (3,504 matches), fixed in [data/split_manifest.csv](data/split_manifest.csv).
- **LLMs:** GPT-6 (`gpt-6-astra`, plus GPT-6.2, GPT-6 Luna, ChatGPT-6) and Claude (Opus 5.5, plus Haiku 5.5). Every prompt and full response is under [prompts/](prompts/).

### Where each graded item is

| Graded item (weight) | Colab section | Main files in this repo |
|---|---|---|
| Stage 0, data discovery (5%) | 0. Setup and data loading | [download_sources.py](notebooks/download_sources.py), [audit_sources.py](notebooks/audit_sources.py), [download_manifest.json](results/preparation/download_manifest.json), [file_inventory.csv](results/preparation/file_inventory.csv), [schemas.json](results/preparation/schemas.json), per-file profiles `results/preparation/*_profile.csv`, [league_season_counts.csv](results/preparation/league_season_counts.csv), [missing_by_league_season.csv](results/preparation/missing_by_league_season.csv), [PREPARATION_PLAN.md](results/preparation/PREPARATION_PLAN.md) |
| Stage 1, data integration (10%) | 1. Data integration | [data_preparation.py](notebooks/data_preparation.py), [team_mapping_candidates_REVIEW.csv](results/preparation/team_mapping_candidates_REVIEW.csv), [integration_issues_REVIEW.csv](results/preparation/integration_issues_REVIEW.csv), [valuation_example.py](notebooks/valuation_example.py) (Transfermarkt join test, excluded), LLM log: [prompts/02_data_preparation/](prompts/02_data_preparation/) |
| Stage 2, data preparation (15%) | 3. Cleaning, 4. Transformation, 5. Feature selection, 6. Improvement table | [improvement_table.csv](results/improvement_table.csv), [preparation_effects_report.md](results/preparation_effects_report.md), [person2_preparation.ipynb](notebooks/person2_preparation.ipynb), [results/person2/](results/person2/), [training_fold_comparison.csv](results/preparation/training_fold_comparison.csv), LLM logs: [gpt-6-astra](prompts/02_data_preparation/gpt-6-astra/), [gpt-6.2](prompts/02_data_preparation/gpt-6.2/), [claude-opus-5.5](prompts/02_data_preparation/claude-opus-5.5/) |
| Stage 3, modeling and testing (10%) | 2. Baseline, 7. Final test | [baseline_and_improvement.py](notebooks/baseline_and_improvement.py), [final_test_comparison.csv](results/final_test_comparison.csv), [metrics_detail.csv](results/metrics_detail.csv), [test_predictions_baseline.csv](results/test_predictions_baseline.csv), [test_predictions.csv](results/test_predictions.csv), LLM log: [prompts/modeling/](prompts/modeling/) |
| Verification and dataset-awareness check (10%) | 10. Verification and Human Validation | [tests/test_person2_preparation.py](tests/test_person2_preparation.py), [checks.json](results/preparation/checks.json), awareness checks: [prompts/modeling/03_dataset_awareness_check.md](prompts/modeling/03_dataset_awareness_check.md), [ChatGPT-6](prompts/04_direct_prediction/chatgpt-6/01_awareness_check.md), [Claude Opus 5.5](prompts/04_direct_prediction/claude-opus-5.5/01_awareness_check.md), memory probe: [memory_probe_scores.csv](results/person4/memory_probe_scores.csv) |
| Two-LLM comparison (12%) | 9. Two-LLM comparison | [llm_stage_comparison.csv](results/llm_stage_comparison.csv), [Claude Opus 5.5 vs GPT-6.2 on preparation](prompts/02_data_preparation/claude-opus-5.5/03_comparison_with_gpt-6.2.md), [Claude Haiku 5.5 critique of GPT-6 Luna](prompts/modeling/claude-haiku-5.5/02_critique_of_gpt6_luna_answer.md), [modeling decisions](prompts/modeling/decisions_and_validation.md) |
| Pipeline vs direct LLM prediction (15%) | 8. Direct LLM prediction vs our pipeline | [FINDINGS.md](results/person4/FINDINGS.md), [direct_llm_comparison.csv](results/person4/direct_llm_comparison.csv), [same 200 test match IDs](data/person4_direct_llm_sample_ids.csv), saved answers: [direct_predictions/](results/person4/direct_predictions/), prompts: [prompts/04_direct_prediction/](prompts/04_direct_prediction/), code: [person4_direct_llm.ipynb](notebooks/person4_direct_llm.ipynb) |
| GitHub repository and Colab (10%) | whole notebook | this README, [folder table](#folders), [data/README.md](data/README.md) (source links and how to re-download), [requirements.txt](requirements.txt) |
| Phase 1 report (3%), presentation and demo (10%) | – | Submitted on Moodle (slides PDF). |

### "What the LLM recommended, how we validated it, what we decided"

Each stage folder in `prompts/` holds the prompt, the full response, and a decisions file:

| Stage | LLM recommendation | Our validation and decision |
|---|---|---|
| Data preparation (GPT-6) | [02_website_redo.md](prompts/02_data_preparation/gpt-6-astra/02_website_redo.md) | [decisions_and_validation.md](prompts/02_data_preparation/gpt-6-astra/decisions_and_validation.md) |
| Data preparation (GPT-6.2) | [02_response.md](prompts/02_data_preparation/gpt-6.2/02_response.md) | [03_decisions.md](prompts/02_data_preparation/gpt-6.2/03_decisions.md) |
| Data preparation (Claude Opus 5.5) | [02_response.md](prompts/02_data_preparation/claude-opus-5.5/02_response.md) | [03_comparison_with_gpt-6.2.md](prompts/02_data_preparation/claude-opus-5.5/03_comparison_with_gpt-6.2.md) |
| Modeling (GPT-6 Luna, Claude Haiku 5.5) | [01_metric_and_baseline.md](prompts/modeling/gpt-6-luna/01_metric_and_baseline.md), [02_critique](prompts/modeling/claude-haiku-5.5/02_critique_of_gpt6_luna_answer.md) | [decisions_and_validation.md](prompts/modeling/decisions_and_validation.md) |
| Direct prediction (ChatGPT-6, Claude Opus 5.5) | [prompts/04_direct_prediction/](prompts/04_direct_prediction/) | [FINDINGS.md](results/person4/FINDINGS.md) |

**Cases where the LLM was wrong:** GPT-6 first used local exports instead of the named websites (rejected and redone, see [01_initial_attempt_SUPERSEDED.md](prompts/02_data_preparation/gpt-6-astra/01_initial_attempt_SUPERSEDED.md)); GPT-6.2 approved the `prior_matches` and `rest_days` features, which Claude Opus 5.5 flagged and we confirmed drift out of the training range (see [comparison](prompts/02_data_preparation/claude-opus-5.5/03_comparison_with_gpt-6.2.md)).

**Live demo step:** Colab section 4 (Transformation), the `# Leakage test` cell. Its prompt logs are [gpt-6-astra/02_website_redo.md](prompts/02_data_preparation/gpt-6-astra/02_website_redo.md) and [decisions_and_validation.md](prompts/02_data_preparation/gpt-6-astra/decisions_and_validation.md).

The original requirement list is in [FINAL_PROJECT_CHECKLIST.md](FINAL_PROJECT_CHECKLIST.md).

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
