"""Figures for the report and talk (static PNG, 2x).

Colour roles (validated with the dataviz palette checker, light surface):
  FOLD-SE  #C2410C (the deck's accent)     XGBoost  #2B6CB0
  references / de-emphasis: greys (not categorical slots)

Usage:  python src/figures.py
"""
from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import font_manager

from common import LABEL, POS_VAL, RESULTS, load_frame
N_ROWS = len(load_frame())

FIG = RESULTS / "figures"
TABLES = RESULTS / "tables"
INK, MUTED, GRID = "#1F2A33", "#5B6670", "#E3E6EA"
FOLDSE, XGB, REF, REF_LIGHT = "#C2410C", "#2B6CB0", "#8C959E", "#BEC4CA"

for f in ["Carlito-Regular.ttf", "Carlito-Bold.ttf"]:
    try:
        font_manager.fontManager.addfont(f"/usr/share/fonts/truetype/crosextra/{f}")
    except FileNotFoundError:
        pass
plt.rcParams.update({
    "font.family": ["Carlito", "DejaVu Sans"], "font.size": 12, "text.color": INK,
    "axes.edgecolor": GRID, "axes.labelcolor": MUTED, "axes.linewidth": 1, "axes.titlesize": 13,
    "axes.titleweight": "bold", "axes.titlelocation": "left", "axes.titlecolor": INK,
    "xtick.color": MUTED, "ytick.color": MUTED, "xtick.major.size": 0, "ytick.major.size": 0,
    "axes.grid": False, "grid.color": GRID, "grid.linewidth": 1, "figure.dpi": 100, "savefig.dpi": 200,
    "axes.spines.top": False, "axes.spines.right": False,
})


def _clean(ax, grid_axis="x"):
    ax.grid(True, axis=grid_axis)
    ax.set_axisbelow(True)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GRID)


def model_comparison():
    comp = pd.read_csv(TABLES / "comparison_all.csv")
    order = ["FOLD-SE (defaults)", "FOLD-SE (rules for failure)", "xgboost", "decision_tree", "majority"]
    comp = comp.set_index("model").loc[order].reset_index()
    names = {
        "FOLD-SE (defaults)": f"FOLD-SE, rules for success  ·  {comp.loc[0, 'size']:.1f} rules",
        "FOLD-SE (rules for failure)": f"FOLD-SE, rules for failure  ·  {comp.loc[1, 'size']:.1f} rules",
        "xgboost": "XGBoost  ·  300 trees",
        "decision_tree": f"Decision tree  ·  {comp.loc[3, 'size']:.0f} leaves",
        "majority": "Always predict success",
    }
    colors = [FOLDSE, FOLDSE, XGB, REF, REF_LIGHT]
    metrics = [("test_accuracy", "Accuracy"), ("test_f1", "F1 (success class)"),
               ("test_balanced_accuracy", "Balanced accuracy")]
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.6), sharey=True)
    y = np.arange(len(comp))[::-1]
    for ax, (col, title) in zip(axes, metrics):
        ax.barh(y, comp[col], height=0.55, color=colors)
        for yi, v in zip(y, comp[col]):
            ax.text(v + 0.01, yi, f"{v:.3f}", va="center", fontsize=11, color=INK)
        ax.set_xlim(0, 1.0)
        ax.set_title(title)
        _clean(ax)
    axes[0].set_yticks(y, [names[m] for m in comp["model"]])
    fig.text(0.01, -0.02, f"10-fold stratified cross-validation, {N_ROWS:,} expeditions.",
             fontsize=10, color=MUTED)
    fig.tight_layout()
    fig.savefig(FIG / "fig1_model_comparison.png", bbox_inches="tight")
    plt.close(fig)


