"""
Pre-preparation baseline, then cleaning / transformation / feature selection.
Scores the baseline and the final model on the held-out test set.

The feature set is fixed by data/feature_contract.json: division, home team, away team,
month and eight pre-match historical features. Nothing else enters the model.

Run locally:  python notebooks/baseline_and_improvement.py
Run in Colab: set ROOT to /content/COMP333_Group3_Final_project

Outputs, all under results/:
  improvement_table.csv          the improvement table, one row per preparation stage
  final_test_comparison.csv      baseline and final model on the same test set
  metrics_detail.csv             macro-F1, accuracy and per-class F1 for every stage
  validation_metrics.json        full 2023 metrics and the selection votes
  test_predictions.csv           test predictions of the final model
  test_predictions_baseline.csv  test predictions of the baseline
"""
from pathlib import Path
import json
import pandas as pd
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, classification_report

# ---------- configuration ----------
ROOT = Path(__file__).resolve().parents[1]
# In Colab replace with: ROOT = Path("/content/COMP333_Group3_Final_project")

PREP = ROOT / "results" / "preparation"
OUT = ROOT / "results"
OUT.mkdir(parents=True, exist_ok=True)

ID_COLS = ["Div", "HomeTeam", "AwayTeam", "month"]
ID_NO_DIV = ["HomeTeam", "AwayTeam", "month"]
HIST = [f"{s}_{n}" for s in ["home", "away"]
        for n in ["rest_days", "prior_matches", "points_last5", "goal_difference_last5"]]
LABELS = ["H", "D", "A"]

BASE_COLS = ID_COLS                        # stage 1 and 2
HIST_COLS = ID_COLS + HIST                 # stage 3
DROP_DIV_COLS = ID_NO_DIV + HIST           # stage 4 candidate: stage 3 minus Div


# ---------- 1. load data ----------
def load_all():
    split = pd.read_csv(ROOT / "data" / "split_manifest.csv", index_col=0)["split"]
    target = pd.read_csv(PREP / "targets_SEPARATE.csv", index_col=0)["target"]
    feats = pd.read_csv(PREP / "prematch_features.csv", index_col=0)
    audit = pd.read_csv(PREP / "matches_cleaned_AUDIT_NOT_MODEL_INPUT.csv",
                        index_col="match_id", low_memory=False)
    raw = pd.read_csv(ROOT / "data" / "raw_for_baseline_19765.csv",
                      index_col="match_id")

    print("raw table (before cleaning):", raw.shape)
    print("audit table (after cleaning):", audit.shape)
    print("feature table:", feats.shape)

    # the audit table derives month from the raw dd/mm/yyyy date column
    audit["month"] = pd.to_datetime(audit["Date"], format="%d/%m/%Y", errors="coerce").fillna(
        pd.to_datetime(audit["Date"], format="%d/%m/%y", errors="coerce")).dt.month.astype("string")
    audit["target"] = audit["FTR"]

    # the raw table derives month from the already converted ISO date
    raw["month"] = pd.to_datetime(raw["match_date"], format="%Y-%m-%d",
                                  errors="coerce").dt.month.astype("string")
    raw["target"] = raw["FTR"]

    feats = feats.join(target)

    assert target.index.is_unique and feats.index.is_unique
    assert set(audit.index) == set(target.index) == set(feats.index) == set(split.index)
    assert not {"FTR", "FTHG", "FTAG", "HTR", "target"} & set(feats.drop(columns=["target"]).columns)

    print("2023 label distribution:", target[split == "validation"].value_counts().to_dict())
    return split, target, feats, audit, raw


# ---------- 2. model: shared by every stage, only the input columns change ----------
def make_pipeline(cats, nums):
    steps = [("cat", Pipeline([("impute", SimpleImputer(strategy="constant", fill_value="Unknown")),
                               ("encode", OneHotEncoder(handle_unknown="ignore"))]), cats)]
    if nums:
        steps.append(("num", Pipeline([("impute", SimpleImputer(strategy="median", add_indicator=True)),
                                       ("scale", StandardScaler())]), nums))
    return Pipeline([("prep", ColumnTransformer(steps, remainder="drop")),
                     ("clf", LogisticRegression(max_iter=2000))])


def prepare_xy(df, cols, split):
    """Keep rows with a label and match_ids present in split_manifest, return X, y, split label and column types."""
    n_in = len(df)
    d = df.dropna(subset=["target"])          # rows without a label cannot train, these are the 2 blank records
    n_lab = len(d)
    d = d[d.index.isin(split.index)]
    X = d[cols].copy()
    cats = [c for c in cols if c in ID_COLS]
    nums = [c for c in cols if c not in cats]
    for c in cats:
        X[c] = X[c].astype(object).fillna(np.nan)
    for c in nums:
        X[c] = pd.to_numeric(X[c], errors="coerce").astype(float)
    return X, d["target"], split.loc[X.index], cats, nums, n_in, n_lab


