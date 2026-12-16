# Final-project requirement map

Based on the provided `comp333-course-project.pdf`, pages 1–3. This summarizes
the brief; it does not claim that unfinished deliverables have been completed.

| Requirement | Evidence available | Remaining work |
|---|---|---|
| Integration with LLM support | Source downloads, candidate joins and exception tables | Review identities/dates/results and approve the integration |
| Cleaning, transformation and selection | Executed preparation script, notebook copy, profiles and checks | Team review; measured effects against the true raw baseline |
| Modeling and testing | Development classifier, training-fold scores and separate validation metrics | Final model, final test and verification |
| Prompts and responses at each stage | Current preparation exchange, including the user's source correction | Other stages and second LLM |
| Human judgment and validation | Actual source/timing decisions and recorded checks | Team's accepted/rejected decisions and explanations |
| Baseline before preparation; deltas after each preparation step | Explicit unfilled improvement-table template | Run the required baseline and stage comparisons; current ablation is not this table |
| Two different LLMs, names and versions | GPT-6 in Codex, recorded ID gpt-6-astra | Select second model and compare recommendations/results at every stage |
| Direct LLM versus trained pipeline | Template and protocol | Actual predictions on identical held-out matches and macro-F1 comparison |
| Dataset-awareness checks | Current session exposure disclosed | Fresh-model checks and actual evidence for both LLMs |
| Public repository | Code, prompts/responses, source links, working data and results | Final materials as completed |
| Final Colab | Development starter and preparation notebook | Only the final agreed pipeline; execute top-to-bottom; share view access with instructor/TAs |
| Presentation | Eight-slide outline below | slides.pdf, around 10 minutes, at least two presenters |
| Submission | Brief says December 18, 9:00 am | Submit slides.pdf on Moodle with public GitHub and final Colab links |

Main metric: macro-F1 for all three classes. Record this in the team sheet.
Use identical held-out match IDs for the final model and direct-LLM comparison.
Give direct LLMs labeled training examples and test features without test labels;
save predictions before computing any test score. Do not expose model predictions.

## Suggested presentation structure from the brief

1. Topic, target and datasets.
2. Both LLM identities and dataset-awareness findings.
3. Pipeline stages, LLM help and human corrections.
4. Actual baseline/cleaning/transformation/selection improvement table.
5. Two-LLM comparison and its effect.
6. Trained model versus direct LLM predictions.
7. Verification process.
8. Lessons learned; include repository and final Colab links.

The existing working notebooks, starter link and validation metrics must not be
presented as a completed final Colab, final test result or final submission.
