# 2_1_Build_Variables.py: build every variable of the analysis plan, Part 3.
# Reads:  <work_dir>/2_interim_data_steps/phf_loaded.pkl (from 1_1_Load_Data.py);
#         rules from 0_shared/phf_config.py, helpers from 0_shared/phf_stats.py
# Writes: <work_dir>/3_clean_data/phf_clean.pkl, one row per household, wave and
#         implicate: actual deciles, real estate shares, rank gap, log ratio,
#         implied decile, control categories and sample flags
# Prints and reports counts, shares and checks only.

import runpy
from pathlib import Path

import numpy as np
import pandas as pd


# Setup -----------------------------------------------------------------------
SHARED = Path(__file__).resolve().parents[1] / "0_shared"
S = runpy.run_path(str(SHARED / "setup.py"))
C = runpy.run_path(str(SHARED / "phf_config.py"))
T = runpy.run_path(str(SHARED / "phf_stats.py"))
report = S["report"]
HH, IMP = C["HH_ID"], C["IMPLICATE"]
CELL = ["wave", IMP]   # deciles, quantiles and winsorizing are done within these cells

report("", "=== Stage 2_1: build variables")
df = pd.read_pickle(S["require_input"](S["LOADED_DATA_FILE"], "1_1_Load_Data.py"))
rows_in = len(df)
report(f"Read {S['LOADED_DATA_FILE'].name}: {rows_in} rows, waves {sorted(df['wave'].unique().tolist())}")


# Missing codes --------------------------------------------------------------
# Negative codes of survey answers become missing (UG § 6.2). Derived amounts
# keep their sign.
for concept in C["APPLY_MISSING_CODES"]:
    if concept in df.columns:
        is_code = df[concept].isin(C["MISSING_CODES"])
        report(f"missing codes set to missing in {concept}: {int(is_code.sum())} rows")
        df.loc[is_code, concept] = np.nan
df.loc[~df["self_decile"].between(1, 10), "self_decile"] = np.nan

assert df["weight"].notna().all() and (df["weight"] > 0).all(), "weights missing or not positive"
for col in ["net_wealth", "gross_assets", "hmr_value", "other_re_value"]:
    assert df[col].notna().all(), f"{col} has missing values (derived variables should be complete)"
assert (df["hmr_value"] >= 0).all() and (df["other_re_value"] >= 0).all(), "negative real estate value"

no_psu = df["psu"].isna()
df["cluster"] = np.where(no_psu, "hh_" + df[HH].astype(str), "psu_" + df["psu"].astype(str))
report(f"rows without a sample point (clustered by household instead): {int(no_psu.sum())}")


# Imputed self-assessments ------------------------------------------------------
# With a flag variable: imputed if the flag is 2000 or more (UG § 7.2). Without
# one: imputed if the value differs across the implicates of the household.
def varies_across_implicates(col):
    filled = df[col].fillna(-999)   # a missing value counts as a value of its own
    spread = filled.groupby([df["wave"], df[HH]]).transform("nunique")
    return spread > 1


for col in ["self_decile", "self_eur"]:
    flag = f"{col}_fl"
    varies = varies_across_implicates(col)
    if flag in df.columns:
        df[f"{col}_imputed"] = df[flag] >= C["IMPUTED_FLAG_FROM"]
        how = "flag variable"
        # K4: a value flagged as not imputed must be the same in every implicate.
        bad = int((varies & ~df[f"{col}_imputed"]).sum())
        assert bad == 0, (f"K4 failed: {bad} rows of {col} are flagged as not imputed but differ "
                          "across implicates. Check the flag variable's coding.")
    else:
        df[f"{col}_imputed"] = varies
        how = "differs across implicates (no flag variable)"
    n_imp = int(df.loc[df[IMP] == 1, f"{col}_imputed"].sum())
    report(f"{col}: imputed by {how}: {n_imp} households (implicate 1). K4 passed.")

df["self_decile_any"] = df["self_decile"]
df["self_eur_any"] = df["self_eur"].where(df["self_eur"] > 0)
df["decile_ok"] = df["self_decile"].notna() & ~df["self_decile_imputed"]
df["eur_ok"] = (df["self_eur"] > 0) & ~df["self_eur_imputed"]


# Actual position in the wealth distribution ------------------------------------
# Weighted rank of net wealth among all households of the same wave and implicate.
def position_by_cell(values_col):
    out = pd.Series(np.nan, index=df.index)
    for _, idx in df.groupby(CELL).groups.items():
        out.loc[idx] = T["weighted_midrank"](df.loc[idx, values_col], df.loc[idx, "weight"])
    return out