def fit_score(df, cols, split, fit_parts, eval_part, verbose=True):
    X, y, sp, cats, nums, n_in, n_lab = prepare_xy(df, cols, split)
    tr, ev = sp.isin(fit_parts).values, sp.eq(eval_part).values
    pipe = make_pipeline(cats, nums)
    pipe.fit(X[tr], y[tr])
    pred = pipe.predict(X[ev])
    s = f1_score(y[ev], pred, labels=LABELS, average="macro", zero_division=0)
    if verbose:
        print(f"    fit={int(tr.sum()):5d} eval={int(ev.sum()):4d} macro-F1={s:.6f}")
    return {"score": s, "y": y[ev], "pred": pred, "index": X.index[ev],
            "n_fit": int(tr.sum()), "n_eval": int(ev.sum()), "n_in": n_in, "n_labeled": n_lab}


def detail(res):
    """Split one evaluation into per-class metrics, needed by both the csv and the json."""
    rep = classification_report(res["y"], res["pred"], labels=LABELS,
                                output_dict=True, zero_division=0)
    return {
        "macro_f1": round(res["score"], 6),
        "accuracy": round(float((res["y"].values == res["pred"]).mean()), 6),
        "f1_H": round(rep["H"]["f1-score"], 6),
        "f1_D": round(rep["D"]["f1-score"], 6),
        "f1_A": round(rep["A"]["f1-score"], 6),
        "support_H": int(rep["H"]["support"]),
        "support_D": int(rep["D"]["support"]),
        "support_A": int(rep["A"]["support"]),
        "n_fit": res["n_fit"],
        "n_eval": res["n_eval"],
    }


