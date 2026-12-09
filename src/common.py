"""Shared data loading, fold assignment and metrics for all experiments."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold

ROOT = Path(__file__).resolve().parents[1]
DATA_CSV = ROOT / "data" / "himalayan_foldse.csv"
RESULTS = ROOT / "results"

NUMERIC = ["peak_height_m", "year", "team_size", "hired_staff"]
CATEGORICAL = ["season", "region", "host", "nationality", "oxygen_used", "no_hired_staff", "commercial_route"]
FEATURES = NUMERIC + CATEGORICAL
LABEL, POS_VAL = "success", "yes"
SEED = 42
N_FOLDS = 10

# Eras: the proposal's comparison, plus the eras used in The Himalaya by the Numbers.
ERAS = {
    "pre1990": (None, 1989),
    "2010on": (2010, None),
}
BOOK_ERAS = {
    "1950-1969": (1950, 1969),
    "1970-1989": (1970, 1989),
    "1990on": (1990, None),
}


def load_frame(path: Path = DATA_CSV) -> pd.DataFrame:
    """The prepared CSV as strings ('' = missing), numeric columns as float (NaN = missing)."""
    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    for c in NUMERIC:
        df[c] = pd.to_numeric(df[c].replace("", np.nan))
    return df


def snap_thresholds(model, ndigits: int = 6):
    """Undo the official client's de-obfuscation drift on numeric thresholds.

    The client trains on affinely transformed numbers and maps thresholds back with
    round(inverse(v), 12), which leaves errors around 1e-12 (7126 comes back as
    7125.999999999998). FOLD-SE thresholds are observed data values, and every numeric
    feature here is a whole number, so rows sitting exactly on a threshold (e.g. a 7126 m
    peak) would be scored the wrong way. Rounding to 6 decimals restores the learned
    threshold exactly. Returns the model (modified in place)."""
    def fix(item):
        a, op, v = item
        if isinstance(v, float):
            v = round(v, ndigits) + 0.0
        return (a, op, v)
    model.flat_rules = [(head, [fix(i) for i in body], list(ab)) for head, body, ab in model.flat_rules]
    return model


def load_model(path):
    """Load a saved FOLD-SE model with thresholds snapped (see snap_thresholds)."""
    from foldse_client import load_model_from_file
    return snap_thresholds(load_model_from_file(path))


def era_mask(df: pd.DataFrame, lo: int | None, hi: int | None) -> pd.Series:
    m = pd.Series(True, index=df.index)
    if lo is not None:
        m &= df["year"] >= lo
    if hi is not None:
        m &= df["year"] <= hi
    return m


def fold_ids(y: np.ndarray, n_folds: int = N_FOLDS, seed: int = SEED) -> np.ndarray:
    """Stratified fold id (0..n_folds-1) for each row; identical for every model."""
    out = np.empty(len(y), dtype=int)
    for k, (_, test) in enumerate(StratifiedKFold(n_folds, shuffle=True, random_state=seed).split(np.zeros(len(y)), y)):
        out[test] = k
    return out


def scores(y_true, y_pred) -> dict:
    y_true = np.asarray(y_true, dtype=bool)
    y_pred = np.asarray(y_pred, dtype=bool)
    tp = int((y_true & y_pred).sum())
    tn = int((~y_true & ~y_pred).sum())
    fp = int((~y_true & y_pred).sum())
    fn = int((y_true & ~y_pred).sum())
    acc = (tp + tn) / len(y_true)
    prec = tp / (tp + fp) if tp + fp else 0.0
    rec = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
    # the same for the 'no' (failure) class, so class imbalance cannot hide behind F1
    prec_n = tn / (tn + fn) if tn + fn else 0.0
    rec_n = tn / (tn + fp) if tn + fp else 0.0
    f1_n = 2 * prec_n * rec_n / (prec_n + rec_n) if prec_n + rec_n else 0.0
    return {"accuracy": acc, "precision": prec, "recall": rec, "f1": f1,
            "f1_no": f1_n, "macro_f1": (f1 + f1_n) / 2, "balanced_accuracy": (rec + rec_n) / 2,
            "tp": tp, "tn": tn, "fp": fp, "fn": fn}
