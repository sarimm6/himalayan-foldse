"""Turn the saved FOLD-SE rule sets and CV records into the tables used in the report.

Reads   results/foldse_cv.csv, results/baselines_cv.csv, results/models/*.json
Writes  results/tables/*.csv, results/rules/*.lp, results/explanations.md, results/summary.json

Usage:  python src/analyze.py
"""
from __future__ import annotations

import ast
import json
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
from dbfread import DBF
from foldse_client.remote import _justify_one, _rebut_one
from xgboost import XGBClassifier

from baselines import design_matrix
from common import (load_model, BOOK_ERAS, CATEGORICAL, ERAS, FEATURES, LABEL, NUMERIC, POS_VAL, RESULTS, ROOT, SEED,
                    era_mask, fold_ids, load_frame, scores)
from run_foldse import ABLATIONS, DEFAULT_RATIO, DEFAULT_TAIL, MODELS, load_rows

TABLES, RULES = RESULTS / "tables", RESULTS / "rules"
PERM_REPEATS = 5


def model(name: str):
    return load_model(MODELS / f"{name}.json")


def fold_model(tag: str, k: int, tail: float = DEFAULT_TAIL):
    return model(f"{tag}__tail{tail}__ratio{DEFAULT_RATIO}__fold{k}")


def agg(df: pd.DataFrame, by: list[str], cols: list[str]) -> pd.DataFrame:
    g = df.groupby(by)[cols]
    out = g.mean().add_suffix("_mean").join(g.std().add_suffix("_sd"))
    out["folds"] = g.size()
    return out.reset_index()


# ------------------------------------------------------------ rule helpers ---
def default_rule_indices(m) -> list[int]:
    head = tuple(m.rule_head)
    return [i for i, r in enumerate(m.flat_rules) if tuple(r[0]) == head]


def first_firing_rule(m, x) -> int:
    return _justify_one(m.flat_rules, x, [], tuple(m.rule_head))


def exception_holds(m, ab_head, x) -> bool:
    return _justify_one(m.flat_rules, x, [], tuple(ab_head)) >= 0


def body_holds(m, i, x) -> bool:
    from foldse_client.remote import _eval_item
    return all(_eval_item(it, x) for it in m.flat_rules[i][1])


def rule_coverage(m, rows: list[dict], name: str) -> pd.DataFrame:
    """For each flat rule: how many rows it decides, and how often it is right."""
    asp = m.asp()
    first = np.array([first_firing_rule(m, x) for x in rows])
    y = np.array([x["label"] for x in rows])
    recs = []
    for i, rule in enumerate(m.flat_rules):
        rec = {"model": name, "rule_index": i, "asp": asp[i]}
        if i in default_rule_indices(m):
            fired = first == i
            rec.update(kind="default", covers=int(fired.sum()),
                       precision=float(y[fired].mean()) if fired.any() else np.nan)
        else:
            # exception: rows where the parent default body holds AND the exception fires
            parents = [p for p in default_rule_indices(m) if tuple(rule[0]) in [tuple(a) for a in m.flat_rules[p][2]]]
            blocked = np.array([any(body_holds(m, p, x) for p in parents) and exception_holds(m, rule[0], x) for x in rows])
            rec.update(kind="exception", covers=int(blocked.sum()),
                       precision=float((~y[blocked]).mean()) if blocked.any() else np.nan)  # share that truly failed
        recs.append(rec)
    uncovered = first < 0
    recs.append({"model": name, "rule_index": -1, "asp": "(no rule fires -> predict 'no')", "kind": "fallthrough",
                 "covers": int(uncovered.sum()), "precision": float((~y[uncovered]).mean()) if uncovered.any() else np.nan})
    return pd.DataFrame(recs)


def literal_key(item) -> str:
    attr, op, val = item
    return f"{attr} {op} {val!r}" if isinstance(val, str) else f"{attr} {op} {val:g}"


def write_rules(name: str, m) -> list[str]:
    RULES.mkdir(parents=True, exist_ok=True)
    asp = m.asp()
    tm = m.training_metrics or {}
    hdr = f"% FOLD-SE model {name}: {tm.get('rule_count')} rules, {tm.get('predicate_count')} literals, " \
          f"trained on {tm.get('row_count')} rows (ratio={tm.get('ratio')}, tail={tm.get('tail')})\n"
    (RULES / f"{name}.lp").write_text(hdr + "\n".join(asp) + "\n")
    return asp


