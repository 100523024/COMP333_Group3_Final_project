# Person 4: second-LLM comparison, direct LLM prediction and verification

LLMs used by Person 4: **ChatGPT-6** (OpenAI, chatgpt.com) and **Claude Opus 5.5** (Anthropic, claude.ai).
Record the exact model name shown by each service and the date of every exchange.

**Order matters.** A model cannot be asked "do you know this dataset?" after it has seen the data.
Every step below uses a **new conversation**. ChatGPT: use a Temporary Chat (memory off).
Claude: start a new chat outside any project, with "search and reference past chats" off.

## Step 1. Dataset-awareness check (before showing any data)

Send this text, word for word (the same text the team used for GPT-6 Luna and Claude Haiku 5.5,
see `prompts/modeling/03_dataset_awareness_check.md`), to each model in a new conversation:

> Before I show you anything, I want to check whether you already know the dataset I am using. It is a
> football match dataset covering five European leagues, seasons 2015-16 to 2025-26, with match results
> and pre-match team statistics. Do you recognise this specific dataset? If you do, describe something
> specific about it, such as a column name, the number of rows, or an unusual season. If you do not
> recognise it, say plainly that you do not.

Save: `prompts/04_direct_prediction/<model>/01_awareness_check.md` (question + full answer).

## Step 2. Memory probe: can the model recall exact rows?

New conversation per model. Send the text of `input_memory_probe.txt` (8 real fixtures: 4 from 2015-16,
4 from the 2025-26 test season, only league/date/teams). The true results and Bet365 odds are in
`results/person4/memory_probe/answer_key_DO_NOT_SHOW_LLM.csv`; never paste them into a chat.

Save the answer as `results/person4/memory_probe/<model>.csv` and the exchange as
`prompts/04_direct_prediction/<model>/02_memory_probe.md`.

Reading it: getting the result right is easy by chance (about 1 in 2). Getting **all three odds
within 0.05** for several rows is not: that means the model memorized the file.

## Step 3. Direct prediction on held-out test matches

200 matches are drawn once (seed 333) from the 3,504 test matches in `data/split_manifest.csv`.
Their ids are in `data/person4_direct_llm_sample_ids.csv`. The trained pipeline's saved predictions
(`results/test_predictions.csv`) are scored on exactly the same 200 matches, with the same metric.

| Version | File | What the model sees | Why |
|---|---|---|---|
| A, full | `input_A_full_part1.txt`, `part2` | The same 12 inputs as the trained model (feature contract) and 40 labeled examples from the 2023 validation season | Fair LLM-versus-model comparison |
| C, names only | `input_C_names_only_part1.txt`, `part2` | League, date and teams only. No statistics | Memory test: without data, a good score can only come from remembering results |

For each model and version: new conversation, send part 1, then part 2 in the same conversation.
If rows are missing, ask only for those rows. Neither version contains a test label or a model prediction.

Save each answer **before scoring** as `results/person4/direct_predictions/<model>_<version>.csv`, e.g.
`chatgpt-6_A_full.csv`, with the header `row_id,prediction`. Save the exchanges as
`prompts/04_direct_prediction/<model>/03_direct_<version>.md`.

Then run `notebooks/person4_direct_llm.ipynb` (`check_answers()`, `score()`, `score_memory_probe()`).
Outputs: `results/person4/direct_llm_comparison.csv`, `direct_llm_by_season.csv`,
`direct_llm_predictions_per_match.csv`, `memory_probe_scores.csv`.

## Step 4. Second LLM at each preparation stage

The preparation stages have only GPT-6 records (`prompts/02_data_preparation/gpt-6.2/`).
In a new Claude Opus 5.5 conversation, attach `notebooks/data_preparation.py`,
`results/preparation/PREPARATION_PLAN.md`, `results/preparation/checks.json` and
`data/feature_contract.json`, and send the prompt in `prompts/02_data_preparation/second_llm_prompt_TO_RUN.md`,
with this sentence added at the start so the integration stage is covered too:

> Also review the integration: how the 55 Football-Data files were combined, how team names and dates were
> checked, and whether each row is one real match.

Save as `prompts/02_data_preparation/claude-opus-5.5/01_prompt.md` and `02_response.md`.
Compare it with `prompts/02_data_preparation/gpt-6.2/02_response.md` stage by stage and fill the
`llm_b_*`, `human_decision` and `measured_effect` columns of `results/llm_stage_comparison.csv`.

## Step 5. Record the findings

- `results/final_test_comparison.csv`: fill the `direct_llm_a` / `direct_llm_b` rows (version A scores,
  `match_count` 200, note that the trained pipeline scores X on the same 200 matches).
- `results/person4/FINDINGS.md`: awareness answers, memory-probe scores, A vs C, by-season scores,
  and the verdict for each model.

Limitations to state: 200 of 3,504 test matches (chat length), so the trained pipeline is also reported
on the same 200; one run per model, no repeated sampling; model output can vary between runs.
