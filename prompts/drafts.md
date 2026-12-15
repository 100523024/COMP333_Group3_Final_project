# Draft prompts — not executed logs

Adapt these prompts to the actual schemas and files. Replace bracketed fields before sending. Run each applicable stage with both LLMs and record the real exchanges using [TEMPLATE.md](TEMPLATE.md).

The project predicts `H` (home win), `D` (draw), or `A` (away win) using Football-Data matches and Transfermarkt squad valuations. The main metric is macro-F1.

## 00 — Dataset awareness

Run in a fresh conversation before showing the team's dataset or the withheld answers:

> Our project uses Football-Data football match records and Transfermarkt club squad valuations. Without browsing or accessing uploaded files, describe what you already know about these sources. Distinguish general source familiarity from any claim to know particular records. State uncertainty. Do not claim you have seen our team's integrated dataset.

Optional separate probe, using selected non-test rows:

> Here are a few partial source rows: [partial rows]. Can you complete [withheld fields] from existing knowledge? State uncertainty and distinguish recall from inference. Do not browse. The omitted values will be checked independently after your response is saved.

Record correct and incorrect completions. Neither successful recognition nor failure proves whether the model was trained on particular records.

## 01 — Integration

> Review our existing Part 1 integration using these actual schemas, mapping examples, and validation outputs: [context]. We map team identities between Football-Data and Transfermarkt and join home and away squad values by the appropriate season. Propose checks for unmatched teams, ambiguous identities, club-season uniqueness, join cardinality, duplicate matches, date alignment, and score disagreements. Check whether valuation timestamps make them available before kickoff. Identify assumptions and ask for missing evidence; do not invent counts or silently approve fuzzy matches. Suggest changes without modifying source tables. For each suggestion, explain how the team can validate it and what result would support accepting it.

## 02 — Preparation

### Cleaning

> Review [raw integrated schema, training-data profile, and baseline input definition]. Suggest a small, justified cleaning stage for missing values, types, duplicates, and inconsistent records. Preserve the agreed test match IDs. Do not use test outcomes to choose rules. Explain which decisions can be made from documented source meaning and which parameters must be learned from training only. Specify how to measure the effect by retraining the same classifier and reporting macro-F1 and its delta from the baseline.

### Transformation

> Review [cleaned training-data schema and chosen classifier]. Suggest a small set of transformations or derived features for pre-match outcome prediction. Consider squad-value differences or ratios and scale transformations where justified. Any rolling team statistics must use only earlier matches. Check the timing of the valuations. Identify leakage risks, handling of zero or missing values, and which transformations must be fitted on training only. Keep the classifier, split, and evaluation metric fixed so the transformation effect can be measured.

### Feature selection

> Review [candidate feature definitions and training/validation findings]. Propose a reproducible feature-selection procedure that uses no final test outcomes. Explain how to compare the selected features with the full transformed set using the same classifier and split. Treat post-match information as inadmissible from the start, not as a feature that can be selected to improve performance. Explain what evidence would justify retaining all features or rejecting a proposed reduction.

## 03 — Modeling

> We need a baseline before the preparation steps being evaluated and cumulative comparisons after cleaning, transformation, and feature selection. Review [input schema, timestamp coverage, missing-value profile, and proposed temporal splits]. Recommend a manageable classifier and document any minimum input conversion needed to run it. Keep its settings fixed throughout the preparation comparison. Use macro-F1 consistently for H/D/A. Separate validation-based choices from the final held-out evaluation. Do not fabricate scores or guarantee improvement. Provide a concrete training and evaluation plan the team can reproduce.

## 04 — Testing and verification

> Critique this proposed pipeline and its actual outputs: [code and validation findings]. Propose checks for split overlap, duplicated match identities, join multiplication, unavailable pre-match features, preprocessing fitted on the wrong split, and inconsistent test membership. Verify one valid H/D/A prediction per test match and the calculation of macro-F1 and delta versus baseline. Explain how to rerun the agreed Colab from a clean session and compare its results with the saved outputs. Label proposed checks separately from checks that have actually passed.

## 05 — Direct LLM prediction

Use the same input protocol for both LLMs. Keep actual test outcomes out of the conversation. Record exactly which labeled examples were supplied if the training data must be limited for context size.

> Predict football match outcomes directly from the labeled training examples and pre-match features below. Use H for home win, D for draw, and A for away win. Do not browse, look up historical match results, run code, or train a separate model. The test rows contain no outcome labels. Return CSV with exactly two columns: match_id,prediction. Return one row for every supplied test match, preserve its identifier, and use only H, D, or A. Do not omit uncertain matches.
>
> Feature definitions: [definitions]
>
> Labeled training examples: [training rows]
>
> Test features: [test rows with outcomes and post-match fields removed]

If batching is needed, record batch IDs and the rule used, and cover the entire fixed test set. Save the returned predictions before joining them with the true outcomes for scoring.