df["pos_actual"] = position_by_cell("net_wealth")
df["dec_actual"] = T["decile_of"](df["pos_actual"])
df["pbin_actual"] = T["bin_of"](df["pos_actual"], C["PERCENTILE_BINS"])

# K3: every decile holds 5 to 15 % of the weighted households in every cell.
shares = df.groupby(CELL + ["dec_actual"])["weight"].sum() / df.groupby(CELL)["weight"].sum()
low, high = C["K3_DECILE_SHARE_RANGE"]
assert shares.between(low, high).all() and shares.groupby(level=CELL).size().eq(10).all(), (
    f"K3 failed: decile shares range from {shares.min():.3f} to {shares.max():.3f}")
report(f"K3 passed: weighted decile shares between {shares.min():.3f} and {shares.max():.3f}")

# Robustness (iii): real estate valued lower, net wealth and deciles again.
for cut in C["HAIRCUTS"]:
    tag = f"h{round(cut * 100)}"
    df[f"nw_{tag}"] = df["net_wealth"] - cut * (df["hmr_value"] + df["other_re_value"])
    pos_cut = position_by_cell(f"nw_{tag}")
    df[f"dec_{tag}"] = T["decile_of"](pos_cut)
    df[f"pbin_{tag}"] = T["bin_of"](pos_cut, C["PERCENTILE_BINS"])

# Implied decile of the own euro estimate in the same cell's distribution.
df["pos_implied"] = np.nan
for _, idx in df.groupby(CELL).groups.items():
    cell = df.loc[idx]
    df.loc[idx, "pos_implied"] = T["position_in"](cell["self_eur_any"], cell["net_wealth"], cell["weight"])
df["dec_implied"] = T["decile_of"](df["pos_implied"])


# Real estate shares ------------------------------------------------------------
has_assets = df["gross_assets"] > 0
df["s_hmr"] = (df["hmr_value"] / df["gross_assets"]).where(has_assets)
df["s_ore"] = (df["other_re_value"] / df["gross_assets"]).where(has_assets)
df["s_re"] = df["s_hmr"] + df["s_ore"]
over_one = df["s_re"] > 1
report(f"real estate share above 1, set to 1: {int((over_one & (df[IMP] == 1)).sum())} households "
       "(implicate 1)")
df.loc[over_one, "s_hmr"] = df.loc[over_one, "s_hmr"] / df.loc[over_one, "s_re"]
df.loc[over_one, "s_ore"] = df.loc[over_one, "s_ore"] / df.loc[over_one, "s_re"]
df.loc[over_one, "s_re"] = 1.0
assert df["s_re"].dropna().between(0, 1).all(), "real estate share outside [0, 1]"
df["owner"] = (df["hmr_value"] > 0).astype(float)
df["mortgage"] = (df["hmr_mortgage"] > 0).astype(float)
df["s_re_x_mortgage"] = df["s_re"] * df["mortgage"]


# Outcomes ----------------------------------------------------------------------
df["gap_rank"] = (df["self_decile"] - df["dec_actual"]).where(df["decile_ok"])
df["gap_rank_any"] = df["self_decile_any"] - df["dec_actual"]
df["gap_level"] = (df["dec_implied"] - df["dec_actual"]).where(df["eur_ok"])
df["gap_dist"] = (df["self_decile"] - df["dec_implied"]).where(df["decile_ok"] & df["eur_ok"])
both = df["gap_rank"].notna() & df["gap_level"].notna() & df["gap_dist"].notna()
assert (df.loc[both, "gap_rank"] == df.loc[both, "gap_level"] + df.loc[both, "gap_dist"]).all(), (
    "rank gap is not the sum of its level and distribution parts")
df["under"] = (df["gap_rank"] < 0).astype(float).where(df["gap_rank"].notna())
df["over"] = (df["gap_rank"] > 0).astype(float).where(df["gap_rank"].notna())
for cut in C["HAIRCUTS"]:
    tag = f"h{round(cut * 100)}"
    df[f"gap_rank_{tag}"] = (df["self_decile"] - df[f"dec_{tag}"]).where(df["decile_ok"])


