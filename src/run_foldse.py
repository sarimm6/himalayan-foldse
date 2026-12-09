"""Train and evaluate FOLD-SE with the authors' official client (hwd404/foldse_client).

Training runs on the hosted FOLD-SE service (data are obfuscated and encrypted by
the client before upload); prediction and explanation run locally on the returned
rules. Every trained rule set is saved to results/models/<name>.json and reused
on re-runs, so each configuration is sent to the service only once.

Usage:
  python src/run_foldse.py sweep      # 10-fold CV on all data, tail sweep (default tail=0.005)
  python src/run_foldse.py full       # one model on all data (default params) + explanations
  python src/run_foldse.py eras       # per-era models + 10-fold CV within each era
  python src/run_foldse.py ablation   # leakage/bias checks: drop one feature at a time
  python src/run_foldse.py ratio      # sensitivity to the exception ratio (default 0.5)
  python src/run_foldse.py target_no  # learn rules for failure instead of success
  python src/run_foldse.py all
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import pandas as pd
import requests
from foldse_client import Foldse, save_model_to_file

from common import (BOOK_ERAS, CATEGORICAL, DATA_CSV, ERAS, LABEL, NUMERIC, POS_VAL, RESULTS,
                    era_mask, fold_ids, load_frame, load_model, scores, snap_thresholds)

DEFAULT_RATIO, DEFAULT_TAIL = 0.5, 0.005  # FOLD-SE defaults
TAILS = [0.001, 0.0025, 0.005, 0.01, 0.02, 0.05]
RATIOS = [0.2, 0.8]  # 0.5 (default) is covered by the tail sweep
# leakage / bias checks: name -> features removed
ABLATIONS = {
    "no_oxygen_used": ["oxygen_used"],
    "no_commercial_route": ["commercial_route"],
    "no_year": ["year"],
    "strict_preclimb": ["oxygen_used", "hired_staff", "no_hired_staff"],  # drop everything realised during the climb
}
MODELS = RESULTS / "models"
CV_CSV = RESULTS / "foldse_cv.csv"


# ---------------------------------------------------------------- training ---
def load_rows() -> tuple[pd.DataFrame, list[dict]]:
    """Rows parsed by the official client's CSV loader, aligned with the pandas frame."""
    df = load_frame()
    rows = Foldse(CATEGORICAL, NUMERIC, LABEL, POS_VAL).load_data(DATA_CSV)
    assert len(rows) == len(df), "client loader and pandas disagree on row count"
    assert all(r["label"] == (y == POS_VAL) for r, y in zip(rows, df[LABEL])), "label mismatch"
    return df, rows


def fit_or_load(name: str, rows: list[dict], str_attrs: list[str], num_attrs: list[str],
                ratio: float = DEFAULT_RATIO, tail: float = DEFAULT_TAIL, pos_val: str = POS_VAL) -> Foldse:
    path = MODELS / f"{name}.json"
    if path.exists():
        return load_model(path)
    MODELS.mkdir(parents=True, exist_ok=True)
    for attempt in range(4):
        model = Foldse(str_attrs, num_attrs, LABEL, pos_val, timeout=900)
        try:
            t0 = time.time()
            model.fit(rows, ratio=ratio, tail=tail)
            model.training_metrics = dict(model.training_metrics or {}, request_seconds=round(time.time() - t0, 2))
            save_model_to_file(snap_thresholds(model), path)
            print(f"  trained {name}: {model.training_metrics.get('rule_count')} rules, "
                  f"{model.training_metrics.get('predicate_count')} literals, {time.time() - t0:.1f}s", flush=True)
            time.sleep(1)  # be gentle with the shared service
            return load_model(path)
        except (requests.RequestException, ValueError) as exc:
            wait = 30 * (attempt + 1)
            print(f"  {name}: attempt {attempt + 1} failed ({str(exc)[:200]}); retrying in {wait}s", flush=True)
            time.sleep(wait)
    raise RuntimeError(f"FOLD-SE training failed for {name}")


def rule_stats(model: Foldse) -> dict:
    flat = model.flat_rules
    head = tuple(model.rule_head)
    defaults = [r for r in flat if tuple(r[0]) == head]
    return {
        "rule_count": (model.training_metrics or {}).get("rule_count"),
        "predicate_count": (model.training_metrics or {}).get("predicate_count"),
        "flat_rules": len(flat),
        "default_rules": len(defaults),
        "exception_rules": len(flat) - len(defaults),
        "literals_in_bodies": sum(len(r[1]) for r in flat),
        "training_seconds": (model.training_metrics or {}).get("training_seconds"),
    }


