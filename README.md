# Explaining Himalayan Summit Success with FOLD-SE

Explainable-AI project: learn a few readable rules that predict whether a Himalayan
expedition succeeds on its first-listed route (`SUCCESS1`), compare them with black-box
accuracy, and check them against expert knowledge (*The Himalaya by the Numbers*, 2025).

* **Data:** the official Himalayan Database (v2.75, Autumn-Winter 2025 update), expeditions 1905-2025.
* **Method:** FOLD-SE (Wang & Gupta, PADL 2024), using the authors' official client
  [`hwd404/foldse_client`](https://github.com/hwd404/foldse_client). Training runs on the
  authors' hosted FOLD-SE service: the client obfuscates feature names and values and
  encrypts the request; the learned rules come back and all prediction and explanation
  runs locally.
* **Baselines:** XGBoost (accuracy ceiling) and a decision tree, on identical folds.

## Results in brief

The model FOLD-SE learns from all 11,358 expeditions (default settings, `results/rules/full_all.lp`):

```prolog
success(X,'yes') :- oxygen_used(X,'yes').
success(X,'yes') :- not oxygen_used(X,'yes'), commercial_route(X,'yes'), peak_height_m(X,N1), N1=<7126, not ab1(X,'True').
ab1(X,'True') :- season(X,'spring'), not nationality(X,'Sweden'), not nationality(X,'Russia'), no_hired_staff(X,'no'), year(X,N2), N2>1983, N2=<2019.
```

| 10-fold CV (same folds) | size | accuracy | balanced accuracy | F1 (success) |
|---|---|---|---|---|
| FOLD-SE (defaults) | 2.8 rules | 0.681 | 0.700 | 0.680 |
| Decision tree | 78 leaves | 0.715 | 0.705 | 0.758 |
| XGBoost | 300 trees | 0.738 | 0.729 | 0.777 |
| Always "success" | - | 0.581 | 0.500 | 0.735 |

* **H1** (within a few F1 points of XGBoost): met on balanced accuracy, missed on F1.
* **H2** (oxygen and route drive success, winter lowers it): partly. Oxygen dominates; the
  route rule is Ama Dablam; winter lowers success in the data and the book but is never learned.
* **H3** (rules change by era): partly. Rules differ, but pre-1990 rules barely beat chance and
  the 2010-on rules predict pre-1990 climbs better than pre-1990 rules do.
* **H4** (rules expose problems): yes. Oxygen is recorded during the climb; blank fields and the
  2014-15 disaster seasons become rules; the client's threshold rounding needed a fix.
* **Expert check** (`results/expert_check.md`): none of the 31 distinct rules and exceptions
  contradicts *The Himalaya by the Numbers* (2025); 27 agree fully or in part.

## Reproduce

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
scripts/download_data.sh            # official DBF tables -> data/raw/HIMDATA
python src/prepare_data.py          # -> data/himalayan_foldse.csv (+ prep log)
python src/run_foldse.py all        # FOLD-SE experiments (hosted service, cached per model)
python src/baselines.py             # XGBoost / decision tree / majority, same folds
python src/analyze.py               # tables, rules, explanations
python src/figures.py               # figures
```

The talk deck is rebuilt from the results with Node and `pptxgenjs`
(`npm install pptxgenjs`, then `python talk/export_deck_data.py && python talk/deck_text.py && node talk/build_deck.js`).

Every trained FOLD-SE rule set is saved to `results/models/<name>.json` and reused, so
re-running `run_foldse.py` sends nothing to the service unless a model is missing.

## Layout

| Path | What it is |
|---|---|
| `src/prepare_data.py` | DBF -> FOLD-SE-ready CSV: join peaks, drop never-attempted and unknown-outcome climbs, leave out post-outcome fields, decode codes |
| `src/run_foldse.py` | FOLD-SE experiments: 10-fold CV, tail/ratio sweeps, rules-for-failure, eras, leakage ablations |
| `src/baselines.py` | XGBoost / decision tree with nested hyper-parameter tuning, same folds |
| `src/analyze.py` | summaries, rule coverage and stability, era transfer, permutation importance, proof trees |
| `src/figures.py` | report/talk figures |
| `data/himalayan_foldse.csv` | the modelling table (11,358 expeditions) |
| `research/` | codebook from the official Program Guide; expert facts from *The Himalaya by the Numbers* |
| `results/` | CV records, tables, rule files (`rules/*.lp`), saved models (`models/`), explanations, expert check, figures |
| `talk/` | results deck (`FOLD-SE_Himalayan_Results.pptx`) and the scripts that build it from the results |

## Data decisions

* Label `success` = `SUCCESS1` (success on route 1).
* Dropped 344 expeditions that never really attempted a climb (`TERMREASON` 11 did not reach
  base camp, 12 did not attempt, 13 attempt rumoured) and 152 whose outcome is unknown
  (`TERMREASON` 0: 151 of them are coded as failures, most with no high point or summit date).
  `TERMREASON` is never a model feature: it is used for this filter and, after training, to
  describe which expeditions the exception rule blocks (`analyze.py` exception diagnostic). `EXPID` repeats across centuries, so rows are
  identified by `expid` + `year`.
* Features: peak height, year, team size, hired staff (numeric); season, region, host,
  nationality (categorical; nations with < 50 expeditions grouped as `other`); oxygen used,
  no hired staff, commercial route (yes/no). No imputation, scaling or one-hot encoding is
  needed. Missing values stay empty. The official client leaves empty cells out of a row and
  reads an absent value as the empty string. So a missing value fails every test for a real
  value (`oxygen_used(X,'yes')`, `N =< 7126`) and satisfies every negated one
  (`not oxygen_used(X,'yes')`, `not(N =< 7126)`). FOLD-SE can also learn an explicit test for a
  missing category: the pre-1990 model has `commercial_route(X,'')`. A missing number can only
  be caught through negated comparisons. The baselines get an explicit `MISSING` category.
* Codes follow the Program Guide (Jun 2026, Appendix B). `TOTHIRED = 0` without `NOHIRED`
  is "not recorded" (guide p69). `TOTMEMBERS = 0` is "not recorded" unless hired staff went
  above base camp (all-hired teams such as the Sherpa rope-fixing teams, where 0 is true).
* `oxygen_used` means supplementary oxygen used for climbing or sleeping (`O2CLIMB` or
  `O2SLEEP`, or `O2USED` with no detail). Oxygen used only on descent or as medicine (240
  expeditions) is a response to trouble during the climb, so those rows count as `no`.
  Neither used nor not-used recorded = unknown.
* Excluded as leakage (known only after the climb): summit date/members/hired, high point,
  termination reason/date/note, expedition length, deaths, routes 2-4 success, ascents,
  claimed/disputed, camps, rope, accident and achievement text, oxygen on descent or as
  medicine.
* Oxygen used and hired staff above base camp are *realised during the climb* (guide p69),
  so they are partly leaky. The `strict_preclimb` ablation re-runs the all-data 10-fold CV and
  the full model (FOLD-SE and baselines) without them; the era, sweep and transfer runs keep them.
* FOLD-SE learns on obfuscated numbers; the client maps thresholds back with float error
  (~1e-12, so 7126 can come back as 7125.999999999998). `common.snap_thresholds` rounds them
  back on every save and load, so a 7126 m peak is scored by the rule as learned.