def tail_tradeoff():
    t = pd.read_csv(TABLES / "tail_sweep.csv").sort_values("tail")
    comp = pd.read_csv(TABLES / "comparison_all.csv").set_index("model")
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.8))
    for ax, (col, title) in zip(axes, [("test_balanced_accuracy", "Balanced accuracy"), ("test_f1", "F1 (success class)")]):
        x, yv = t["predicate_count_mean"], t[f"{col}_mean"]
        ax.plot(x, yv, color=FOLDSE, lw=2, marker="o", ms=7, mec="white", mew=2, zorder=3)
        # one label per distinct point: tails that learned the same rule sets share a point
        pts = {}
        for xi, yi, tl in zip(x, yv, t["tail"]):
            pts.setdefault((round(xi, 3), round(yi, 4)), []).append(tl)
        last_below = None
        for (xi, yi), tls in sorted(pts.items()):
            lab = f"tail {tls[0]:g}" if len(tls) == 1 else f"tail {min(tls):g}-{max(tls):g}"
            below = last_below is None or xi - last_below > 2.5   # above only when a neighbour's label is close
            if below:
                last_below = xi
            ax.annotate(lab, (xi, yi), textcoords="offset points", xytext=(0, -17 if below else 9),
                        ha="center", fontsize=10, color=MUTED)
        for mdl, c, lab in [("xgboost", XGB, "XGBoost"), ("decision_tree", REF, "Decision tree"),
                            ("majority", REF_LIGHT, "Always 'success'")]:
            v = comp.loc[mdl, col]
            ax.axhline(v, color=c, lw=1.5, zorder=2)
            ax.text(x.max() + 5.3, v, f"{lab} {v:.3f}", va="bottom", ha="right", fontsize=10, color=INK)
        lo, hi = ax.get_ylim()
        ax.set_ylim(lo - 0.04 * (hi - lo), hi)
        ax.set_xlabel("Literals in the FOLD-SE rule set (mean over folds)")
        ax.set_title(title)
        ax.set_xlim(x.min() - 1, x.max() + 5.5)
        _clean(ax, "y")
    fig.tight_layout()
    fig.savefig(FIG / "fig2_tail_tradeoff.png", bbox_inches="tight")
    plt.close(fig)


def importance():
    imp = pd.read_csv(TABLES / "permutation_importance.csv")
    imp = imp.sort_values("xgboost_balanced_accuracy_drop")
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
    y = np.arange(len(imp))
    for ax, (col, c, title) in zip(axes, [("foldse_balanced_accuracy_drop", FOLDSE, "FOLD-SE"),
                                         ("xgboost_balanced_accuracy_drop", XGB, "XGBoost")]):
        ax.barh(y, imp[col].clip(lower=0), height=0.55, color=c)
        for yi, v in zip(y, imp[col]):
            ax.text(max(v, 0) + 0.002, yi, f"{max(v, 0):.3f}", va="center", fontsize=10, color=INK)
        ax.set_title(title)
        ax.set_xlabel("Drop in balanced accuracy when the feature is shuffled")
        _clean(ax)
    axes[0].set_yticks(y, imp["feature"].str.replace("_", " "))
    fig.tight_layout()
    fig.savefig(FIG / "fig3_permutation_importance.png", bbox_inches="tight")
    plt.close(fig)


def eras_over_time():
    df = load_frame()
    df = df[df.year >= 1950].copy()
    # 5-year bins; the single year 2025 joins 2020-2024 so no point stands for one partial year.
    df["period"] = np.minimum((df.year // 5) * 5, 2020)
    g = df.groupby("period").agg(
        mid=("year", "mean"),
        success=(LABEL, lambda s: (s == POS_VAL).mean()),
        oxygen=("oxygen_used", lambda s: (s == "yes").mean()),
        comrte=("commercial_route", lambda s: (s != "").mean()),
        n=(LABEL, "size"))
    panels = [("success", "Expeditions that succeeded on route 1"), ("oxygen", "Expeditions that used oxygen"),
              ("comrte", "'Commercial route' field recorded")]
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.4), sharey=True)
    for ax, (col, title) in zip(axes, panels):
        for lo, hi in [(1950, 1990), (2010, 2026)]:
            ax.axvspan(lo, hi, color="#F4F5F7", zorder=0)
        ax.plot(g["mid"], g[col], color=INK if col != "success" else FOLDSE, lw=2, zorder=3)
        ax.set_title(title, fontsize=12)
        ax.set_ylim(0, 1.05)
        ax.set_yticks([0, 0.25, 0.5, 0.75, 1], ["0%", "25%", "50%", "75%", "100%"])
        ax.set_xticks([1950, 1970, 1990, 2010, 2025])
        _clean(ax, "y")
        last = g[col].iloc[-1]
        ax.text(g["mid"].iloc[-1] + 1.0, last, f"{last:.0%}", va="center", fontsize=10, color=INK)
    axes[0].text(1952, 0.97, "pre-1990", fontsize=10, color=MUTED)
    axes[0].text(2011, 0.97, "2010 on", fontsize=10, color=MUTED)
    fig.text(0.01, -0.03, "Share of expeditions per 5-year period (last period 2020-2025), plotted at each period's mean year. "
             "Shaded: the two eras compared.",
             fontsize=10, color=MUTED)
    fig.tight_layout()
    fig.savefig(FIG / "fig4_eras_over_time.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    FIG.mkdir(parents=True, exist_ok=True)
    model_comparison()
    tail_tradeoff()
    importance()
    eras_over_time()
    print("wrote", sorted(p.name for p in FIG.glob("*.png")))