# -------------------------------------------------------------- experiments ---
def run_cv(tag: str, df: pd.DataFrame, rows: list[dict], idx: list[int], str_attrs, num_attrs,
           tail: float = DEFAULT_TAIL, ratio: float = DEFAULT_RATIO, target: str = POS_VAL) -> list[dict]:
    """10-fold stratified CV on the subset idx (positions into rows/df).

    target='no' makes FOLD-SE learn rules for failure (head success(X,'no')); predictions are
    flipped back so every score below is still reported for the 'yes' (success) class.
    """
    flip = target != POS_VAL
    sub = df.iloc[idx]
    folds = fold_ids((sub[LABEL] == POS_VAL).to_numpy())
    out = []
    for k in range(folds.max() + 1):
        tr = [idx[i] for i in range(len(idx)) if folds[i] != k]
        te = [idx[i] for i in range(len(idx)) if folds[i] == k]
        name = f"{tag}__tail{tail}__ratio{ratio}__fold{k}"
        train_rows = [rows[i] for i in tr]
        if flip:
            train_rows = [dict(r, label=not r["label"]) for r in train_rows]
        m = fit_or_load(name, train_rows, str_attrs, num_attrs, ratio, tail, pos_val=target)
        predict = (lambda xs: [not p for p in m.predict(xs)]) if flip else m.predict
        y_te = [rows[i]["label"] for i in te]
        y_tr = [rows[i]["label"] for i in tr]
        rec = {"experiment": tag, "tail": tail, "ratio": ratio, "fold": k, "n_train": len(tr), "n_test": len(te)}
        rec.update({f"test_{a}": b for a, b in scores(y_te, predict([rows[i] for i in te])).items()})
        rec.update({f"train_{a}": b for a, b in scores(y_tr, predict([rows[i] for i in tr])).items()
                    if a in ("accuracy", "f1", "macro_f1")})
        rec.update(rule_stats(m))
        out.append(rec)
    return out


def save_cv(records: list[dict]) -> None:
    new = pd.DataFrame(records)
    if CV_CSV.exists():
        old = pd.read_csv(CV_CSV)
        key = ["experiment", "tail", "ratio", "fold"]
        old = old.merge(new[key], on=key, how="left", indicator=True)
        old = old[old["_merge"] == "left_only"].drop(columns="_merge")
        new = pd.concat([old, new], ignore_index=True)
    RESULTS.mkdir(parents=True, exist_ok=True)
    new.sort_values(["experiment", "tail", "ratio", "fold"]).to_csv(CV_CSV, index=False)


def exp_sweep(df, rows):
    idx = list(range(len(rows)))
    for tail in TAILS:
        print(f"[sweep] tail={tail}", flush=True)
        save_cv(run_cv("all", df, rows, idx, CATEGORICAL, NUMERIC, tail=tail))


def exp_full(df, rows):
    print("[full] all data, default params", flush=True)
    fit_or_load("full__all", rows, CATEGORICAL, NUMERIC)


def exp_eras(df, rows):
    for era, (lo, hi) in {**ERAS, **BOOK_ERAS}.items():
        idx = list(df.index[era_mask(df, lo, hi)])
        print(f"[eras] {era}: {len(idx)} expeditions", flush=True)
        fit_or_load(f"full__era_{era}", [rows[i] for i in idx], CATEGORICAL, NUMERIC)
        save_cv(run_cv(f"era_{era}", df, rows, idx, CATEGORICAL, NUMERIC))


def exp_ablation(df, rows):
    idx = list(range(len(rows)))
    for tag, removed in ABLATIONS.items():
        print(f"[ablation] {tag}: without {removed}", flush=True)
        s = [c for c in CATEGORICAL if c not in removed]
        n = [c for c in NUMERIC if c not in removed]
        save_cv(run_cv(tag, df, rows, idx, s, n))
        fit_or_load(f"full__{tag}", rows, s, n)


def exp_ratio(df, rows):
    idx = list(range(len(rows)))
    for ratio in RATIOS:
        print(f"[ratio] ratio={ratio}", flush=True)
        save_cv(run_cv("all", df, rows, idx, CATEGORICAL, NUMERIC, ratio=ratio))


def exp_target_no(df, rows):
    print("[target_no] learn rules for failure", flush=True)
    save_cv(run_cv("target_no", df, rows, list(range(len(rows))), CATEGORICAL, NUMERIC, target="no"))
    fit_or_load("full__target_no", [dict(r, label=not r["label"]) for r in rows], CATEGORICAL, NUMERIC, pos_val="no")


EXPERIMENTS = {"sweep": exp_sweep, "full": exp_full, "eras": exp_eras, "ablation": exp_ablation,
               "ratio": exp_ratio, "target_no": exp_target_no}

if __name__ == "__main__":
    which = sys.argv[1:] or ["all"]
    df, rows = load_rows()
    for w in (list(EXPERIMENTS) if which == ["all"] else which):
        EXPERIMENTS[w](df, rows)
    print("done", flush=True)
