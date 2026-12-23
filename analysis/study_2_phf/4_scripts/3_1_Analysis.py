# 3_1_Analysis.py: checks K1 and K2, descriptives and every model of the plan (Part 3).
# Reads:  <work_dir>/3_clean_data/phf_clean.pkl (from 2_1_Build_Variables.py);
#         rules from 0_shared/phf_config.py, helpers from 0_shared/phf_stats.py
# Writes: <work_dir>/7_objects/phf_results.pkl (aggregates only: estimates, cell
#         means, counts), and appends every number to 5_tables/phf_run_report.txt
# Each model is estimated once per implicate (WLS, SE clustered by sample point)
# and combined with Rubin's rules.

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
IMP = C["IMPLICATE"]
M = C["N_IMPLICATES"]
MIN_CELL = C["MIN_CELL"]
CONTROLS = ["dec_income_w", "hh_size_cat", "age_cat", "school_cat", "region_cat"]

report("", "=== Stage 3_1: checks, descriptives, models")
df = pd.read_pickle(S["require_input"](S["CLEAN_DATA_FILE"], "2_1_Build_Variables.py"))
waves = sorted(df["wave"].unique().tolist())
report(f"Read {S['CLEAN_DATA_FILE'].name}: {len(df)} rows, waves {waves}")


def over_implicates(func):
    """Apply func to each implicate's rows and return the list of results."""
    return [func(df[df[IMP] == m]) for m in range(1, M + 1)]


# K1: weighted median net wealth against the published value -------------------
checks = {"K1": [], "K2": {}, "medians_by_tenure": {}}
for wave, (published, source) in C["BENCHMARK_MEDIAN_NET_WEALTH"].items():
    if wave not in waves:
        continue
    medians = over_implicates(lambda g: T["weighted_quantile"](
        g.loc[g["wave"] == wave, "net_wealth"], g.loc[g["wave"] == wave, "weight"], 0.5))
    ours = float(np.mean(medians))
    deviation = ours / published - 1
    checks["K1"].append({"wave": wave, "published": published, "ours": ours,
                         "deviation": deviation, "source": source})
    report(f"K1 wave {wave}: weighted median net wealth {ours:,.0f} EUR, published "
           f"{published:,} EUR ({source}), deviation {deviation:+.1%}")
    assert abs(deviation) <= C["K1_TOLERANCE"], (
        f"K1 failed in wave {wave}: deviation {deviation:+.1%} exceeds "
        f"{C['K1_TOLERANCE']:.0%}. Check the weight, the implicates and the missing codes.")
    for label, is_owner in (("owners", 1.0), ("renters", 0.0)):
        med = np.mean(over_implicates(lambda g: T["weighted_quantile"](
            g.loc[(g["wave"] == wave) & (g["owner"] == is_owner), "net_wealth"],
            g.loc[(g["wave"] == wave) & (g["owner"] == is_owner), "weight"], 0.5)))
        checks["medians_by_tenure"][(wave, label)] = float(med)
        report(f"    wave {wave}, {label} (main residence owned or not): median {med:,.0f} EUR "
               "(MB19 for 2017: owners 277,000, renters about 10,400; for information)")
if not checks["K1"]:
    report("K1: no wave with a published benchmark in the data, check skipped")


# K2: coding of the decile question --------------------------------------------
if C["K2_WAVE"] in waves:
    def distribution(g, col):
        g = g[(g["wave"] == C["K2_WAVE"]) & g[col].notna()]
        return g.groupby(g[col].astype(int))["weight"].sum() / g["weight"].sum()

    dist_any = pd.concat(over_implicates(lambda g: distribution(g, "self_decile_any")), axis=1).mean(axis=1)
    dist_ok = pd.concat(over_implicates(lambda g: distribution(g.loc[g["decile_ok"]], "self_decile")),
                        axis=1).mean(axis=1)
    top2 = float(dist_any.reindex([9, 10]).fillna(0).sum())
    bottom2 = float(dist_any.reindex([1, 2]).fillna(0).sum())
    checks["K2"] = {"top2": top2, "bottom2": bottom2, "dist_any": dist_any, "dist_ok": dist_ok}
    report(f"K2 wave {C['K2_WAVE']}: weighted share placing itself in deciles 9-10: {top2:.3f}, "
           f"in deciles 1-2: {bottom2:.3f} (MB19: under 3 % in 9-10)")
    report("    distribution 1..10, all answers:  "
           + " ".join(f"{dist_any.get(d, 0):.3f}" for d in range(1, 11)))
    report("    distribution 1..10, not imputed:  "
           + " ".join(f"{dist_ok.get(d, 0):.3f}" for d in range(1, 11)))
    assert top2 < C["K2_TOP2_MAX"], (
        f"K2 failed: {top2:.1%} in deciles 9-10 (expected under {C['K2_TOP2_MAX']:.0%}). "
        f"Share in 1-2: {bottom2:.1%}. Is dhi0750 coded the other way round?")
