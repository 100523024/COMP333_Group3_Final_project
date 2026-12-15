# LLM prompts and responses

This directory will hold the team's **actual interactions** with two different LLMs. It currently contains templates and draft prompts only; no experiments have been performed or recorded here.

## Organization

| Directory | Evidence to save |
| --- | --- |
| `00_dataset_awareness/` | Checks made before revealing the dataset or the answers being probed. |
| `01_integration/` | Reviews of source schemas, team mappings, season alignment, and joins. |
| `02_preparation/` | Separate records for cleaning, transformation, and feature selection. |
| `03_modeling/` | Baseline and classifier recommendations, validation, and modeling decisions. |
| `04_testing/` | Verification proposals, checks performed, and observed outcomes. |
| `05_direct_prediction/` | Exact inputs and outputs for direct outcome predictions. |

Each stage has `model_a/` and `model_b/` folders. These are neutral placeholders: record the actual provider, model name, and version in every interaction. If a version is not exposed, state that explicitly rather than guessing it.

## Recording an interaction

1. Copy [TEMPLATE.md](TEMPLATE.md) into the appropriate stage and model folder.
2. Give the file a descriptive name, for example `YYYY-MM-DD_cleaning_01.md`.
3. Save the exact prompt and full response, including follow-up messages and any code or attachments needed to understand the response.
4. Record what the team checked, the actual outcome, and the decision made by a human.
5. Link to the corresponding code change and measured result when available.

Each technical owner records both LLMs for their own stage. Presenters summarize these records; they do not reconstruct missing conversations.

Use equivalent initial context for the two LLMs so their proposals can be compared. A later cross-critique is useful, but record it separately from the independent initial responses. Never describe a new review of Part 1 as an interaction that happened during Part 1.

## Input boundaries

- Fit preparation steps and make modeling choices using training and validation data only.
- For direct prediction, provide labeled training examples and test features with their outcomes withheld. Save predictions before scoring them against the answers.
- Run dataset-awareness probes in fresh conversations before revealing the requested answers. Use non-test examples for row-completion probes and report the limitations of what was observed.
- Record input filenames, column lists, row IDs or immutable data versions, and any sampling or batching rule. Do not put credentials in logs.

[drafts.md](drafts.md) contains starting prompts to adapt. **Those drafts are not evidence that an LLM was consulted.**