def winsorized_log_ratio(estimate, base, keep):
    """ln(estimate) - ln(base) where keep, winsorized at weighted quantiles per cell."""
    out = pd.Series(np.nan, index=df.index)
    raw = np.log(df[estimate].where(keep)) - np.log(df[base].where(keep))
    lo_q, hi_q = C["WINSOR_QUANTILES"]
    for _, idx in df.groupby(CELL).groups.items():
        r = raw.loc[idx]
        w = df.loc[idx, "weight"]
        if r.notna().sum() == 0:
            continue
        lo = T["weighted_quantile"](r, w, lo_q)
        hi = T["weighted_quantile"](r, w, hi_q)
        out.loc[idx] = r.clip(lo, hi)
    return out


floor = C["LEVEL_FLOOR_EUR"]
df["log_ratio"] = winsorized_log_ratio("self_eur", "net_wealth", df["eur_ok"] & (df["net_wealth"] >= floor))
df["log_ratio_any"] = winsorized_log_ratio("self_eur_any", "net_wealth",
                                           df["self_eur_any"].notna() & (df["net_wealth"] >= floor))
for f in C["ROBUST_FLOORS_EUR"]:
    keep = df["eur_ok"] & ((df["net_wealth"] > 0) if f == 0 else (df["net_wealth"] >= f))
    df[f"log_ratio_f{f // 1000}k"] = winsorized_log_ratio("self_eur", "net_wealth", keep)
for cut in C["HAIRCUTS"]:
    tag = f"h{round(cut * 100)}"
    df[f"log_ratio_{tag}"] = winsorized_log_ratio("self_eur", f"nw_{tag}",
                                                  df["eur_ok"] & (df[f"nw_{tag}"] >= floor))


# Controls (plan Part 3, Spec 2) --------------------------------------------------
def categories(series, mapper):
    return series.map(mapper).fillna("missing").astype(str)


df["income_pos"] = position_by_cell("income")
df["dec_income"] = T["decile_of"](df["income_pos"])
df["hh_size_cat"] = categories(df["hh_size"], lambda v: str(int(min(v, C["HH_SIZE_CAP"]))) if pd.notna(v) else np.nan)
df["age_cat"] = pd.cut(df["age_fkp"], C["AGE_EDGES"], labels=C["AGE_LABELS"], right=False).astype(str)
df.loc[df["age_fkp"].isna(), "age_cat"] = "missing"
df["old"] = (df["age_fkp"] >= 65).astype(float)
df["s_re_x_old"] = df["s_re"] * df["old"]
df["school_cat"] = categories(df["school_fkp"], C["SCHOOL_GROUPS"])
df["region_cat"] = categories(df["region"], lambda v: str(int(v)) if pd.notna(v) else np.nan)
for name in (["dec_actual", "pbin_actual", "dec_income"]
             + [f"{kind}_h{round(c * 100)}" for c in C["HAIRCUTS"] for kind in ("dec", "pbin")]):
    df[f"{name}_w"] = df["wave"].astype(str) + "_" + df[name].astype(int).astype(str)
for name in ["hh_size_cat", "age_cat", "school_cat", "region_cat"]:
    counts = df.loc[df[IMP] == 1, name].value_counts()
    report(f"{name}: categories {counts.index.tolist()}, households per category "
           f"{counts.tolist()} (implicate 1)")


# Sample flags ----------------------------------------------------------------------
df["has_assets"] = has_assets
df["in_rank"] = df["gap_rank"].notna() & has_assets
df["in_level"] = df["log_ratio"].notna() & has_assets
df["in_both"] = df["in_rank"] & df["gap_level"].notna() & df["gap_dist"].notna()
df["no_answer_decile"] = (~df["decile_ok"]).astype(float)
df["no_answer_eur"] = (~df["eur_ok"]).astype(float)

first = df[df[IMP] == 1]
for wave, g in first.groupby("wave"):
    report(f"wave {wave}: households {len(g)}, with assets {int(g['has_assets'].sum())}, "
           f"rank sample {int(g['in_rank'].sum())}, level sample {int(g['in_level'].sum())}, "
           f"both {int(g['in_both'].sum())}; weighted share of owners "
           f"{T['weighted_mean'](g['owner'], g['weight']):.3f} (implicate 1)")


# Save -------------------------------------------------------------------------------
assert len(df) == rows_in, "building variables changed the number of rows"
S["ensure_dir"](S["CLEAN_DATA_DIR"])
df.to_pickle(S["CLEAN_DATA_FILE"])
report(f"Stage 2_1 done: {len(df)} rows, {df.shape[1]} columns. Wrote {S['CLEAN_DATA_FILE'].name} "
       "to the work folder.")
