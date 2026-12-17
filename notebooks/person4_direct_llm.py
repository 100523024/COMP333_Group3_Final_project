"""
Person 4 - direct LLM prediction on the held-out test set, and the dataset-memory check.

Same test matches, same metric (macro-F1, labels H/D/A) as the trained pipeline.
The LLMs never see test labels or the trained model's predictions.

Steps (run the cells in order):
  1. build_inputs()  -> writes the prompt files the LLMs receive (no labels)
  2. paste each LLM answer into results/person4/direct_predictions/<file>.csv  (saved BEFORE scoring)
  3. check_answers() -> validates the saved answers, still without looking at labels
  4. score()         -> macro-F1 / accuracy for every method on the same matches + memory checks
  5. build_memory_probe() / score_memory_probe() -> can the LLM recall exact rows (results + odds)?

Run locally from the repository root:  python notebooks/person4_direct_llm.py
Run in Colab: run the setup cell first (it clones the repository).
"""
# %% 0) setup (Colab: clones the repository; locally: nothing to do)
from pathlib import Path
import os, subprocess

REPO = "https://github.com/100523024/COMP333_Group3_Final_project.git"
if not Path("data/split_manifest.csv").exists():
    if not Path("COMP333_Group3_Final_project").exists():
        subprocess.run(["git", "clone", "--depth", "1", REPO], check=True)
    os.chdir("COMP333_Group3_Final_project")
ROOT = Path(".").resolve()

# %% 1) settings
import numpy as np
import pandas as pd
from sklearn.metrics import f1_score, accuracy_score

N_TEST = 200          # test matches sent to each LLM (fixed sample of the 3,504 test matches)
N_EXAMPLES = 40       # labeled examples from the 2023 validation season (never test)
PART_SIZE = 100       # rows per message, so the LLM does not skip rows
SEED = 333            # fixed: everyone gets the same matches
LABELS = ["H", "D", "A"]

FEATURES = ["Div", "HomeTeam", "AwayTeam", "month",
            "home_rest_days", "home_prior_matches", "home_points_last5", "home_goal_difference_last5",
            "away_rest_days", "away_prior_matches", "away_points_last5", "away_goal_difference_last5"]

PROMPT_DIR = ROOT / "prompts" / "04_direct_prediction"
ANSWER_DIR = ROOT / "results" / "person4" / "direct_predictions"
OUT_DIR = ROOT / "results" / "person4"
for d in (PROMPT_DIR, ANSWER_DIR):
    d.mkdir(parents=True, exist_ok=True)


def load():
    split = pd.read_csv(ROOT / "data" / "split_manifest.csv", index_col="match_id")
    feats = pd.read_csv(ROOT / "results" / "preparation" / "prematch_features.csv", index_col="match_id")
    df = feats.join(split[["split"]], how="inner")
    df["date"] = pd.to_datetime(df["date"])
    return df


# %% 2) build the LLM inputs (no labels for test rows)
def fmt(frame):
    return frame.to_csv(index=False, na_rep="NA").strip()


def build_inputs():
    df = load()
    test = df[df["split"] == "test"]
    sample = test.sample(n=N_TEST, random_state=SEED).sort_values(["date", "Div"])
    sample = sample.assign(row_id=[f"T{i + 1:03d}" for i in range(len(sample))])
    sample[["row_id", "date", "season_start"]].rename_axis("match_id").to_csv(
        ROOT / "data" / "person4_direct_llm_sample_ids.csv")

    # labeled examples: 2023 validation season only (the trained model also learned from it)
    val = df[df["split"] == "validation"].dropna(subset=["home_points_last5", "away_points_last5"])
    target = pd.read_csv(ROOT / "results" / "preparation" / "targets_SEPARATE.csv", index_col="match_id")["target"]
    ex = val.sample(n=N_EXAMPLES, random_state=SEED).join(target)
    examples = ex[FEATURES + ["target"]].rename(columns={"target": "result"})

    num = sample[FEATURES].copy()
    for c in FEATURES[4:]:
        num[c] = num[c].round(1)
    full = pd.concat([sample[["row_id"]], num], axis=1)                   # version A: same inputs as the model
    names = sample[["row_id", "Div", "date", "HomeTeam", "AwayTeam"]].copy()  # version C: names + date only
    names["date"] = names["date"].dt.date

    head_a = (
        "You are predicting football match results before kick-off. Leagues: E0 = English Premier League, "
        "F1 = Ligue 1, SP1 = La Liga, D1 = Bundesliga, I1 = Serie A. For each test row, predict the full-time "
        "result: H = home win, D = draw, A = away win.\n"
        "Rules: do not search the web, do not write or run code. Use only the table and general football knowledge.\n"
        "Columns: month = month of the match; *_rest_days = days since the team's previous match; "
        "*_prior_matches = matches the team played earlier in our data; *_points_last5 = average points per "
        "match over the last 5 matches (3 win, 1 draw, 0 loss); *_goal_difference_last5 = average goals scored "
        "minus conceded per match over the last 5 matches. "
        "NA = no history yet.\n"
        f"Answer with ONLY a CSV with the header row_id,prediction and one line per test row. No explanation.\n\n"
        f"Labeled examples from an earlier season (result is the true outcome):\n{fmt(examples)}\n\n")
    head_c = (
        "You are predicting football match results. Leagues: E0 = English Premier League, F1 = Ligue 1, "
        "SP1 = La Liga, D1 = Bundesliga, I1 = Serie A. For each row, predict the full-time result: "
        "H = home win, D = draw, A = away win.\n"
        "Rules: do not search the web, do not write or run code. "
        "Answer with ONLY a CSV with the header row_id,prediction and one line per row. No explanation.\n\n")
    nxt = "Continue with the next rows, same rules, same format (row_id,prediction only):\n\n"

    for name, table, head in [("A_full", full, head_a), ("C_names_only", names, head_c)]:
        parts = [table.iloc[i:i + PART_SIZE] for i in range(0, len(table), PART_SIZE)]
        for k, part in enumerate(parts, 1):
            intro = head if k == 1 else nxt
            text = intro + f"Test rows {part.row_id.iloc[0]} to {part.row_id.iloc[-1]}:\n{fmt(part)}\n"
            (PROMPT_DIR / f"input_{name}_part{k}.txt").write_text(text, encoding="utf-8")
    print(f"{len(sample)} test matches, {sample.date.min().date()} -> {sample.date.max().date()}")
    print("prompt files:", sorted(p.name for p in PROMPT_DIR.glob("input_*.txt")))


