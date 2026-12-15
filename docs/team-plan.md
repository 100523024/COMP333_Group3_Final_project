# Team plan

## Proposed responsibilities

This allocation is provisional. Known members are Adrian, Idriss, and Shenhuan. Add the remaining names and everyone's GitHub handle, confirm the two presenters, and fill the unassigned roles.

Shares are planning estimates, not grade allocations. Presenters have lighter technical duties to allow presentation preparation.

| Role | Proposed member | Share | Responsibilities and handoff |
| --- | --- | ---: | --- |
| Integration and Colab assembly | Adrian, proposed | 20% | Recover original inputs and the Part 1 mapping; verify joins; publish the common schema and data-loading instructions; assemble working sections into the final Colab. |
| Data preparation | Unassigned | 20% | Implement cleaning, transformation, and feature selection as separate cumulative steps; document each decision and its validation. |
| Modeling and evaluation | Unassigned | 20% | Freeze chronological splits and match IDs; train the baseline and stage variants; produce the macro-F1 improvement table and model predictions. |
| Direct LLM prediction and verification | Unassigned | 20% | Collect direct predictions, evaluate the same test matches, check missing or invalid predictions, and independently verify final results. |
| Presenter A | Unassigned | 10% | Run dataset-awareness checks; organize evidence supplied by technical owners; prepare and present slides 1–4. |
| Presenter B | Unassigned | 10% | Prepare and present slides 5–8; unify the deck; check figures, links, and delivery materials. |

Idriss and Shenhuan can build on their Part 1 work with matches and valuations. Each technical owner delivers a working, documented section; assembly does not include rewriting unfinished work.

## Shared working agreement

- Agree on the schema, labels, metric, splits, and LLM identities first.
- Every technical owner saves both LLMs' prompts/responses, validation, human decisions, and measured effects.
- Presenters summarize supplied evidence.
- One integration owner maintains the final notebook; concurrent work uses separate branches or modules.
- Report actual results, including unsuccessful suggestions and negative deltas.

## Milestones

Planning time zone: Montreal, `America/Toronto`. The brief's deadline is December 18 at 9:00 a.m.

| Date in 2026 | Milestone |
| --- | --- |
| December 15 | Confirm roles, inputs, metric, LLM versions, and splits. Share usable data, start the baseline, and perform dataset-awareness checks before revealing data. |
| December 16 | Complete preparation stages and validation experiments; collect direct predictions; save all LLM evidence; begin final notebook assembly. |
| December 17 | Freeze decisions, run final comparisons, execute Colab from a clean session, finalize slides, and rehearse. Aim to be submission-ready that evening. |
| December 18, before 9:00 a.m. | Submit the slides PDF on Moodle with the public repository and Colab links. |

## Presentation ownership

At least two members deliver the 10-minute presentation: approximately five minutes each.

| Slide | Content | Owner |
| --- | --- | --- |
| 1 | Topic, prediction task, and datasets | Presenter A |
| 2 | LLM names/versions and dataset-awareness findings | Presenter A |
| 3 | Pipeline stages and human corrections | Presenter A |
| 4 | Baseline and preparation improvement table | Presenter A |
| 5 | Comparison of the two LLMs | Presenter B |
| 6 | Trained pipeline versus direct LLM prediction | Presenter B |
| 7 | Verification process | Presenter B |
| 8 | Lessons learned | Presenter B |

Technical owners supply final numbers and examples. Both presenters rehearse questions about the full pipeline.