# ---------------------------------------------------------------- analyses ---
def descriptive(df: pd.DataFrame) -> pd.DataFrame:
    d = df.copy()
    d["y"] = d[LABEL] == POS_VAL
    d["height_band"] = pd.cut(d["peak_height_m"], [0, 6999, 7999, 9000], labels=["<7000 m", "7000-7999 m", ">=8000 m"])
    d["era"] = np.select([d.year <= 1989, d.year >= 2010], ["pre-1990", "2010 on"], "1990-2009")
    d["commercial_route"] = d["commercial_route"].replace("", "(not recorded)")
    recs = []
    for col in ["oxygen_used", "commercial_route", "season", "height_band", "era", "host", "no_hired_staff"]:
        for val, g in d.groupby(col, observed=True):
            if col == "season" and val == "":
                continue
            recs.append({"feature": col, "value": str(val), "expeditions": len(g), "success_rate": g["y"].mean()})
    by_era = d.groupby("era").agg(expeditions=("y", "size"), success_rate=("y", "mean"),
                                  oxygen_rate=("oxygen_used", lambda s: (s == "yes").mean()),
                                  commercial_route_recorded=("commercial_route", lambda s: (s != "(not recorded)").mean()))
    by_era.reset_index().to_csv(TABLES / "eras_descriptive.csv", index=False)
    return pd.DataFrame(recs)


def stability(tag: str = "all") -> pd.DataFrame:
    lits, feats, firsts = Counter(), Counter(), Counter()
    for k in range(10):
        m = fold_model(tag, k)
        seen_l, seen_f = set(), set()
        for r in m.flat_rules:
            for it in r[1]:
                seen_l.add(literal_key(it))
                seen_f.add(it[0])
        lits.update(seen_l)
        feats.update(seen_f)
        firsts[m.asp()[0]] += 1
    out = [{"kind": "feature", "item": f, "folds": c} for f, c in feats.most_common()]
    out += [{"kind": "literal", "item": l, "folds": c} for l, c in lits.most_common()]
    out += [{"kind": "first_rule", "item": r, "folds": c} for r, c in firsts.most_common()]
    return pd.DataFrame(out)


def permute_rows(rows: list[dict], attr: str, rng) -> list[dict]:
    perm = rng.permutation(len(rows))
    out = []
    for i, x in enumerate(rows):
        x2 = dict(x)
        src = rows[perm[i]]
        if attr in src:
            x2[attr] = src[attr]
        else:
            x2.pop(attr, None)
        out.append(x2)
    return out


def importance(df: pd.DataFrame, rows: list[dict], base: pd.DataFrame) -> pd.DataFrame:
    """Permutation importance (drop in test-fold F1) for FOLD-SE and XGBoost on the same folds."""
    y = (df[LABEL] == POS_VAL).to_numpy()
    folds = fold_ids(y)
    params = Counter(base.query("experiment == 'all' and model == 'xgboost'")["best_params"]).most_common(1)[0][0]
    params = ast.literal_eval(params)
    X = design_matrix(df, CATEGORICAL, NUMERIC)
    rng = np.random.default_rng(SEED)
    recs = []
    for k in range(10):
        tr, te = np.where(folds != k)[0], np.where(folds == k)[0]
        # FOLD-SE (saved default fold model)
        m = fold_model("all", k)
        te_rows = [rows[i] for i in te]
        s0 = scores(y[te], m.predict(te_rows))
        # XGBoost with the most frequently selected hyper-parameters
        xgb = XGBClassifier(n_estimators=300, subsample=0.8, colsample_bytree=0.8, eval_metric="logloss",
                            random_state=SEED, n_jobs=4, tree_method="hist", **params).fit(X.iloc[tr], y[tr])
        g0 = scores(y[te], xgb.predict(X.iloc[te]))
        for f in FEATURES:
            for r in range(PERM_REPEATS):
                pr = permute_rows(te_rows, f, rng)
                d_te = df.iloc[te].copy()
                d_te[f] = d_te[f].to_numpy()[rng.permutation(len(te))]
                Xp = design_matrix(d_te, CATEGORICAL, NUMERIC).reindex(columns=X.columns, fill_value=0.0)
                s1, g1 = scores(y[te], m.predict(pr)), scores(y[te], xgb.predict(Xp))
                rec = {"fold": k, "feature": f, "repeat": r}
                for met in ("f1", "balanced_accuracy", "accuracy"):
                    rec[f"foldse_{met}_drop"] = s0[met] - s1[met]
                    rec[f"xgboost_{met}_drop"] = g0[met] - g1[met]
                recs.append(rec)
    imp = pd.DataFrame(recs).drop(columns=["fold", "repeat"]).groupby("feature").mean()
    return imp.sort_values("xgboost_balanced_accuracy_drop", ascending=False).reset_index()