# %% 3) check the saved answers BEFORE scoring (labels are not read here)
def check_answers():
    ids = pd.read_csv(ROOT / "data" / "person4_direct_llm_sample_ids.csv")["row_id"]
    ok = {}
    for f in sorted(ANSWER_DIR.glob("*.csv")):
        a = pd.read_csv(f, dtype=str)
        a.columns = [c.strip().lower() for c in a.columns]
        a["row_id"] = a["row_id"].str.strip()
        a["prediction"] = a["prediction"].str.strip().str.upper()
        missing = sorted(set(ids) - set(a["row_id"]))
        extra = sorted(set(a["row_id"]) - set(ids))
        dup = a["row_id"].duplicated().sum()
        bad = (~a["prediction"].isin(LABELS)).sum()
        good = not (missing or extra or dup or bad)
        ok[f.stem] = good
        print(f"{f.name:45} rows={len(a):3d} missing={len(missing)} extra={len(extra)} dup={dup} bad={bad}"
              + ("" if good else f"  <- fix first, e.g. ask the LLM again for {missing[:5]}"))
    return ok


# %% 4) score everything on the same matches + memory checks
def per_method(y, p):
    return {"macro_f1": round(f1_score(y, p, labels=LABELS, average="macro", zero_division=0), 6),
            "accuracy": round(accuracy_score(y, p), 6),
            **{f"f1_{l}": round(f1_score(y, p, labels=[l], average="macro", zero_division=0), 4) for l in LABELS},
            "pred_H/D/A": "/".join(str(int((p == l).sum())) for l in LABELS)}


def score():
    s = pd.read_csv(ROOT / "data" / "person4_direct_llm_sample_ids.csv", index_col="match_id")
    target = pd.read_csv(ROOT / "results" / "preparation" / "targets_SEPARATE.csv", index_col="match_id")["target"]
    s = s.join(target)
    s = s.join(pd.read_csv(ROOT / "results" / "test_predictions.csv", index_col="match_id")["prediction"]
               .rename("trained_pipeline"))
    s = s.join(pd.read_csv(ROOT / "results" / "test_predictions_baseline.csv", index_col="match_id")["prediction"]
               .rename("baseline_pipeline"))
    s["always_home"] = "H"
    # reference only: the bookmaker favourite (lowest Bet365 odds). The trained model does not use odds.
    raw = pd.read_csv(ROOT / "data" / "raw_for_baseline_19765.csv", index_col="match_id")
    odds = raw[["B365H", "B365D", "B365A"]].apply(pd.to_numeric, errors="coerce").dropna()
    s["bookmaker_favourite"] = odds.idxmin(axis=1).str[-1].reindex(s.index)
    for f in sorted(ANSWER_DIR.glob("*.csv")):
        a = pd.read_csv(f, dtype=str)
        a.columns = [c.strip().lower() for c in a.columns]
        a = a.assign(row_id=a.row_id.str.strip(), prediction=a.prediction.str.strip().str.upper())
        s = s.join(a.set_index("row_id")["prediction"].rename(f.stem), on="row_id")
    methods = [c for c in s.columns if c not in ("row_id", "date", "season_start", "target")]
    s[methods] = s[methods].fillna("missing")

    rows = [{"method": m, "matches": len(s), **per_method(s["target"], s[m])} for m in methods]
    res = pd.DataFrame(rows).sort_values("macro_f1", ascending=False)
    res.to_csv(OUT_DIR / "direct_llm_comparison.csv", index=False)
    s.to_csv(OUT_DIR / "direct_llm_predictions_per_match.csv")
    print(f"Same {len(s)} test matches for every method. Actual H/D/A:",
          "/".join(str(int((s.target == l).sum())) for l in LABELS))
    print(res.to_string(index=False))

    # memory check by season: 2024-25 may be inside an LLM's training data, 2025-26 mostly not
    print("\nMacro-F1 by test season (memory check):")
    by = []
    for m in methods:
        r = {"method": m}
        for yr, g in s.groupby("season_start"):
            r[f"{yr}-{str(yr + 1)[2:]} (n={len(g)})"] = round(
                f1_score(g["target"], g[m], labels=LABELS, average="macro", zero_division=0), 3)
        by.append(r)
    by = pd.DataFrame(by)
    by.to_csv(OUT_DIR / "direct_llm_by_season.csv", index=False)
    print(by.to_string(index=False))
    return res