else:
    report(f"K2: wave {C['K2_WAVE']} not in the data, check skipped")


# Descriptives by actual decile, pooled over waves ---------------------------------
def decile_table(g):
    rows = []
    for d in range(1, 11):
        c = g[g["dec_actual"] == d]
        a = c[c["has_assets"]]
        r = c[c["in_rank"]]
        lv = c[c["in_level"]]
        rows.append({
            "decile": d,
            "n_all": len(c), "n_rank": len(r), "n_level": len(lv),
            "owners": T["weighted_mean"](c["owner"], c["weight"]) if len(c) else np.nan,
            "s_re": T["weighted_mean"](a["s_re"], a["weight"]) if len(a) else np.nan,
            "self_decile": T["weighted_mean"](r["self_decile"], r["weight"]) if len(r) else np.nan,
            "gap_rank": T["weighted_mean"](r["gap_rank"], r["weight"]) if len(r) else np.nan,
            "under": T["weighted_mean"](r["under"], r["weight"]) if len(r) else np.nan,
            "log_ratio": T["weighted_mean"](lv["log_ratio"], lv["weight"]) if len(lv) else np.nan,
        })
    return pd.DataFrame(rows).set_index("decile")


by_decile = sum(over_implicates(decile_table)) / M
by_decile.loc[by_decile["n_all"] < MIN_CELL, ["owners", "s_re"]] = np.nan
by_decile.loc[by_decile["n_rank"] < MIN_CELL, ["self_decile", "gap_rank", "under"]] = np.nan
by_decile.loc[by_decile["n_level"] < MIN_CELL, ["log_ratio"]] = np.nan
for n_col in ["n_all", "n_rank", "n_level"]:   # small counts are not shown either
    by_decile.loc[(by_decile[n_col] > 0) & (by_decile[n_col] < MIN_CELL), n_col] = np.nan
report("By actual decile (weighted, mean over implicates; cells under the minimum count blank):")
for line in by_decile.round(3).to_string().splitlines():
    report("    " + line)


# Mean rank gap by decile, owners and renters (for the figure) ---------------------
def cell_means(g):
    g = g[g["in_rank"]]
    cell = g["dec_actual"].astype(int).astype(str) + "_" + g["owner"].astype(int).astype(str)
    X = pd.get_dummies(cell, dtype=float)
    params, cov, _, _ = T["fit_wls_cluster"](g["gap_rank"], X, g["weight"], g["cluster"])
    counts = cell.value_counts()
    return {c: (params[c], cov.loc[c, c], counts[c]) for c in X.columns}


per_imp = over_implicates(cell_means)
gap_cells = []
for c in sorted(set().union(*per_imp)):
    present = [r[c] for r in per_imp if c in r]
    n = float(np.mean([p[2] for p in present]))
    res = T["rubin"]([p[0] for p in present], [p[1] for p in present])
    decile, owner = (int(x) for x in c.split("_"))
    gap_cells.append({"decile": decile, "owner": owner, "n": n, "suppressed": n < MIN_CELL or len(present) < M,
                      "est": res["est"], "ci_lo": res["ci_lo"], "ci_hi": res["ci_hi"]})
gap_cells = pd.DataFrame(gap_cells).sort_values(["owner", "decile"]).reset_index(drop=True)
gap_cells.loc[gap_cells["suppressed"], ["est", "ci_lo", "ci_hi", "n"]] = np.nan
report("Mean rank gap by decile and ownership (95 % CI; blank = under the minimum count):")
for line in gap_cells.round(3).to_string(index=False).splitlines():
    report("    " + line)


# The models ---------------------------------------------------------------------
def spec(name, family, label, outcome, x, *, fe="pbin_actual_w", controls=True, weighted=True,
         sample=None, quantities=None, wave=None):
    return {"name": name, "family": family, "label": label, "outcome": outcome, "x": x, "fe": fe,
            "controls": controls, "weighted": weighted, "sample": sample, "wave": wave,
            "quantities": quantities or {x[0]: {x[0]: 1.0}}}


