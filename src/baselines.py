"""Black-box and white-box baselines on exactly the same folds as FOLD-SE.

  * XGBoost       -- accuracy ceiling (one-hot categoricals, missing values native)
  * Decision tree -- classic interpretable baseline (size reported as #leaves)
  * Majority      -- always predicts the most common class of the training fold

Hyper-parameters are tuned by an inner 3-fold CV (F1) inside each outer training fold,
so test folds never influence model selection.

Usage:  python src/baselines.py
"""
from __future__ import annotations

import warnings

import numpy as np
import pandas as pd
from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.tree import DecisionTreeClassifier
from xgboost import XGBClassifier

from common import (BOOK_ERAS, CATEGORICAL, ERAS, LABEL, NUMERIC, POS_VAL, RESULTS, SEED,
                    era_mask, fold_ids, load_frame, scores)

warnings.filterwarnings("ignore", category=UserWarning)

XGB_GRID = {"max_depth": [3, 5, 7], "learning_rate": [0.05, 0.1]}
DT_GRID = {"max_depth": [3, 4, 5, 6, 8, 10, None], "min_samples_leaf": [1, 5, 20, 50]}
from run_foldse import ABLATIONS  # noqa: E402  (same leakage/bias checks as FOLD-SE)


def design_matrix(df: pd.DataFrame, cats: list[str], nums: list[str]) -> pd.DataFrame:
    """One-hot categoricals (missing '' becomes its own column); numeric NaN kept for native handling."""
    X = pd.get_dummies(df[cats].replace("", "MISSING"), prefix_sep="=", dtype=float)
    return pd.concat([df[nums].astype(float), X], axis=1)


def make_models():
    inner = StratifiedKFold(3, shuffle=True, random_state=SEED)
    xgb = GridSearchCV(
        XGBClassifier(n_estimators=300, subsample=0.8, colsample_bytree=0.8, eval_metric="logloss",
                      random_state=SEED, n_jobs=4, tree_method="hist"),
        XGB_GRID, scoring="f1", cv=inner, n_jobs=1)
    dt = GridSearchCV(DecisionTreeClassifier(random_state=SEED), DT_GRID, scoring="f1", cv=inner, n_jobs=4)
    return {"xgboost": xgb, "decision_tree": dt}


def size_of(name: str, fitted) -> dict:
    est = fitted.best_estimator_
    if name == "decision_tree":
        return {"leaves": int(est.get_n_leaves()), "depth": int(est.get_depth()), "best_params": str(fitted.best_params_)}
    booster = est.get_booster()
    leaves = int((booster.trees_to_dataframe()["Feature"] == "Leaf").sum())
    return {"leaves": leaves, "trees": int(est.n_estimators), "best_params": str(fitted.best_params_)}


def run_cv(tag: str, df: pd.DataFrame, cats: list[str], nums: list[str]) -> list[dict]:
    X = design_matrix(df, cats, nums)
    y = (df[LABEL] == POS_VAL).to_numpy()
    folds = fold_ids(y)
    out = []
    for k in range(folds.max() + 1):
        tr, te = folds != k, folds == k
        majority = y[tr].mean() >= 0.5
        rec = {"experiment": tag, "model": "majority", "fold": k}
        rec.update({f"test_{a}": b for a, b in scores(y[te], np.full(te.sum(), majority)).items()})
        out.append(rec)
        for name, model in make_models().items():
            model.fit(X[tr], y[tr])
            rec = {"experiment": tag, "model": name, "fold": k}
            rec.update({f"test_{a}": b for a, b in scores(y[te], model.predict(X[te])).items()})
            rec.update(size_of(name, model))
            out.append(rec)
    print(f"  {tag}: " + ", ".join(
        f"{m}={np.mean([r['test_f1'] for r in out if r['model'] == m]):.3f}" for m in ("majority", "decision_tree", "xgboost")),
        flush=True)
    return out


def transfer(df: pd.DataFrame, src: str, dst: str) -> list[dict]:
    """Train on one whole era, test on another (models tuned with inner CV on the source era)."""
    eras = {**ERAS, **BOOK_ERAS}
    X = design_matrix(df, CATEGORICAL, NUMERIC)
    y = (df[LABEL] == POS_VAL).to_numpy()
    s, d = era_mask(df, *eras[src]).to_numpy(), era_mask(df, *eras[dst]).to_numpy()
    out = []
    for name, model in make_models().items():
        model.fit(X[s], y[s])
        rec = {"experiment": f"transfer_{src}_to_{dst}", "model": name, "fold": -1}
        rec.update({f"test_{a}": b for a, b in scores(y[d], model.predict(X[d])).items()})
        out.append(rec)
    return out


def main() -> None:
    df = load_frame()
    recs = []
    print("[baselines] all data", flush=True)
    recs += run_cv("all", df, CATEGORICAL, NUMERIC)
    for era, (lo, hi) in {**ERAS, **BOOK_ERAS}.items():
        sub = df[era_mask(df, lo, hi)].reset_index(drop=True)
        print(f"[baselines] era {era}: {len(sub)}", flush=True)
        recs += run_cv(f"era_{era}", sub, CATEGORICAL, NUMERIC)
    for tag, removed in ABLATIONS.items():
        print(f"[baselines] {tag}: without {removed}", flush=True)
        recs += run_cv(tag, df, [c for c in CATEGORICAL if c not in removed], [c for c in NUMERIC if c not in removed])
    recs += transfer(df, "pre1990", "2010on") + transfer(df, "2010on", "pre1990")
    RESULTS.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(recs).to_csv(RESULTS / "baselines_cv.csv", index=False)
    print("wrote results/baselines_cv.csv", flush=True)


if __name__ == "__main__":
    main()