def eras(df: pd.DataFrame, rows: list[dict], fcv: pd.DataFrame, base: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    recs, transfer = [], []
    all_eras = {**ERAS, **BOOK_ERAS}
    for era, (lo, hi) in all_eras.items():
        mask = era_mask(df, lo, hi)
        m = model(f"full__era_{era}")
        write_rules(f"era_{era}", m)
        tag = f"era_{era}"
        cv = fcv.query("experiment == @tag and tail == @DEFAULT_TAIL and ratio == @DEFAULT_RATIO")
        b = base.query("experiment == @tag")
        recs.append({
            "era": era, "expeditions": int(mask.sum()), "success_rate": float((df.loc[mask, LABEL] == POS_VAL).mean()),
            "foldse_cv_f1": cv["test_f1"].mean(), "foldse_cv_acc": cv["test_accuracy"].mean(),
            "foldse_cv_bal_acc": cv["test_balanced_accuracy"].mean(),
            "xgboost_cv_bal_acc": b.query("model == 'xgboost'")["test_balanced_accuracy"].mean(),
            "foldse_cv_rules": cv["rule_count"].mean(),
            "xgboost_cv_f1": b.query("model == 'xgboost'")["test_f1"].mean(),
            "decision_tree_cv_f1": b.query("model == 'decision_tree'")["test_f1"].mean(),
            "majority_cv_f1": b.query("model == 'majority'")["test_f1"].mean(),
            "full_model_rules": (m.training_metrics or {}).get("rule_count"),
            "full_model_literals": (m.training_metrics or {}).get("predicate_count"),
            "features_used": ", ".join(sorted({it[0] for r in m.flat_rules for it in r[1]})),
            "rules": " | ".join(m.asp()),
        })
    for src, dst in [("pre1990", "2010on"), ("2010on", "pre1990")]:
        m = model(f"full__era_{src}")
        dmask = era_mask(df, *all_eras[dst]).to_numpy()
        drows = [rows[i] for i in np.where(dmask)[0]]
        s = scores([x["label"] for x in drows], m.predict(drows))
        dst_tag, transfer_tag = f"era_{dst}", f"transfer_{src}_to_{dst}"
        own_cv = fcv.query("experiment == @dst_tag and tail == @DEFAULT_TAIL and ratio == @DEFAULT_RATIO")
        own, own_b = own_cv["test_f1"].mean(), own_cv["test_balanced_accuracy"].mean()
        transfer.append({"train_era": src, "test_era": dst, "model": "foldse", "test_f1": s["f1"],
                         "test_accuracy": s["accuracy"], "test_balanced_accuracy": s["balanced_accuracy"],
                         "in_era_cv_f1_of_test_era": own, "in_era_cv_bal_acc_of_test_era": own_b})
        for mdl in ["xgboost", "decision_tree"]:
            r = base.query("experiment == @transfer_tag and model == @mdl").iloc[0]
            ib = base.query("experiment == @dst_tag and model == @mdl")
            transfer.append({"train_era": src, "test_era": dst, "model": mdl, "test_f1": r["test_f1"],
                             "test_accuracy": r["test_accuracy"], "test_balanced_accuracy": r["test_balanced_accuracy"],
                             "in_era_cv_f1_of_test_era": ib["test_f1"].mean(),
                             "in_era_cv_bal_acc_of_test_era": ib["test_balanced_accuracy"].mean()})
    return pd.DataFrame(recs), pd.DataFrame(transfer)


def spring_exception_diagnostic(df: pd.DataFrame, rows: list[dict], m) -> pd.DataFrame:
    """Which expeditions does each exception (ab) rule of the full model block? Uses TERMREASON for diagnosis only."""
    ex = pd.DataFrame(iter(DBF(ROOT / "data/raw/HIMDATA/exped.DBF", char_decode_errors="replace")))
    # EXPID repeats across centuries (EVER22101 = 1922 and 2022), so key on (expid, year).
    term = dict(zip(zip(ex["EXPID"].str.strip(), ex["YEAR"].astype(int)), ex["TERMREASON"]))
    recs = []
    for i, rule in enumerate(m.flat_rules):
        if i in default_rule_indices(m):
            continue
        parents = [p for p in default_rule_indices(m) if tuple(rule[0]) in [tuple(a) for a in m.flat_rules[p][2]]]
        hit = [j for j, x in enumerate(rows) if any(body_holds(m, p, x) for p in parents) and exception_holds(m, rule[0], x)]
        sub = df.iloc[hit]
        for (pk, pn), g in sub.groupby(["peak_id", "peak_name"]):
            recs.append({"exception": m.asp()[i], "peak_id": pk, "peak": pn, "blocked_expeditions": len(g),
                         "success_rate_blocked": (g[LABEL] == POS_VAL).mean(),
                         "top_termreasons": dict(Counter(term.get((e, int(y))) for e, y in zip(g["expid"], g["year"])).most_common(3))})
    out = pd.DataFrame(recs)
    return out.sort_values("blocked_expeditions", ascending=False) if len(out) else out


def explanations(df: pd.DataFrame, rows: list[dict], m) -> str:
    """Proof trees from the official client for a handful of illustrative expeditions."""
    picks = []
    def add(title, cond):
        idx = df.index[cond]
        if len(idx):
            picks.append((title, int(idx[0])))
    add("1953 British Everest expedition (first ascent)", (df.peak_id == "EVER") & (df.year == 1953) & (df.nationality == "UK"))
    add("A 2019 spring Everest expedition", (df.peak_id == "EVER") & (df.year == 2019) & (df.season == "spring") & (df.oxygen_used == "yes"))
    add("A winter expedition on an 8000 m peak without oxygen", (df.season == "winter") & (df.oxygen_used == "no") & (df.peak_height_m >= 8000))
    add("An Ama Dablam autumn expedition (commercial route, no oxygen)", (df.peak_id == "AMAD") & (df.season == "autumn") & (df.oxygen_used == "no") & (df.commercial_route == "yes") & (df.year >= 2000))
    add("An Ama Dablam spring expedition (commercial route, no oxygen)", (df.peak_id == "AMAD") & (df.season == "spring") & (df.oxygen_used == "no") & (df.commercial_route == "yes") & (df.year >= 2000) & (df.year <= 2019))
    parts = ["# FOLD-SE explanations (official client proof trees)\n", "Model: `full__all` (all data, ratio=0.5, tail=0.005)\n",
             "```prolog\n" + "\n".join(m.asp()) + "\n```\n"]
    for title, i in picks:
        r = df.iloc[i]
        pred = m.classify(rows[i])
        parts.append(f"## {title}\n`{r.expid}` {r.peak_name} {r.year} {r.season}, {r.nationality}; "
                     f"actual: **{r[LABEL]}**, predicted: **{'yes' if pred else 'no'}**\n")
        parts.append("```\n" + "\n".join(m.proof_trees(rows[i])) + "\n```\n")
    return "\n".join(parts)


def main() -> None:
    TABLES.mkdir(parents=True, exist_ok=True)
    df, rows = load_rows()
    fcv = pd.read_csv(RESULTS / "foldse_cv.csv")
    base = pd.read_csv(RESULTS / "baselines_cv.csv")
    metric_cols = ["test_accuracy", "test_precision", "test_recall", "test_f1", "test_f1_no", "test_macro_f1",
                   "test_balanced_accuracy"]

    fs = agg(fcv, ["experiment", "tail", "ratio"], metric_cols + ["train_f1", "rule_count", "predicate_count", "training_seconds"])
    fs.to_csv(TABLES / "foldse_summary.csv", index=False)
    bs = agg(base[base.fold >= 0], ["experiment", "model"], metric_cols + ["leaves"])
    bs.to_csv(TABLES / "baselines_summary.csv", index=False)

    # H1: FOLD-SE vs baselines on all data
    main_fs = fs.query("experiment == 'all' and tail == @DEFAULT_TAIL and ratio == @DEFAULT_RATIO").iloc[0]
    comp = [{"model": "FOLD-SE (defaults)", **{c: main_fs[f"{c}_mean"] for c in metric_cols},
             "f1_sd": main_fs["test_f1_sd"], "size": main_fs["rule_count_mean"], "size_unit": "rules",
             "literals": main_fs["predicate_count_mean"]}]
    tno = fs.query("experiment == 'target_no'").iloc[0]
    comp.append({"model": "FOLD-SE (rules for failure)", **{c: tno[f"{c}_mean"] for c in metric_cols},
                 "f1_sd": tno["test_f1_sd"], "size": tno["rule_count_mean"], "size_unit": "rules",
                 "literals": tno["predicate_count_mean"]})
    for mdl in ["xgboost", "decision_tree", "majority"]:
        r = bs.query("experiment == 'all' and model == @mdl").iloc[0]
        comp.append({"model": mdl, **{c: r[f"{c}_mean"] for c in metric_cols}, "f1_sd": r["test_f1_sd"],
                     "size": r.get("leaves_mean"), "size_unit": "leaves" if mdl != "majority" else "", "literals": np.nan})
    comp = pd.DataFrame(comp)
    comp.to_csv(TABLES / "comparison_all.csv", index=False)

    fs.query("experiment == 'all' and ratio == @DEFAULT_RATIO").to_csv(TABLES / "tail_sweep.csv", index=False)
    fs.query("experiment == 'all' and tail == @DEFAULT_TAIL").to_csv(TABLES / "ratio_sweep.csv", index=False)
    fs.query("experiment == 'target_no'").assign(model="FOLD-SE, rules for failure").to_csv(
        TABLES / "target_no.csv", index=False)
    write_rules("full_target_no", model("full__target_no"))

    # Full model: rules, coverage, explanations, exception diagnostic
    full = model("full__all")
    write_rules("full_all", full)
    rule_coverage(full, rows, "full__all").to_csv(TABLES / "rule_coverage_full.csv", index=False)
    spring_exception_diagnostic(df, rows, full).to_csv(TABLES / "exception_diagnostic_full.csv", index=False)
    (RESULTS / "explanations.md").write_text(explanations(df, rows, full))
    for t in [0.001, 0.0025, 0.01, 0.02, 0.05]:
        write_rules(f"all_fold0_tail{t}", fold_model("all", 0, t))

    stability("all").to_csv(TABLES / "rule_stability.csv", index=False)
    descriptive(df).to_csv(TABLES / "descriptive.csv", index=False)

    era_tab, transfer = eras(df, rows, fcv, base)
    era_tab.to_csv(TABLES / "eras.csv", index=False)
    transfer.to_csv(TABLES / "era_transfer.csv", index=False)

    abl = []
    xgb_all = bs.query("experiment == 'all' and model == 'xgboost'").iloc[0]
    for tag, removed in ABLATIONS.items():
        f = fs.query("experiment == @tag and tail == @DEFAULT_TAIL and ratio == @DEFAULT_RATIO").iloc[0]
        x = bs.query("experiment == @tag and model == 'xgboost'").iloc[0]
        m = model(f"full__{tag}")
        write_rules(tag, m)
        rec = {"ablation": tag, "removed": ", ".join(removed)}
        for met in ["accuracy", "f1", "macro_f1", "balanced_accuracy"]:
            rec[f"foldse_{met}"] = f[f"test_{met}_mean"]
            rec[f"foldse_{met}_change"] = f[f"test_{met}_mean"] - main_fs[f"test_{met}_mean"]
            rec[f"xgboost_{met}"] = x[f"test_{met}_mean"]
            rec[f"xgboost_{met}_change"] = x[f"test_{met}_mean"] - xgb_all[f"test_{met}_mean"]
        rec.update(foldse_rules=f["rule_count_mean"], full_model_rules=" | ".join(m.asp()))
        abl.append(rec)
    pd.DataFrame(abl).to_csv(TABLES / "ablation.csv", index=False)

    importance(df, rows, base).to_csv(TABLES / "permutation_importance.csv", index=False)

    summary = {
        "rows": len(df), "positive_rate": float((df[LABEL] == POS_VAL).mean()),
        "comparison_all": comp.round(4).to_dict(orient="records"),
        "full_model": {"asp": full.asp(), "metrics": full.training_metrics},
    }
    (RESULTS / "summary.json").write_text(json.dumps(summary, indent=2, default=float) + "\n")
    print(comp.round(3).to_string(index=False))
    print("wrote results/tables, results/rules, results/explanations.md, results/summary.json")


if __name__ == "__main__":
    main()
