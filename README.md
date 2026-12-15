# COMP333: Football Prediction with an LLM-Assisted Pipeline

**Repository:** [100523024/comp333](https://github.com/100523024/comp333)

Predict home wins, draws, and away wins using Football-Data match records and Transfermarkt squad valuations. Compare a trained pipeline with direct LLM predictions, and document how the team validates and improves suggestions from two different LLMs.

**Status: project setup.** This repository contains the collaboration plan and experiment templates. The team's existing Part 1 exports, completed pipeline, actual LLM responses, measured results, and final slides still need to be added. Empty result templates do not represent completed experiments.

## Start here

1. Read the [team plan](docs/team-plan.md) and agree on the six role assignments.
2. The integration owner adds the preserved Part 1 inputs and reviewed team mapping, following the [data guide](data/README.md).
3. Agree on the split, prediction inputs, and two LLMs using the [experiment plan](docs/experiment-plan.md).
4. Each contributor saves their own prompts, full responses, checks, and decisions in [prompts/](prompts/README.md).
5. Complete the [starter notebook](notebooks/00_project_starter.ipynb), then save the agreed final pipeline as `notebooks/final_pipeline.ipynb`.
6. Record real scores in [results/](results/README.md), complete the [presentation outline](docs/presentation-outline.md), and work through the [submission checklist](docs/submission-checklist.md).

[Open the starter notebook in Colab](https://colab.research.google.com/github/100523024/comp333/blob/main/notebooks/00_project_starter.ipynb). This opens the repository's starter; the final team-owned Colab link and instructor/TA sharing are still pending.

## Project decisions

| Item | Agreed starting proposal / status |
| --- | --- |
| Task | Three-class classification: `H` = home win, `D` = draw, `A` = away win |
| Sources | Football-Data and Transfermarkt; exact snapshots and download links pending |
| Main metric | Macro-F1, consistently evaluated over `H`, `D`, and `A` |
| Split | Chronological training, validation, and held-out test periods; exact dates and match IDs pending |
| Preparation | Baseline, then cumulative cleaning, transformation, and feature selection |
| LLM A | Name and version to be recorded by the team |
| LLM B | A different model; name and version to be recorded by the team |
| Shared Colab project | Pending creation and access sharing with the instructor and TAs |
| Final slides | `slides.pdf` is an included draft template; verified results and the shared Colab link are pending |

The baseline must start before the preparation being measured. Recover the original collected inputs instead of relabeling an already-cleaned Part 1 table as raw. Document any indispensable conversion needed to run the baseline.

## Team

Known members from Part 1: **Adrian, Idriss, and Shenhuan**. Add the other three members and everyone's GitHub username before submission. These role labels describe the new phase and are not the original Part 1 person numbers.

| Role | Proposed owner | Main responsibility |
| --- | --- | --- |
| Integration and Colab assembly | Adrian, proposed | Shared inputs, integration checks, final notebook assembly |
| Data preparation | To assign | Cleaning, transformation, feature selection |
| Modeling and evaluation | To assign | Fixed splits, baseline, retraining, macro-F1 tables |
| Direct LLM predictions and verification | To assign | Blind predictions, common-test comparison, independent checks |
| Presenter A | To assign | Dataset-awareness checks, evidence summary, slides 1-4 |
| Presenter B | To assign | Slides 5-8, presentation consistency, final submission checks |

The four technical roles have substantial implementation work. The two presenters have lighter technical duties and prepare the ten-minute presentation. Every technical owner delivers a working notebook section and their own two-LLM evidence.

## Repository guide

| Path | Contents |
| --- | --- |
| `data/` | Source manifest, data documentation, and approved data files or retrieval links |
| `docs/` | Task allocation, experiment protocol, and submission checklist |
| `prompts/` | Prompt drafts, templates, and actual responses organized by stage and LLM |
| `notebooks/` | Starter notebook and, later, the final agreed Colab export |
| `results/` | Improvement table, LLM comparisons, awareness checks, and saved predictions |
| `CONTRIBUTING.md` | Branch, pull request, and handoff workflow |
| `requirements.txt` | Starting Python dependencies; pin the versions used for the final run |
| `slides.pdf` | Draft presentation template; replace placeholders with verified results before submission |

## Experimental rules

- Consult both LLMs at integration, preparation, modeling, and testing; record their actual names and versions.
- Keep the classifier and its settings fixed while measuring preparation effects.
- Report `new_score - baseline_score` after each preparation step, including negative changes.
- Use the same held-out match IDs and the same metric for the baseline, final pipeline, and direct LLM predictions.
- Fit transformations and feature selection on training data; use validation to make choices.
- Use only information available before the match. Check the timestamps of squad valuations and lag any recent-form features.
- Give direct-prediction LLMs labeled training data and test inputs with their targets withheld.
- Run dataset-awareness checks in fresh sessions before showing the information to be recalled.
- Preserve actual prompts and responses. Mark reusable prompts as drafts until they have been executed.

## Working locally

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook notebooks/00_project_starter.ipynb
```

On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1` instead. Colab users can upload the starter notebook directly. When the final shared Colab is created, replace the pending entry above with its actual link.

## Delivery

The supplied assignment brief gives a deadline of **December 18 at 9:00 a.m.** The project plan uses the course's Montreal/Toronto local time; confirm the Moodle deadline display. Submit the slides PDF on Moodle with links to this public repository and the shared Colab.

The final Colab must contain only the agreed pipeline, run from top to bottom, and reproduce the evaluation results. The presentation is ten minutes, given by at least two team members, with about eight slides.

## Sources and data reuse

Requirements are summarized from the team's supplied COMP333 final-project brief. The course PDF is not redistributed here. Record the exact source URLs, snapshot dates, and reuse terms for the datasets in `data/source_manifest.csv`. Source datasets retain their original terms; this setup does not grant a new license over them.
