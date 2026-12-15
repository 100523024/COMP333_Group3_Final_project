# Contributing

Start with the [team plan](docs/team-plan.md), [experiment plan](docs/experiment-plan.md), and [submission checklist](docs/submission-checklist.md). Roles and unfilled fields are proposals until confirmed by the team.

## Working together

1. Confirm your role and GitHub handle with the repository owner. Viewing a public repository does not provide write access.
2. Create a focused branch, for example `feat/cleaning`, `feat/model-evaluation`, or `docs/presentation`.
3. Keep changes within your agreed area. Coordinate before changing shared schemas, target labels, split IDs, or metric definitions.
4. Run the affected work, save actual outputs, and document both LLMs' contributions.
5. Open a pull request explaining what changed, why, and how it was verified. Link the relevant prompt records and results.
6. Ask a teammate to review the handoff. The integration owner assembles completed sections into the final notebook.

Avoid concurrent edits to the same final notebook. Prepare separate modules or work on branches, then coordinate integration. Preserve original Part 1 inputs and teammates' source tables.

## Evidence with each technical change

Include prompts and complete LLM responses, the checks you performed, decisions you made, and actual metric changes when applicable. Use the common macro-F1 definition and saved split IDs. Clearly distinguish planned work, failed experiments, and verified findings.

Do not invent results or retroactively fabricate prompts. Keep failed suggestions when they explain a human correction. Do not tune decisions using the held-out test outcomes.

## Repository content

Keep code and the final notebook in their agreed locations. Store LLM records under `prompts/`, evaluation outputs under `results/`, and dataset instructions under `data/`. Only add data the team has agreed to publish; otherwise provide documented source links. Keep credentials and local configuration out of commits.

Verify that a teammate can reproduce your section. Populate templates with actual evidence.
