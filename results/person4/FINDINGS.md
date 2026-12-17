# Person 4 findings: direct LLM prediction, dataset memory and second-LLM review

Owner: Trinity Hanna (Person 4). All LLM exchanges on 2026-12-17, each in a new conversation.
LLMs: **ChatGPT-6** (chatgpt.com, Temporary Chat) and **Claude Opus 5.5** (claude.ai, new chat outside any project).
Records: `prompts/04_direct_prediction/<model>/` and `prompts/02_data_preparation/claude-opus-5.5/`.
Code: `notebooks/person4_direct_llm.ipynb` (same code as `.py`). All numbers below are produced by it.

## 1. Setup

- **Test matches:** 200 drawn once (seed 333) from the 3,504 test matches (2024-25 and 2025-26) in
  `data/split_manifest.csv`. Ids in `data/person4_direct_llm_sample_ids.csv`. A sample is needed because
  3,504 rows do not fit in a chat. Actual results in the sample: 87 H / 48 D / 65 A.
- **Same matches, same metric:** every method is scored on the same 200 matches with macro-F1 (H/D/A).
  The trained pipeline's saved predictions (`results/test_predictions.csv`) score 0.392741 on this sample,
  close to its 0.400184 on all 3,504 test matches, so the sample is representative.
- **Two versions sent to each LLM:**
  - **A, full:** the same 12 inputs as the trained model plus 40 labeled examples from the 2023 validation season.
  - **C, names only:** league, date and teams. No statistics. A good score here can only come from memory.
- No test label, odds or model prediction was ever in an LLM input. Answers were saved before scoring
  (`results/person4/direct_predictions/`). All 8 prompts were checked to be identical to the input files.

## 2. Direct prediction results (same 200 test matches)

| Method | Macro-F1 | Accuracy | Draws correct (of 48) |
|---|---|---|---|
| Trained pipeline (team model) | 0.393 | 0.500 | 2 |
| Baseline pipeline | 0.366 | 0.480 | - |
| Bookmaker favourite (reference, uses odds) | 0.374 | 0.505 | 0 |
| Always home | 0.202 | 0.435 | 0 |
| ChatGPT-6, full data (A) | 0.413 | 0.475 | 5 |
| ChatGPT-6, names only (C) | 0.516 | 0.540 | 19 |
| Claude Opus 5.5, full data (A) | 0.746 | 0.760 | 34 |
| Claude Opus 5.5, names only (C) | **0.789** | **0.800** | 35 |

Source: `results/person4/direct_llm_comparison.csv`.

## 3. Did the LLMs already know the data?

| Check | ChatGPT-6 | Claude Opus 5.5 |
|---|---|---|
| Asked "do you recognise this dataset?" before seeing data | No, does not recognise it | No; named football-data.co.uk as a similar public source and its columns FTHG/FTAG/FTR, which are public documentation |
| Memory probe, 2015-16 results (4 real matches) | 4/4 correct, including 2 away wins against the bookmaker favourite (Liverpool-West Ham, Everton-West Brom) | 4/4, same two upsets |
| Memory probe, 2025-26 results | 1/4 | 2/4 |
| Memory probe, exact Bet365 odds (within 0.05) | 0/8 | 0/8 |
| Names only (C) vs bookmaker favourite | 0.516 vs 0.374 macro-F1 | 0.789 vs 0.374 |
| Draws predicted correctly with names only (chance level about 12) | 19 (p = 0.010) | 35 (p < 0.0001) |
| Correct on the 99 matches the bookmaker favourite got wrong | 26 | 68 |
| Names only better than full data? | Yes (0.516 vs 0.413) | Yes (0.789 vs 0.746) |
| Macro-F1 by season, names only: 2024-25 / 2025-26 | 0.509 / 0.524 | 0.879 / 0.684 |

p-values: hypergeometric test, chance that random draw predictions with the same count hit that many real draws.

**Extra check: matches after ChatGPT-6's knowledge cutoff (December 2025).** 44 of the 200 test matches were
played in 2026. Source: `results/person4/direct_llm_before_after_chatgpt_cutoff.csv`.

| Method | Macro-F1, 2024 - Dec 2025 (156 matches) | Macro-F1, Jan - May 2026 (44 matches) |
|---|---|---|
| Trained pipeline | 0.403 | 0.339 |
| Bookmaker favourite | 0.364 | 0.406 |
| ChatGPT-6, full data | 0.407 | 0.409 |
| ChatGPT-6, names only | 0.510 | 0.497 |
| Claude Opus 5.5, full data | 0.830 | 0.413 |
| Claude Opus 5.5, names only | 0.871 | 0.451 |

**Verdict:**

