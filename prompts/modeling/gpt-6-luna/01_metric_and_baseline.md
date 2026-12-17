# Public prompt and response record

Stage: modeling.
Question asked: whether macro-F1 is the right headline metric, whether logistic regression is a
fair fixed baseline, and whether a draw F1 around 0.06 indicates a bug.

Service: DuckDuckGo AI Chat.
Model shown by the service: **GPT-6 Luna**.

The service does not display a clock, so these records carry the date only.

## User — 2026-12-17

Hi. Our group project is about predicting soccer match results, home win / draw / away win, for the top 5 european leagues. 2015-16 to 2025-26, about 19.7k matches. I am doing the modeling part now.

We split by season, so no match from one season can appear in two places:
- train: 2015 to 2022, 14507 matches
- validation: 2023, 1752 matches
- test: 2024-25, 3504 matches. I do not touch this one until the end.

In 2023 the real results are 755 home win, 463 draw, 534 away win.

The features are the two team names, the division, the month, and 8 prematch numbers (4 for each team): rest days, matches played, points from last 5, goal difference from last 5. All of them only look at matches before that one.

For the modeling I keep one pipeline for every experiment, so the comparison between stages is fair: one hot for the text columns, median fill plus a missing indicator, standard scale, logistic regression with max_iter 2000. I do not tune anything per experiment.

Right now on 2023 I get macro F1 about 0.40 and accuracy about 0.50. Per class F1 is home 0.62, draw 0.06, away 0.52.

Can you look at this and answer me 3 things.

1. Is macro F1 the right number to report, or should I use accuracy or weighted F1? I need to pick one and justify it.
2. Is logistic regression ok as the fixed baseline, or will the stage comparison be meaningless because the model is too weak?
3. The draw F1 is 0.06 but draw is 26% of the matches. Is this normal for this kind of data, or did I do something wrong?

Please answer in these sections:
- What you see in my setup
- Your recommendation
- Code or checks
- How I can validate the result
- Risks or limitations

## Assistant — 2026-12-17

### What you see in my setup

Your season-based split is a sensible way to test forward-in-time performance, and keeping the final season untouched is good practice. The supplied 2023 class counts add up to 1,752, as stated. Your reported class F1 scores average to about 0.40, so they are consistent with the macro F1 you report.

The draw result is poor, but not inherently suspicious. Soccer outcome models can have difficulty identifying draws; one published soccer study, for example, found its logistic model detected no draws in its evaluated setting. That doesn't establish what your score "should" be, but it shows that a weak draw score is plausible. <citation src="1"></citation>

One important detail to check: the labels "2023" and "2024–25" are ambiguous without knowing whether they mean calendar years or seasons. State the exact season/date ranges in your report, and verify the split using match dates.

### Your recommendation

Use **macro F1 as the primary metric** if your project values performance across all three outcomes and wants the draw class to count equally. It makes the low draw performance visible instead of letting the more frequent home and away outcomes dominate. Report **accuracy as a secondary metric** because it is easy to interpret, but it can hide poor performance on a class. Weighted F1 is also reasonable as a supplementary measure, though it weights classes by their frequency and therefore gives draws less influence.

Your logistic regression is a defensible **fixed baseline**. If every stage uses the same modeling procedure and only the feature set changes, those comparisons can still be informative: they measure feature additions' value *for that baseline*. They do not show that the features are equally useful for every model, or that logistic regression is the best achievable model. Make that scope clear.

With 755 home wins out of 1,752 matches, a classifier that always predicts home win would score about **0.43 accuracy**. Your 0.50 accuracy is above that simple reference, but compare against stronger simple baselines too—such as training-set class frequencies or a model using only division and team identity. Your 0.06 draw F1 is a reason to inspect draw precision, recall, and predictions, not by itself evidence of a bug.

### Code or checks

```python
from sklearn.metrics import (
    accuracy_score, classification_report, confusion_matrix,
    f1_score, log_loss
)

labels = ["H", "D", "A"]  # use the exact label order in your data
pred = pipeline.predict(X_val)

print("Accuracy:", accuracy_score(y_val, pred))
print("Macro F1:", f1_score(y_val, pred, labels=labels, average="macro"))
print("Weighted F1:", f1_score(y_val, pred, labels=labels, average="weighted"))
print(classification_report(y_val, pred, labels=labels, zero_division=0))
print(confusion_matrix(y_val, pred, labels=labels))
```

Check these points:

- Confirm `pipeline.fit(...)` is called on **training data only**. Imputation, scaling, and category encoding should all be fitted inside the pipeline, not on train plus validation.
- Ensure one-hot encoding handles teams not seen in training, for example with `handle_unknown="ignore"`.
- Confirm each rolling feature uses only matches that had **finished before the prediction cutoff**. Matches on the same date can be a subtle source of leakage if their results enter one another's features. For a realistic prediction setting, define whether features are available before kickoff and build them accordingly.
- Inspect the validation predictions: how often does the model predict draws, and what are draw precision and recall? If it rarely or never predicts draws, that explains the low F1.
- Compare against a majority-class baseline and a training-class-prior baseline. Keep the same validation set and label order.
- If you report probability quality, calculate log loss (and optionally multiclass Brier score) from `predict_proba`; F1 and accuracy assess hard class predictions, not probability calibration.

### How I can validate the result

Use the 2023 validation season to make modeling choices, then freeze the pipeline and all decisions before evaluating the untouched 2024–25 test set once. For a more stable picture, you can also run **rolling-origin validation** across earlier seasons: train on seasons before a given season, validate on the next season, and summarize scores across those folds. Keep the final test season out of that process.

For stage comparisons, hold the split, labels, preprocessing, model settings, and metric definitions constant. Report the per-class precision, recall, and F1 alongside macro F1 and accuracy. If you try options such as class weights or probability thresholds, treat those as separate experiments selected on validation data—not as part of an allegedly unchanged baseline.

### Risks or limitations

Your 2023 validation scores come from one season, so they may reflect that season's unusual teams, form, or class mix. Team names and recent-form features may also behave differently as teams change or newly promoted teams appear. A strong season split helps reduce leakage, but it does not guarantee that every feature was available at the prediction time; kickoff ordering and feature construction still matter.

Finally, macro F1 depends on the chosen hard-prediction rule, usually selecting the class with the largest predicted probability. A low draw F1 can result from that rule even when probabilities contain some useful information. Report the metric, class-level results, and baseline comparisons together so the headline number is not misleading.

---

## Note on how this text was captured

The prompt above is the exact text sent.

The answer came with one inline citation, shown on the page as a numbered marker for
`arXiv:1705.00885` ("Quantifying the relation between performance and success in soccer"). It is
kept as `<citation src="1"></citation>`. We could not confirm the study's claim that a logistic
model detects no draws, so the claim is not used in the report.

The figures in the prompt are rounded to two decimals, read off the transformation stage of
`results/metrics_detail.csv`. The exact validation values are macro-F1 0.399430, accuracy 0.502283,
and per-class F1 0.622735 / 0.060377 / 0.515178. Every number in the report and in
`prompts/modeling/decisions_and_validation.md` is recomputed from the files.

One line in the prompt says the test set is not touched until the end. The script had already written
test predictions when the question was sent, so that line describes the plan rather than the state of
the files, and the prompt is left exactly as sent. No modelling choice came from those scores. The only
selection evidence used is the three training folds, and the test set enters this report once, as a
final measurement.
