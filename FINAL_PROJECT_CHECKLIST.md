# Final-project requirement map

Based on the provided `comp333-course-project.pdf`, pages 1–3. This summarizes
the brief and documents the completed deliverables, supporting evidence and
final project requirements.

| Requirement | Evidence available | Remaining work |
|---|---|---|
| Integration with LLM support | Source downloads, candidate joins, exception tables and documented integration decisions. Transfermarkt excluded due to unreliable team identity mappings. | None |
| Cleaning, transformation and selection | Executed preparation scripts, notebooks, data profiles, verification checks and measured effects against the original baseline. | None |
| Modeling and testing | Baseline and final classifiers, training-fold scores, validation metrics and final held-out test results. | None |
| Prompts and responses at each stage | Recorded prompts, LLM responses, recommendations and technical decisions organized by stage and model. | None |
| Human judgment and validation | Documented source decisions, accepted and rejected recommendations, causal leakage checks and automated verification tests. | None |
| Baseline before preparation; deltas after each preparation step | Completed improvement table containing baseline, cleaning, transformation and feature selection results. | None |
| Two different LLMs, names and versions | GPT and Claude model families, recorded model identifiers and completed stage-by-stage comparison. | None |
| Direct LLM versus trained pipeline | Saved predictions on an identical sample of 200 held-out matches, with macro-F1 and accuracy comparisons. | None |
| Dataset-awareness checks | Fresh-model checks, historical outcome awareness investigation and documented findings for both LLMs. | None |
| Public repository | Code, prompts/responses, source links, prepared datasets, evaluation results and final integrated notebook. | None |
| Final Colab | Final integrated pipeline containing data preparation, modeling, improvement table, test evaluation and direct LLM comparisons. Colab sharing completed. | None |
| Presentation | Final presentation completed following the project requirements. | None |
| Submission | Final submission completed, including the required GitHub and Colab links. | None |

Main metric: macro-F1 for all three classes. The baseline and final trained
pipelines are evaluated on the same 3,504 held-out test matches.
The trained pipelines and direct LLM predictions are compared using identical
match IDs from a fixed sample of 200 test matches.

Direct LLMs receive labeled training examples and test features without test
labels. Predictions are saved before computing test scores. Trained-model
predictions are not exposed to the direct LLMs.

## Suggested presentation structure from the brief

1. Topic, target and datasets.
2. Both LLM identities and dataset-awareness findings.
3. Pipeline stages, LLM help and human corrections.
4. Actual baseline/cleaning/transformation/selection improvement table.
5. Two-LLM comparison and its effect.
6. Trained model versus direct LLM predictions.
7. Verification process.
8. Lessons learned; include repository and final Colab links.

The final integrated notebook, evaluation results and supporting documentation
are available in the public repository. The final presentation, Colab sharing
and submission have been completed.
