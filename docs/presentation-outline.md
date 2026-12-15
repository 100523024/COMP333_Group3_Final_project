# Presentation outline

**Status: DRAFT TEMPLATE / results pending.** This editable source accompanies the eight-page `slides.pdf`. It specifies the presentation structure and fields to complete. It contains no measured results or completed LLM experiments. Update the outline and rebuild or replace the PDF with the final presentation after verification.

The assignment asks for a ten-minute presentation by at least two team members. Suggested ownership: Presenter A covers slides 1-4 and Presenter B covers slides 5-8, with approximately five minutes each.

## 1. Football match prediction

- Subtitle: An LLM-assisted data science pipeline.
- Research question: How do validated preparation steps change macro-F1, and how does the trained pipeline compare with direct LLM predictions?
- Task: `H` = home win, `D` = draw, `A` = away win.
- Data: Football-Data matches and Transfermarkt squad valuations.
- Known team members: Adrian, Idriss and Shenhuan. Add the remaining three names.
- Pending: exact dataset scope, full team and shared Colab link.

**Presenter notes:** Introduce the prediction task and the two data sources. Add the verified competition and season coverage. Explain that predictors must be available before kickoff. Do not claim a result before the experiments are complete.

**Source:** Supplied COMP333 Final Project Requirements, pages 1-3, and the proposed team plan.

## 2. Two LLMs and dataset awareness

| Item | LLM A | LLM B |
| --- | --- | --- |
| Actual name and version | Pending | Pending |
| Source familiarity | Pending | Pending |
| Row-completion evidence | Pending | Pending |

Planned check: use fresh conversations and comparable questions. Save responses before checking them against withheld non-test records.

**Presenter notes:** Explain which information the models saw and which answers the team withheld. Describe observations cautiously. Recognizing a source does not establish row-level memorization, and a failed completion does not prove absence of training exposure.

**Source:** Assignment sections 2 and 4, page 2. Populate findings from actual records in `prompts/00_dataset_awareness/` and `results/dataset_awareness.csv`.

## 3. Pipeline stages and human judgment

| Stage | Planned review focus | Actual decision |
| --- | --- | --- |
| Integration | Team mapping and season joins | Pending |
| Preparation | Cleaning, transformations and selection | Pending |
| Modeling | Classifier and training setup | Pending |
| Testing | Evaluation and leakage checks | Pending |

**Presenter notes:** Select one concrete example that connects an LLM proposal to a human check, correction and measured effect. Cite exact interaction records. The planned focus areas are not claims that either model has already produced those suggestions.

**Source:** Assignment section 1, page 1, and section 2, page 2. Add links to actual records in `prompts/` and the corresponding code.

## 4. Preparation effects on macro-F1

| Version | Baseline F1 | New F1 | Delta |
| --- | --- | --- | --- |
| Baseline | Pending | Pending | Reference |
| Cleaning | Pending | Pending | Pending |
| + Transformation | Pending | Pending | Pending |
| + Feature selection | Pending | Pending | Pending |

Delta = new score - baseline score. Use a fixed classifier and the same held-out match IDs across final comparisons. The baseline must precede the preparation being measured. Report actual results, including negative deltas.

**Presenter notes:** Explain the source state used for the baseline. Distinguish minimum technical conversions from the preparation being evaluated. Clarify that the steps are cumulative and that each delta is relative to the baseline.

**Source:** Assignment baseline and improvement requirements, pages 1-2. Populate from `results/improvement_table.csv` after verification.

## 5. Comparison of the two LLMs

| Item | LLM A | LLM B |
| --- | --- | --- |
| Useful suggestion | Pending | Pending |
| Rejected suggestion | Pending | Pending |
| Verification evidence | Pending | Pending |

- Disagreement resolved: Pending.
- Change after cross-critique and its measured effect: Pending.

**Presenter notes:** Explain whether using both models improved the work, with a concrete record. A model's critique is a proposal that still needs independent checks. Avoid naming a winner without a stated comparison and evidence.

**Source:** Assignment section 2, page 2. Populate from `results/llm_comparison.csv` and linked interaction records.

## 6. Trained pipeline versus direct prediction

| Predictor | Macro-F1 | Test matches |
| --- | --- | --- |
| Baseline classifier | Pending | Pending |
| Final trained pipeline | Pending | Pending |
| Direct LLM A | Pending | Pending |
| Direct LLM B (proposed scope) | Pending | Pending |

Provide labeled training examples and withhold test outcomes until scoring. Use the same held-out match IDs for every predictor. Record any training-context sampling and batching. Include only predictors actually evaluated in the completed slides.

**Presenter notes:** Explain the observed difference after scoring, without assuming the trained model must win. Give the exact test size and clarify how predictions were aligned by match ID.

**Source:** Assignment section 3, page 2, and Colab requirements, page 3. Populate from `results/direct_llm_comparison.csv` and saved prediction files.

## 7. Verification process

| Check | Evidence to retain | Status |
| --- | --- | --- |
| Data and joins | Counts, duplicates and unmatched teams | Pending |
| Timing and leakage | Split IDs and feature availability | Pending |
| Prediction alignment | One valid label for every test ID | Pending |
| Reproducibility | Clean Colab run and recalculated F1 | Pending |

**Presenter notes:** Replace pending statuses with actual outcomes. Explain how another teammate checked the final scores. Confirm that learned transformations used training data only and that valuations were available before the corresponding matches.

**Source:** Assignment section 4, page 2, and Colab requirements, page 3. Add links to the team's actual verification evidence.

## 8. Lessons learned and project links

- Where LLM advice helped: Pending.
- Where human judgment changed the result: Pending.
- Remaining limitations: Pending.

**GitHub:** https://github.com/100523024/comp333

**Colab:** Pending creation and sharing.

**Presenter notes:** End with supported lessons about working with LLMs. Add the real Colab link after granting the instructor and TAs view access. Replace the draft PDF with the completed deck before the Moodle submission deadline in the assignment.

**Source:** Assignment deliverables, page 2, and presentation layout, page 3. Add links to the supporting experiments for each lesson.

## Final replacement checklist

- Fill actual model names and versions, all six team names and source coverage.
- Replace every pending score, observation and verification status with actual evidence.
- Add the shared Colab link and check both project links in the final PDF.
- Remove draft labels only when the presentation reflects completed work.
- Keep the final PDF at repository root as `slides.pdf`.