INTERACTION = lambda a, b: {f"{a}_x_{b}": {f"{a}_x_{b}": 1.0}}
SPECS = [
    # Primary (Holm over the two)
    spec("H1a", "primary", "Rank gap on real estate share, Spec 2", "gap_rank", ["s_re"]),
    spec("H1b", "primary", "Log ratio on real estate share, Spec 2", "log_ratio", ["s_re"]),
    # Secondary (Holm over the four)
    spec("S1a", "secondary", "Rank gap on owner", "gap_rank", ["owner"]),
    spec("S1b", "secondary", "Log ratio on owner", "log_ratio", ["owner"]),
    spec("S2", "secondary", "Log ratio: main residence minus other real estate", "log_ratio",
         ["s_hmr", "s_ore"], quantities={"s_hmr_minus_s_ore": {"s_hmr": 1.0, "s_ore": -1.0},
                                         "s_hmr": {"s_hmr": 1.0}, "s_ore": {"s_ore": 1.0}}),
    spec("S3", "secondary", "Level part of the rank gap", "gap_level", ["s_re"], sample="in_both"),
    # Exploratory
    spec("E1", "exploratory", "Distribution part of the rank gap", "gap_dist", ["s_re"], sample="in_both"),
    spec("E2a", "exploratory", "Rank gap: share x mortgage", "gap_rank", ["s_re", "mortgage", "s_re_x_mortgage"],
         quantities=INTERACTION("s_re", "mortgage") | {"s_re": {"s_re": 1.0}}),
    spec("E2b", "exploratory", "Log ratio: share x mortgage", "log_ratio", ["s_re", "mortgage", "s_re_x_mortgage"],
         quantities=INTERACTION("s_re", "mortgage") | {"s_re": {"s_re": 1.0}}),
    spec("E4a", "exploratory", "Places itself too low (0/1)", "under", ["s_re"]),
    spec("E4b", "exploratory", "Places itself too high (0/1)", "over", ["s_re"]),
    spec("E5a", "exploratory", "No valid decile answer (0/1)", "no_answer_decile", ["s_re"], sample="has_assets"),
    spec("E5b", "exploratory", "No valid euro estimate (0/1)", "no_answer_eur", ["s_re"], sample="has_assets"),
    spec("E6a", "exploratory", "Rank gap: share x age 65+", "gap_rank", ["s_re", "old", "s_re_x_old"],
         quantities=INTERACTION("s_re", "old") | {"s_re": {"s_re": 1.0}}),
    spec("E6b", "exploratory", "Log ratio: share x age 65+", "log_ratio", ["s_re", "old", "s_re_x_old"],
         quantities=INTERACTION("s_re", "old") | {"s_re": {"s_re": 1.0}}),
    # Robustness (i) to (vi)
    spec("R1a", "robustness", "(i) Rank gap, Spec 1", "gap_rank", ["s_re"], controls=False),
    spec("R1b", "robustness", "(i) Log ratio, Spec 1", "log_ratio", ["s_re"], controls=False),
    spec("R2a", "robustness", "(ii) Rank gap, decile instead of percentile-bin fixed effects", "gap_rank",
         ["s_re"], fe="dec_actual_w"),
    spec("R2b", "robustness", "(ii) Log ratio, decile instead of percentile-bin fixed effects", "log_ratio",
         ["s_re"], fe="dec_actual_w"),
]
for cut in C["HAIRCUTS"]:
    tag = f"h{round(cut * 100)}"
    SPECS += [
        spec(f"R3a_{tag}", "robustness", f"(iii) Rank gap, real estate -{round(cut * 100)} %",
             f"gap_rank_{tag}", ["s_re"], fe=f"pbin_{tag}_w"),
        spec(f"R3b_{tag}", "robustness", f"(iii) Log ratio, real estate -{round(cut * 100)} %",
             f"log_ratio_{tag}", ["s_re"], fe=f"pbin_{tag}_w"),
    ]
for f in C["ROBUST_FLOORS_EUR"]:
    floor_label = "net wealth > 0" if f == 0 else f"net wealth >= {f:,}"
    SPECS.append(spec(f"R4_f{f // 1000}k", "robustness", f"(iv) Log ratio, {floor_label}",
                      f"log_ratio_f{f // 1000}k", ["s_re"]))
SPECS += [
    spec("R5a", "robustness", "(v) Rank gap, imputed answers included", "gap_rank_any", ["s_re"]),
    spec("R5b", "robustness", "(v) Log ratio, imputed answers included", "log_ratio_any", ["s_re"]),
    spec("R6a", "robustness", "(vi) Rank gap, unweighted", "gap_rank", ["s_re"], weighted=False),
    spec("R6b", "robustness", "(vi) Log ratio, unweighted", "log_ratio", ["s_re"], weighted=False),
]
if len(waves) > 1:
    for wave in waves:
        SPECS += [
            spec(f"E3a_w{wave}", "exploratory", f"Rank gap, wave {wave} only", "gap_rank", ["s_re"], wave=wave),
            spec(f"E3b_w{wave}", "exploratory", f"Log ratio, wave {wave} only", "log_ratio", ["s_re"], wave=wave),
        ]


