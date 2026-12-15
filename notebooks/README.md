# Notebooks

`00_project_starter.ipynb` is the starting outline, not a completed pipeline. Adrian creates the evolving working `final_pipeline.ipynb` and implements integration, fixed splits and the baseline first. Later sections remain explicitly pending until their owners complete them.

Each person receives the latest accepted notebook, reruns the completed sections, appends their own stage, and passes the full working version forward. Follow the [sequential team plan](../docs/team-plan.md) and [handoff contract](../docs/handoff-contract.md). Avoid concurrent edits to the same notebook.

Persons 1-3 use validation results for decisions. Person 3 freezes all four preparation variants and generates their test predictions without scoring them. Person 4 obtains and saves direct LLM predictions, then scores every predictor on the same held-out match IDs and completes independent verification.

Before delivery, Person 4 runs the full agreed notebook from a clean Colab session. Save actual prompts, responses and direct predictions so the notebook can recompute the reported comparisons without requiring new paid LLM calls. Only the agreed pipeline belongs in the final submission notebook.

Create a shared team Colab copy, give the instructor and TAs view access, and add its actual link to README and the final slides. A GitHub preview or starter-launch link does not establish that sharing has been completed.