def main():
    split, target, feats, audit, raw = load_all()

    print("\n[stages 1 to 3, 2023 validation]")
    print("  1 baseline (reads 19,765 rows)")
    r_base = fit_score(raw, BASE_COLS, split, ["train"], "validation")
    print("  2 cleaning (reads 19,763 rows)")
    r_clean = fit_score(audit, BASE_COLS, split, ["train"], "validation")
    print("  3 transformation")
    r_trans = fit_score(feats, HIST_COLS, split, ["train"], "validation")

    print("\n[selection evidence, three training folds 2020/2021/2022 only, 2023 never used]")
    season = feats["season_start"]
    folds = []
    for yr in [2020, 2021, 2022]:
        keep = ((season < yr) & split.eq("train")).values
        fold = (season == yr).values
        row = {"season": yr}
        for nm, cols in [("keep_div", HIST_COLS), ("drop_div", DROP_DIV_COLS)]:
            X = feats[cols].copy()
            cats = [c for c in cols if c in ID_COLS]
            nums = [c for c in cols if c not in cats]
            for c in cats:
                X[c] = X[c].astype(object).fillna(np.nan)
            for c in nums:
                X[c] = pd.to_numeric(X[c], errors="coerce").astype(float)
            pipe = make_pipeline(cats, nums)
            pipe.fit(X[keep], feats["target"][keep])
            row[nm] = round(f1_score(feats["target"][fold], pipe.predict(X[fold]),
                                     labels=LABELS, average="macro", zero_division=0), 4)
        folds.append(row)
        print(f"  {yr}  keep Div {row['keep_div']:.4f}   drop Div {row['drop_div']:.4f}")

    # The training folds vote on dropping Div. All three must support it, otherwise stage 4 keeps the column.
    # The same decision drives both the fourth row of the table and the final test model.
    drop_votes = sum(1 for f in folds if f["drop_div"] > f["keep_div"])
    adopt_drop = drop_votes == 3
    selected_cols = DROP_DIV_COLS if adopt_drop else HIST_COLS
    print(f"\n[stage 4, 2023 validation] {drop_votes}/3 training folds support dropping Div -> "
          f"{'adopted' if adopt_drop else 'rejected, Div stays'}")
    r_sel = fit_score(feats, selected_cols, split, ["train"], "validation")

    b0 = r_base["score"]
    table = pd.DataFrame([
        {"stage": "Cleaning",
         "baseline_macro_f1": round(b0, 6), "new_macro_f1": round(r_clean["score"], 6),
         "delta_new_minus_baseline": round(r_clean["score"] - b0, 6)},
        {"stage": "Transformation",
         "baseline_macro_f1": round(b0, 6), "new_macro_f1": round(r_trans["score"], 6),
         "delta_new_minus_baseline": round(r_trans["score"] - b0, 6)},
        {"stage": "Feature selection",
         "baseline_macro_f1": round(b0, 6), "new_macro_f1": round(r_sel["score"], 6),
         "delta_new_minus_baseline": round(r_sel["score"] - b0, 6)},
    ])
    table["status"] = "measured"
    table["notes"] = [
        f"baseline reads {r_base['n_in']:,} raw rows before cleaning, cleaning reads {r_clean['n_in']:,} rows; "
        f"the two extra rows carry no label, so both give the same {r_base['n_fit']:,}-match training split "
        "and the zero delta is structural, not untested.",
        "adds 8 historical features (rest days, matches played, last-5 points, last-5 goal difference). "
        "Measured on 1,752 validation matches.",
        f"dropping Div is supported by {drop_votes}/3 training folds (2020/2021/2022); "
        + ("ADOPTED, so the final model drops Div and the reported value is the dropped-Div score."
           if adopt_drop else
           "REJECTED, so the final model keeps Div and this stage adds nothing over transformation. "
           "The reported value is the kept-Div score, which is why it equals the transformation row."),
    ]
    print("\n[improvement table]")
    print(table.to_string(index=False))
    table.to_csv(OUT / "improvement_table.csv", index=False)
    print("\nwrote results/improvement_table.csv")

    print("\n[test, 3,504 matches]")
    print("  fit on train + validation:")
    t_base = fit_score(raw, BASE_COLS, split, ["train", "validation"], "test")
    t_final = fit_score(feats, selected_cols, split, ["train", "validation"], "test")
    gap = t_final["score"] - t_base["score"]
    print(f"    baseline {t_base['score']:.6f}  final {t_final['score']:.6f}  gap {gap:+.4f}")

    print("  fit on train only (checks whether the gap holds):")
    t_base2 = fit_score(raw, BASE_COLS, split, ["train"], "test")
    t_final2 = fit_score(feats, selected_cols, split, ["train"], "test")
    gap2 = t_final2["score"] - t_base2["score"]
    print(f"    baseline {t_base2['score']:.6f}  final {t_final2['score']:.6f}  gap {gap2:+.4f}")

    # test predictions: one file for the baseline and one for the final model. Storing only the final model
    # would leave the baseline row pointing at the wrong file.
    pd.DataFrame({"match_id": t_base["index"], "prediction": t_base["pred"]}).to_csv(
        OUT / "test_predictions_baseline.csv", index=False)
    pd.DataFrame({"match_id": t_final["index"], "prediction": t_final["pred"]}).to_csv(
        OUT / "test_predictions.csv", index=False)

    # final_test_comparison: fill the baseline_pipeline row and leave the two direct_llm rows untouched
    ftc = pd.read_csv(ROOT / "results" / "final_test_comparison.csv", dtype=str).fillna("")
    model_name = "LogisticRegression + OneHotEncoder + StandardScaler"
    import sklearn
    version = f"scikit-learn {sklearn.__version__}, max_iter=2000"

    def row_for(method, res, pred_file):
        return {"method": method, "model_name": model_name,
                "model_version": version,
                "match_count": str(res["n_eval"]),
                "macro_f1": f"{res['score']:.6f}",
                "predictions_file": pred_file,
                "status": "measured"}

    new_rows = pd.DataFrame([
        row_for("baseline_pipeline", t_base, "results/test_predictions_baseline.csv"),
        row_for("trained_pipeline", t_final, "results/test_predictions.csv"),
    ])
    kept = ftc[~ftc["method"].isin(["baseline_pipeline", "trained_pipeline"])]
    ftc = pd.concat([new_rows, kept], ignore_index=True).fillna("")
    ftc["match_count"] = [str(v) if v == "" else str(int(float(v))) for v in ftc["match_count"]]
    ftc.to_csv(OUT / "final_test_comparison.csv", index=False)
    print("wrote results/final_test_comparison.csv (baseline_pipeline + trained_pipeline)")

    # full validation metrics
    metrics = {
        "metric": "macro_f1 over labels H/D/A",
        "feature_selection_adopted": bool(adopt_drop),
        "feature_selection_votes": f"{drop_votes}/3",
        "final_model_columns": selected_cols,
        "baseline": detail(r_base),
        "cleaning": detail(r_clean),
        "transformation": detail(r_trans),
        "feature_selection": detail(r_sel),
        "select_by_training_folds": folds,
        "test": {
            "fit_train_plus_validation": {
                "baseline": detail(t_base), "final": detail(t_final), "final_minus_baseline": round(gap, 6)},
            "fit_train_only": {
                "baseline": detail(t_base2), "final": detail(t_final2), "final_minus_baseline": round(gap2, 6)},
        },
    }
    (OUT / "validation_metrics.json").write_text(
        json.dumps(metrics, indent=2, ensure_ascii=False), encoding="utf-8")
    print("wrote results/validation_metrics.json")

    # detail table
    rows = []
    for stage, res in [("baseline", r_base), ("cleaning", r_clean),
                       ("transformation", r_trans), ("selection", r_sel)]:
        rows.append({"split": "validation", "model": stage, **detail(res)})
    for name, res in [("baseline", t_base), ("final", t_final),
                      ("baseline_train_only", t_base2), ("final_train_only", t_final2)]:
        rows.append({"split": "test", "model": name, **detail(res)})
    detail_df = pd.DataFrame(rows)
    detail_df.to_csv(OUT / "metrics_detail.csv", index=False)
    print("wrote results/metrics_detail.csv")
    print("\n" + detail_df.to_string(index=False))


if __name__ == "__main__":
    main()
