# Actual decisions and validation

Stage: modeling. Two models were used at this stage, GPT-6 Luna and Claude Haiku 5.5, so the record
carries a comparison rather than a single answer: Claude Haiku 5.5 critiqued the GPT-6 Luna answer
instead of answering the same questions again. This covers the modeling stage only; the preparation
stages have one model in the record.

Records:

- `prompts/modeling/gpt-6-luna/01_metric_and_baseline.md`
- `prompts/modeling/claude-haiku-5.5/02_critique_of_gpt6_luna_answer.md`

## Decisions

| Item | Who or evidence | Decision / status |
|---|---|---|
| Headline metric | GPT-6 Luna said keep macro-F1 and it was already the team metric in `feature_contract.json`. Claude Haiku 5.5 said make log loss primary instead, because macro-F1 scores the argmax rule as much as the model. | Kept macro-F1 as the headline, because the contract fixes it and every stage has to be comparable on one number. Log loss is now reported beside it, which is the part of that advice we took. |
| Baseline model | Both said a fixed logistic regression is acceptable provided the procedure is identical across stages. B added that conclusions must be limited to this baseline. | Kept. The limitation sentence is in the report. |
| Accuracy | Both said report it beside macro-F1, not instead of it. | Kept as a secondary line in `results/metrics_detail.csv`. |
| Is the draw F1 a bug | GPT-6 Luna said not necessarily a bug. Claude Haiku 5.5 said the argmax rule is the cause and added that draw precision, 0.239, sits below the 0.264 base rate. | Claude Haiku 5.5 is right, and the check sharpens it: the mean predicted draw probability is 0.243620 and draw wins the argmax on 3.8% of rows. Low F1 comes from the rule plus weak separation of draws, not from a broken feature set. Nothing in the pipeline changed. |
| Class weights or tuned draw thresholds | Claude Haiku 5.5 proposed them as a separate experiment. | Rejected for this submission. Changing the decision rule would move every stage score and destroy the fixed-model comparison. Recorded as a limitation. |
| Log loss | Claude Haiku 5.5 proposed it and said to compare against the training prior. | Computed. Our model 1.011862, prior 1.077246, so the features do add information, but narrowly. Reported as a second number. |
| Draw-only baseline | Claude Haiku 5.5 proposed it to test whether draw F1 can look good by accident. | Computed. Always predicting draw gives draw F1 0.418059, accuracy 0.264269, macro-F1 0.139353. This is now in the report as the reason macro-F1 is paired with accuracy. |
| Always-home baseline | Claude Haiku 5.5 reproduced our figure independently. | Verified by us: 0.430936 accuracy, 0.200771 macro-F1. Claim correct to the digit. |
| Split checked by match date | Claude Haiku 5.5 asked for it. | Done. Train ends 2023-06-04, validation starts 2023-08-11, test starts 2024-08-15. No overlap in either boundary. |
| Team names unseen in training | Claude Haiku 5.5 asked how many validation rows contain one. | 106 rows, 6.05%, covering Heidenheim, Le Havre and Luton. `handle_unknown="ignore"` already covers this. Recorded in the report as a known limitation. |
| Rolling-origin validation | Claude Haiku 5.5 proposed it, then said only if time allows. | Not done. Listed as a limitation. |
| The study GPT-6 Luna cited | GPT-6 Luna cited a paper claiming a logistic model detected no draws. | Not used. Neither model nor we could confirm it, so the claim is absent from the report. |
| Numbers quoted to the models | We told GPT-6 Luna rounded figures that match the transformation stage: macro-F1 about 0.40, accuracy about 0.50, per-class F1 0.62 / 0.06 / 0.52. Claude Haiku 5.5 was given the exact values so it could check them. | No decision depends on a rounded figure. Exact values are in the table below, and the record file says which figures were rounded. |
| Whether either model knew our data | Both asked in a separate conversation with no column names or sample rows. | Neither claimed to recognise the dataset. Neither conversation was blind, see `prompts/modeling/03_dataset_awareness_check.md`. |

## Validation evidence

Everything below was computed by us on the 2023 validation split, 1,752 matches, and not taken
from either model. The fixed pipeline is the one in `notebooks/baseline_and_improvement.py`.

| Quantity | Our model | Always home | Always draw | Always away |
|---|---|---|---|---|
| Predicted H / D / A | 1,066 / 67 / 619 | 1,752 / 0 / 0 | 0 / 1,752 / 0 | 0 / 0 / 1,752 |
| Accuracy | 0.502283 | 0.430936 | 0.264269 | 0.304795 |
| Macro-F1 | 0.399430 | 0.200771 | 0.139353 | 0.155731 |
| F1 home win | 0.622735 | 0.602314 | 0.000000 | 0.000000 |
| F1 draw | 0.060377 | 0.000000 | 0.418059 | 0.000000 |
| F1 away win | 0.515178 | 0.000000 | 0.000000 | 0.467192 |

Per-class detail for our model: home precision 0.531895 and recall 0.750993, draw precision
0.238806 and recall 0.034557, away precision 0.479806 and recall 0.556180. Actual counts are
755 home, 463 draw, 534 away.

| Check | Result |
|---|---|
| Mean predicted draw probability | 0.243620 |
| Share of validation rows where draw is the argmax | 0.038242 |
| Share of validation rows where home is the argmax | 0.608447 |
| Log loss, our model | 1.011862 |
| Log loss, training class prior | 1.077246 |
| Training class prior | home 0.444475, draw 0.249052, away 0.306473 |
| Validation rows with a team unseen in training | 106, which is 6.05% (Heidenheim, Le Havre, Luton) |
| Split boundaries by match date | train 2015-08-07 to 2023-06-04, validation 2023-08-11 to 2024-06-02, test 2024-08-15 to 2026-05-24, no overlap |

Three conclusions follow.

First, the draw result is not a coding defect. The model predicts 67 draws where 463 occurred, and
draw wins the argmax on 3.8% of rows even though the average draw probability, 0.244, is close to
the base rate, 0.264. So the model ranks draws below the other classes almost everywhere. A class
that is almost never the argmax cannot earn a useful F1, and adding features will not change that
while the rule stays the same.

Second, macro-F1 alone would overstate this model. The always-draw baseline reaches draw F1
0.418059 by predicting nothing else, yet its accuracy is 0.264269 and its macro-F1 is 0.139353.
That is why accuracy is reported next to macro-F1 on every stage.

Third, the features do carry information, but not much. Log loss improves from 1.077246 to
1.011862 against the training prior. That is a real improvement and a small one, and it is the accurate way to describe what the
preparation stages bought.

## Where the rest of the record is

The narrative version of what the two models changed is section 7 of
`results/preparation_effects_report.md`. Both dataset-awareness exchanges, in full, are in
`prompts/modeling/03_dataset_awareness_check.md`.