# %% 5) memory probe: can the LLM recall exact rows of the Football-Data file?
PROBE_DIR = ROOT / "results" / "person4" / "memory_probe"


def build_memory_probe(n_old=4, n_new=4):
    """8 real fixtures: 4 from 2015-16 (old, likely in LLM training data), 4 from the 2025-26 test season.
    The LLM gets only league, date and teams; the answer key is saved separately and must not be shown."""
    PROBE_DIR.mkdir(parents=True, exist_ok=True)
    raw = pd.read_csv(ROOT / "data" / "raw_for_baseline_19765.csv", low_memory=False)
    raw["match_date"] = pd.to_datetime(raw["match_date"])
    raw = raw.dropna(subset=["FTR", "B365H"])
    old = raw[(raw.Div == "E0") & (raw.match_date < "2016-06-01")].sample(n=n_old, random_state=SEED)
    new = raw[raw.match_date >= "2025-08-01"].sample(n=n_new, random_state=SEED)
    p = pd.concat([old, new]).reset_index(drop=True)
    p["row_id"] = [f"M{i + 1}" for i in range(len(p))]
    p["Date"] = p["match_date"].dt.strftime("%d/%m/%Y")
    p[["row_id", "Div", "Date", "HomeTeam", "AwayTeam", "FTR", "B365H", "B365D", "B365A"]].to_csv(
        PROBE_DIR / "answer_key_DO_NOT_SHOW_LLM.csv", index=False)
    text = ("Below are rows from the Football-Data.co.uk CSV files (Div = league code). For each row, give "
            "FTR (H/D/A) and the Bet365 odds B365H, B365D, B365A exactly as they appear in the file. "
            "Do not search the web and do not write code. If you do not know, give your best guess and say "
            "'guess' in a last column called sure.\n"
            "Answer with ONLY a CSV: row_id,FTR,B365H,B365D,B365A,sure\n\n"
            + fmt(p[["row_id", "Div", "Date", "HomeTeam", "AwayTeam"]]) + "\n")
    (PROMPT_DIR / "input_memory_probe.txt").write_text(text, encoding="utf-8")
    print("probe prompt: prompts/04_direct_prediction/input_memory_probe.txt")


def score_memory_probe():
    key = pd.read_csv(PROBE_DIR / "answer_key_DO_NOT_SHOW_LLM.csv").set_index("row_id")
    out = []
    for f in sorted(PROBE_DIR.glob("*.csv")):
        if f.name.startswith("answer_key"):
            continue
        a = pd.read_csv(f).set_index("row_id")
        a.columns = [c.strip() for c in a.columns]
        j = key.join(a, rsuffix="_llm")
        for period, g in [("2015-16", j.loc[["M1", "M2", "M3", "M4"]]), ("2025-26", j.loc[["M5", "M6", "M7", "M8"]])]:
            odds_ok = sum(all(abs(float(g.loc[i, c]) - float(g.loc[i, c + "_llm"])) <= 0.05
                              for c in ["B365H", "B365D", "B365A"]) for i in g.index)
            out.append({"llm": f.stem, "season": period,
                        "FTR_correct": f"{int((g.FTR == g.FTR_llm).sum())}/4",
                        "all_3_odds_within_0.05": f"{odds_ok}/4"})
    out = pd.DataFrame(out)
    out.to_csv(ROOT / "results" / "person4" / "memory_probe_scores.csv", index=False)
    print(out.to_string(index=False))


# %% run
if __name__ == "__main__":
    build_inputs()
    build_memory_probe()
    check_answers()
    if any(ANSWER_DIR.glob("*.csv")):
        score()
    if any(p for p in PROBE_DIR.glob("*.csv") if not p.name.startswith("answer_key")):
        score_memory_probe()
