"""Build the FOLD-SE-ready CSV from the official Himalayan Database DBF tables.

Steps (as planned in the proposal):
  1. Read the DBF tables with dbfread and join expeditions to peaks on PEAKID.
  2. Drop climbs that were never attempted (TERMREASON codes below).
  3. Keep only pre-climb features: leaky fields are never read into the output.
  4. Decode numeric codes into words and group rare nationalities.

FOLD-SE needs no one-hot encoding, scaling or imputation. Missing values are
written as empty cells. The FOLD-SE client leaves empty cells out of a row and reads
an absent value as '', so a missing value fails every test for a real value (such as
oxygen_used(X,'yes') or N =< 7126), satisfies every negated one, and can be tested
explicitly for categories (commercial_route(X,'') means "not recorded").

Usage:  python src/prepare_data.py [--raw data/raw/HIMDATA] [--out data/himalayan_foldse.csv]
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd
from dbfread import DBF

ROOT = Path(__file__).resolve().parents[1]

# --- Code tables (Himalayan Database Program Guide, Jun 2026, Appendix B pp60-62) ---
SEASONS = {1: "spring", 2: "summer", 3: "autumn", 4: "winter"}  # 0 = unknown -> missing
HOSTS = {1: "Nepal", 2: "China", 3: "India"}  # 0 = unknown -> missing
REGIONS = {  # peaks.REGION, Program Guide Appendix B p60 (0 = unclassified, unused)
    1: "Kangchenjunga-Janak",
    2: "Khumbu-Rolwaling-Makalu",
    3: "Langtang-Jugal",
    4: "Manaslu-Ganesh",
    5: "Annapurna-Damodar-Peri",
    6: "Dhaulagiri-Mukut",
    7: "Kanjiroba-Far West",
}
# TERMREASON: 11 = did not reach base camp, 12 = did not attempt climb, 13 = attempt rumoured
# (never really attempted), and 0 = unknown (outcome not recorded: 151 of 152 are coded as
# failures, most with HIGHPOINT 0 and no summit date, so the label is not trustworthy).
EXCLUDED_TERMREASONS = {0: "unknown", 11: "did not reach base camp", 12: "did not attempt climb",
                        13: "attempt rumoured"}
# Nationalities with fewer expeditions than this are grouped into 'other'.
RARE_NATION_MIN = 50

# Fields that are only known after (or during) the climb. They are never copied
# into the output; listed here so the exclusion is explicit and auditable.
LEAKY_FIELDS = [
    "SMTDATE", "SMTTIME", "SMTDAYS", "SMTMEMBERS", "SMTHIRED", "HIGHPOINT",
    "TERMREASON", "TERMDATE", "TERMNOTE", "TOTDAYS", "MDEATHS", "HDEATHS",
    "SUCCESS2", "SUCCESS3", "SUCCESS4", "ASCENT1", "ASCENT2", "ASCENT3", "ASCENT4",
    "CLAIMED", "DISPUTED", "CAMPS", "ROPE", "ACCIDENTS", "ACHIEVMENT", "OTHERSMTS",
    "O2DESCENT", "O2MEDICAL", "O2TAKEN",  # oxygen used only on descent or as medicine
]
# Kept as planned but realised *during* the climb (guide p69), so partly leaky; the
# 'strict pre-climb' ablation re-runs every model without them.
DURING_CLIMB_FIELDS = ["O2CLIMB", "O2SLEEP", "O2USED", "O2NONE", "O2UNKWN", "TOTHIRED", "NOHIRED"]

FEATURES_NUMERIC = ["peak_height_m", "year", "team_size", "hired_staff"]
FEATURES_CATEGORICAL = ["season", "region", "host", "nationality", "oxygen_used", "no_hired_staff", "commercial_route"]
LABEL, POS_VAL = "success", "yes"


def _yes_no(v) -> str:
    if v is None:
        return ""
    return "yes" if bool(v) else "no"


def load_tables(raw: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    exped = pd.DataFrame(iter(DBF(raw / "exped.DBF", char_decode_errors="replace")))
    peaks = pd.DataFrame(iter(DBF(raw / "peaks.DBF", char_decode_errors="replace")))
    return exped, peaks


def build(raw: Path) -> tuple[pd.DataFrame, dict]:
    exped, peaks = load_tables(raw)
    log = {"expeditions_in_database": int(len(exped))}

    # 1. join to peaks
    df = exped.merge(peaks[["PEAKID", "PKNAME", "HEIGHTM", "REGION"]], on="PEAKID", how="left", validate="m:1")
    assert df["HEIGHTM"].notna().all(), "every expedition must join to a peak"

    # 2. drop climbs never attempted, and those whose outcome is unknown
    never = df["TERMREASON"].isin(EXCLUDED_TERMREASONS)
    log["dropped_by_termreason"] = {f"{int(k)} {EXCLUDED_TERMREASONS[int(k)]}": int(v)
                                    for k, v in df.loc[never, "TERMREASON"].value_counts().sort_index().items()}
    df = df.loc[~never].copy()
    # EXPID repeats across centuries (e.g. EVER22101 = 1922 and 2022), so rows are keyed on (expid, year).
    key = df["EXPID"].str.strip() + "/" + df["YEAR"].astype(str)
    assert key.is_unique, "expid + year must identify an expedition"

    # 3 + 4. pre-climb features only, decoded to readable values
    nation_counts = df["NATION"].str.strip().value_counts()
    common_nations = set(nation_counts[nation_counts >= RARE_NATION_MIN].index)
    team = pd.to_numeric(df["TOTMEMBERS"], errors="coerce")
    hired = pd.to_numeric(df["TOTHIRED"], errors="coerce")
    # Guide p69: NOHIRED "is needed to indicate that a value of zero in the TOTHIRED field is a
    # true zero, not missing data" -> 0 hired without the NOHIRED flag means "not recorded".
    hired = hired.where(~((hired == 0) & ~df["NOHIRED"].astype(bool)))
    # Oxygen for climbing or sleeping (the supplementary oxygen the book compares). O2USED is the OR
    # of O2CLIMB, O2SLEEP, O2DESCENT and O2MEDICAL; oxygen used only on descent or as medicine is a
    # response to trouble during the climb, so those rows count as 'no' climbing oxygen. O2USED with
    # no sub-flag ("used, details unknown") counts as 'yes'. Neither used nor none -> unknown.
    o2 = {c: df[c].astype(bool) for c in ["O2USED", "O2NONE", "O2CLIMB", "O2SLEEP", "O2DESCENT", "O2MEDICAL"]}
    climb_o2 = o2["O2CLIMB"] | o2["O2SLEEP"] | (o2["O2USED"] & ~o2["O2DESCENT"] & ~o2["O2MEDICAL"])
    oxygen = pd.Series("", index=df.index)
    oxygen[o2["O2NONE"] | (o2["O2USED"] & ~climb_o2)] = "no"
    oxygen[climb_o2] = "yes"
    log["oxygen_only_descent_or_medical_set_to_no"] = int((o2["O2USED"] & ~climb_o2).sum())
    # TOTMEMBERS counts non-hired members (guide p69). 0 is a true count for all-hired teams such
    # as the Sherpa rope-fixing teams (TOTHIRED > 0); otherwise 0 means "not recorded".
    team = team.where((team > 0) | (hired.fillna(0) > 0))

    out = pd.DataFrame({
        "expid": df["EXPID"].str.strip(),
        "peak_id": df["PEAKID"].str.strip(),
        "peak_name": df["PKNAME"].str.strip(),
        # numeric
        "peak_height_m": df["HEIGHTM"].astype(int),
        "year": pd.to_numeric(df["YEAR"], errors="coerce").astype(int),
        "team_size": team.astype("Int64"),
        "hired_staff": hired.astype("Int64"),
        # categorical
        "season": df["SEASON"].map(SEASONS),
        "region": df["REGION"].map(REGIONS),
        "host": df["HOST"].map(HOSTS),
        "nationality": df["NATION"].str.strip().where(df["NATION"].str.strip().isin(common_nations), "other"),
        # yes / no
        "oxygen_used": oxygen,
        "no_hired_staff": df["NOHIRED"].map(_yes_no),
        "commercial_route": df["COMRTE"].map(_yes_no),
        # label
        LABEL: df["SUCCESS1"].map(_yes_no),
    })
    out = out.sort_values(["year", "expid"]).reset_index(drop=True)

    log.update({
        "rows_out": int(len(out)),
        "positives": int((out[LABEL] == POS_VAL).sum()),
        "negatives": int((out[LABEL] != POS_VAL).sum()),
        "year_range": [int(out["year"].min()), int(out["year"].max())],
        "nationality_levels": int(out["nationality"].nunique()),
        "rare_nation_min": RARE_NATION_MIN,
        "missing_cells": {c: int((out[c].isna() | (out[c] == "")).sum()) for c in FEATURES_NUMERIC + FEATURES_CATEGORICAL},
        "leaky_fields_excluded": LEAKY_FIELDS,
    })
    return out, log


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raw", type=Path, default=ROOT / "data" / "raw" / "HIMDATA")
    ap.add_argument("--out", type=Path, default=ROOT / "data" / "himalayan_foldse.csv")
    args = ap.parse_args()

    out, log = build(args.raw)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(args.out, index=False)
    (args.out.with_suffix(".prep_log.json")).write_text(json.dumps(log, indent=2) + "\n")
    print(json.dumps({k: v for k, v in log.items() if k != "leaky_fields_excluded"}, indent=2))
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