- **Claude Opus 5.5 remembers the real results of matches up to the end of 2025.** With only team names and
  dates it predicts 87% of 2024-2025 results correctly (32 of 37 draws). No honest pre-match forecast can do
  this: the bookmakers, using odds, reach about 50%. For 2026 matches its score falls to a normal level
  (0.451), so its memory of results fades around the end of 2025, even though its training data reaches
  mid-2026. It does not memorize the file itself (0/8 exact odds), so it most likely knows the **results**
  from general training data such as match reports, not from this dataset.
- **ChatGPT-6 shows no clear memory of the test matches.** Its scores are about the same before and after its
  December 2025 cutoff (names only 0.510 vs 0.497), so its names-only advantage more likely comes from
  general knowledge of which teams are strong than from remembered results. It did recall two famous
  2015-16 upsets in the memory probe, so older, well-known results are in its memory. With 44 matches
  after the cutoff, this conclusion is uncertain.
- **Both said they did not recognise the dataset.** That was true, and still misleading for Claude: asking
  is not a test.
- **Consequence:** the test matches end in May 2026. Claude Opus 5.5's training data reaches mid-2026 and
  ChatGPT-6's cutoff is December 2025, so for the LLMs most of these matches are not truly held out.
  Claude's direct scores are memory, not prediction. ChatGPT-6's full-data score (0.413) is close to the
  trained model (0.393); the gap is within the noise of 200 matches. The trained pipeline's 0.400 on all
  3,504 matches remains the only honest out-of-sample result.
- On the 44 matches after both models' memory fades (2026), the LLMs with full data (0.409 and 0.413) score
  like the bookmakers (0.406), slightly above the trained model (0.339). 44 matches is too few to conclude.
- A real comparison would need matches played after both LLMs' knowledge cutoffs, e.g. 2026-27 fixtures
  predicted before kick-off.

## 4. Second LLM at the preparation stages (Claude Opus 5.5 vs GPT-6.2)

Full comparison: `prompts/02_data_preparation/claude-opus-5.5/03_comparison_with_gpt-6.2.md`.
Both models agree on the core pipeline (keep valid rows, explicit date parsing, causal last-5 form,
imputation and encoding fitted on training data only, chronological folds, no in-game statistics).
Claude Opus 5.5 added checks GPT-6.2 did not. Person 4 tested three of them on the data:

| Claude Opus 5.5 claim | Check run by Person 4 | Result |
|---|---|---|
| Each league-season should be a complete double round-robin; only Ligue 1 2019-20 short | Counted rows and distinct home/away pairs per league-season | **Confirmed.** All 55 league-seasons complete; F1 2019-20 has 279 (COVID); F1 has 306 from 2023-24 (18 teams) |
| No team name should appear in two leagues | Checked all team strings | **Confirmed.** 0 collisions |
| `prior_matches` (count since 2015) drifts outside the training range | Compared ranges by split | **Confirmed.** Training max 303; 60.5% of test rows are above it (median 332). `rest_days` reaches 3,009 in test vs 1,191 in training |

GPT-6.2 had approved `prior_matches` and `rest_days` as they are; Claude Opus 5.5's criticism is supported
by the data. The fix (replace `prior_matches`, clip `rest_days`) was **not applied**: the final model was
already frozen and scored, and changing it now would require re-running every stage. Recorded as a limitation.

## 5. Limitations

- 200 of 3,504 test matches; the trained model is reported on the same 200 for a fair comparison.
- One run per model and version; LLM answers can vary between runs.
- The memory probe uses 8 matches only; it supports, but does not by itself prove, the conclusion.
- Claude Opus 5.5 also helped Person 4 prepare these files in a separate conversation; every test was run
  in new conversations with no shared history.

## 6. Lessons learned

1. **Asking an LLM whether it knows the data is not a test.** Both said no; Claude Opus 5.5 still knew 87%
   of the 2024-2025 results. Names-only predictions and a before/after-cutoff split exposed it.
2. **Held-out for the model is not held out for the LLM.** Any match before the LLM's training cutoff may be
   in its memory, so direct-LLM scores on past seasons overstate real forecasting skill.
3. **Two LLMs catch more than one, but claims must be checked on the data.** Claude Opus 5.5 found a real
   feature-drift problem GPT-6.2 approved; we confirmed it with a 3-line check rather than trusting either model.

## 7. Slide text (for Person 6)

**Direct LLM vs trained model (same 200 test matches, macro-F1):** trained model 0.39, bookmaker favourite
0.37, ChatGPT-6 0.41, Claude Opus 5.5 0.75.

**Verification:** with only team names and dates, Claude Opus 5.5 got 87% of 2024-2025 results right
(0.87 macro-F1): it remembers them. On 2026 matches it drops to 0.45, a normal level. ChatGPT-6 scores the
same before and after its December 2025 cutoff, so no clear memory of the test matches. Both said they did
not recognise the dataset. The trained model's 0.400 on 3,504 test matches is the honest result.