def run(sp):
    """Estimate one spec in every implicate and combine with Rubin's rules."""
    per_imp = {q: ([], []) for q in sp["quantities"]}
    nobs, clusters = [], []
    for m in range(1, M + 1):
        g = df[df[IMP] == m]
        if sp["wave"] is not None:
            g = g[g["wave"] == sp["wave"]]
        keep = g[sp["sample"]] if sp["sample"] else (g[sp["outcome"]].notna() & g["has_assets"])
        g = g[keep]
        assert g[[sp["outcome"]] + sp["x"]].notna().all().all(), (
            f"{sp['name']}: missing values in the estimation sample")
        X = T["design_matrix"](g, sp["x"], [sp["fe"]] + (CONTROLS if sp["controls"] else []))
        w = g["weight"] if sp["weighted"] else pd.Series(1.0, index=g.index)
        params, cov, n, ncl = T["fit_wls_cluster"](g[sp["outcome"]], X, w, g["cluster"])
        for q, combo in sp["quantities"].items():
            c = pd.Series(0.0, index=params.index)
            for var, weight in combo.items():
                c[var] = weight
            per_imp[q][0].append(float(c @ params))
            per_imp[q][1].append(float(c @ cov @ c))
        nobs.append(n)
        clusters.append(ncl)
    rows = []
    for q, (est, var) in per_imp.items():
        res = T["rubin"](est, var)
        assert res["m"] == M, f"{sp['name']}: {res['m']} implicates instead of {M}"
        rows.append({"name": sp["name"], "family": sp["family"], "label": sp["label"],
                     "outcome": sp["outcome"], "quantity": q, "controls": sp["controls"],
                     "fe": sp["fe"], "weighted": sp["weighted"], "wave": sp["wave"],
                     "n": float(np.mean(nobs)), "clusters": float(np.mean(clusters)), **res})
    return rows


models = pd.DataFrame([row for sp in SPECS for row in run(sp)])


# Multiple testing --------------------------------------------------------------
TESTED = {"H1a": "s_re", "H1b": "s_re", "S1a": "owner", "S1b": "owner",
          "S2": "s_hmr_minus_s_ore", "S3": "s_re"}
models["p_holm"] = np.nan
for family in ("primary", "secondary"):
    sel = models[(models["family"] == family) & (models["quantity"] == models["name"].map(TESTED))]
    adjusted = T["holm"](dict(zip(sel.index, sel["p"])))
    for idx, p in adjusted.items():
        models.loc[idx, "p_holm"] = p


# Report ---------------------------------------------------------------------------
def fmt(row):
    holm = f", Holm p {row['p_holm']:.3f}" if pd.notna(row["p_holm"]) else ""
    return (f"{row['name']:<9} {row['label']} [{row['quantity']}]: {row['est']:+.3f} "
            f"(SE {row['se']:.3f}), p {row['p']:.3f}{holm}, 95% CI [{row['ci_lo']:+.3f}, "
            f"{row['ci_hi']:+.3f}], MDE {row['mde']:.3f}, households {row['n']:.0f}, "
            f"clusters {row['clusters']:.0f}, FMI {row['fmi']:.2f}")


for family in ("primary", "secondary", "exploratory", "robustness"):
    report(f"Models, {family}:")
    for _, row in models[models["family"] == family].iterrows():
        report("    " + fmt(row))

# Criteria of the plan (Part 3)
h1 = models[models["name"].isin(["H1a", "H1b"]) & (models["quantity"] == "s_re")].set_index("name")
supported = (((h1["est"] < 0) & (h1["p_holm"] < 0.05)).any() and (h1["est"] < 0).all())
no_gap = all(h1.loc[n, "est"] >= 0 for n in h1.index) or all(
    h1.loc[n, "ci_lo"] > C["SMALLEST_GAP"][h1.loc[n, "outcome"]] for n in h1.index)
verdict = ("H1 supported" if supported else
           "no housing gap (criterion met)" if no_gap else "inconclusive (neither criterion met)")
report(f"Criteria (plan Part 3): {verdict}")


# Save ----------------------------------------------------------------------------
results = {"waves": waves, "min_cell": MIN_CELL, "checks": checks, "by_decile": by_decile,
           "gap_cells": gap_cells, "models": models, "verdict": verdict,
           "settings": {"level_floor": C["LEVEL_FLOOR_EUR"], "n_implicates": M}}
S["ensure_dir"](S["OBJECTS_DIR"])
pd.to_pickle(results, S["RESULTS_FILE"])
report(f"Stage 3_1 done: {len(SPECS)} models, {len(models)} estimates. Wrote "
       f"{S['RESULTS_FILE'].name} to the work folder; all numbers are in {S['RUN_REPORT_FILE'].name}.")
