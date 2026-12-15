# COMP333: Football Prediction with an LLM-Assisted Pipeline

**Repository:** [100523024/comp333](https://github.com/100523024/comp333)

Predict home wins, draws, and away wins using Football-Data match records and Transfermarkt squad valuations. Compare a trained pipeline with direct LLM predictions, and document how the team validates and improves suggestions from two different LLMs.

**Status: project setup.** This repository contains the collaboration plan and experiment templates. The team's existing Part 1 exports, completed pipeline, actual LLM responses, measured results, and final slides still need to be added. Empty result templates do not represent completed experiments.

## Start here

1. Follow the [sequential team plan](docs/team-plan.md). **Adrian is Person 1**; assign names to Persons 2-6.
2. Adrian starts with the [first-part checklist](docs/adrian-first-part.md): original inputs, awareness probes, integration, fixed splits and an executable baseline.
3. Each person receives and extends the previous person's complete package using the [handoff contract](docs/handoff-contract.md) and [experiment plan](docs/experiment-plan.md).
4. Each contributor saves their own prompts, full responses, checks, and decisions in [prompts/](prompts/README.md).
5. Start from the [starter notebook](notebooks/00_project_starter.ipynb) and extend one working `notebooks/final_pipeline.ipynb`. Person 4 verifies the completed pipeline.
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
| Final slides | Pending; Person 6 produces root `slides.pdf` from the completed results and presentation outline |

The baseline must start before the preparation being measured. Recover the original collected inputs instead of relabeling an already-cleaned Part 1 table as raw. Document any indispensable conversion needed to run the baseline.

## Team

Known members from Part 1: **Adrian, Idriss, and Shenhuan**. Add the other three members and everyone's GitHub username before submission. These role labels describe the new phase and are not the original Part 1 person numbers.

| Order | Owner | Complete package to hand over |
| --- | --- | --- |
| 1 | **Adrian** | Original inputs, awareness probes, validated integration, fixed splits and executable baseline |
| 2 | To assign | Cleaning and transformation, each with fixed-model validation results |
| 3 | To assign | Feature selection, four frozen variants, test predictions and blind LLM input exports |
| 4 | To assign | Direct LLM predictions, final test scoring, independent verification and complete Colab |
| 5 | Presenter A, to assign | Evidence synthesis, LLM/awareness summary and slides 1-4 |
| 6 | Presenter B, to assign | Slides 5-8, combined final PDF, rehearsals and delivery checks |

Persons 1-4 have substantial technical work. Persons 5-6 have lighter technical duties and prepare the ten-minute presentation. Each owner passes the same runnable notebook forward, along with inputs, outputs, real LLM evidence and a short handoff note. Persons 1-3 use validation for decisions; Person 4 scores the held-out test set only after direct predictions have been saved.

## Repository guide

| Path | Contents |
| --- | --- |
| `data/` | Source manifest, data documentation, and approved data files or retrieval links |
| `docs/` | Task allocation, experiment protocol, and submission checklist |
| `prompts/` | Prompt drafts, templates, and actual responses organized by stage and LLM |
| `notebooks/` | Starter notebook and, later, the final agreed Colab export |
| `results/` | Improvement table, LLM comparisons, awareness checks, and saved predictions |
| `docs/handoff-contract.md` | Shared interface, handoff packet and acceptance checks |
| `docs/adrian-first-part.md` | Adrian's first-stage checklist and starting prompt |
| `slides.pdf` | Required final presentation, to be produced after the experiments |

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

## Running a handoff

Use the documented Colab environment and data locations in the incoming handoff. Adrian records the actual dependency versions and baseline configuration; each next owner reruns the completed sections in a fresh session before extending them. The completed notebook must not depend on an undocumented personal folder or a previous author's runtime state.

## Delivery

The supplied assignment brief gives a deadline of **December 18 at 9:00 a.m.** The project plan uses the course's Montreal/Toronto local time; confirm the Moodle deadline display. Submit the slides PDF on Moodle with links to this public repository and the shared Colab.

The final Colab must contain only the agreed pipeline, run from top to bottom, and reproduce the evaluation results. The presentation is ten minutes, given by at least two team members, with about eight slides.

## Sources and data reuse

Requirements are summarized from the team's supplied COMP333 final-project brief. The course PDF is not redistributed here. Record the exact source URLs, snapshot dates, and reuse terms for the datasets in `data/source_manifest.csv`. Source datasets retain their original terms; this setup does not grant a new license over them.

