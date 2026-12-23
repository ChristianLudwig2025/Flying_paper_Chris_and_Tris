# 4_1_Tables.py: write the PHF tables from the aggregates.
# Reads:  <work_dir>/7_objects/phf_results.pkl (from 3_1_Analysis.py); helpers
#         from 0_shared/phf_stats.py (stars)
# Writes: 5_tables/tab_phf_by_decile.tex, 5_tables/tab_phf_housing_gap.tex,
#         5_tables/appendix/tab_phf_robustness.tex
# Packages the tables need (all in the Overleaf preamble): booktabs,
# threeparttable, adjustbox.

import math
import runpy
from pathlib import Path

import pandas as pd


# Setup -----------------------------------------------------------------------
SHARED = Path(__file__).resolve().parents[1] / "0_shared"
S = runpy.run_path(str(SHARED / "setup.py"))
T = runpy.run_path(str(SHARED / "phf_stats.py"))
report = S["report"]

report("", "=== Stage 4_1: tables")
R = pd.read_pickle(S["require_input"](S["RESULTS_FILE"], "3_1_Analysis.py"))
models, by_decile = R["models"], R["by_decile"]
wave_years = {3: 2017, 4: 2021, 5: 2023}
waves_text = ", ".join(str(wave_years.get(w, w)) for w in R["waves"])
min_cell = R["min_cell"]
floor_text = f"{R['settings']['level_floor']:,}".replace(",", "{,}")


def num(x, digits=2):
    """Number for a table cell; blank cells (suppressed or missing) become '--'."""
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "--"
    return f"{x:.{digits}f}".replace("-", "$-$")


def write(path, text):
    S["ensure_dir"](path.parent)
    path.write_text(text, encoding="utf-8")
    assert path.stat().st_size > 0, f"{path.name} came out empty"
    report(f"Wrote {path.relative_to(S['STUDY']).as_posix()}")


def get(name, quantity):
    row = models[(models["name"] == name) & (models["quantity"] == quantity)]
    assert len(row) == 1, f"expected one estimate for {name} [{quantity}], found {len(row)}"
    return row.iloc[0]


# Table 1: by actual decile ------------------------------------------------------
lines = []
for d, row in by_decile.iterrows():
    n_rank = row["n_rank"]
    lines.append(" & ".join([
        str(d), num(100 * row["owners"], 0), num(100 * row["s_re"], 0), num(row["self_decile"]),
        num(row["gap_rank"]), num(100 * row["under"], 0), num(row["log_ratio"]),
        f"{n_rank:,.0f}".replace(",", "{,}") if n_rank >= min_cell else "--",   # NaN -> "--"
    ]) + r" \\")
tab1 = rf"""\begin{{table}}[htbp]
\centering
\caption{{Self-assessed and actual wealth position by actual net wealth decile}}
\label{{tab:phf_by_decile}}
\begin{{adjustbox}}{{max width=\linewidth}}
\begin{{threeparttable}}
\begin{{tabular}}{{lrrrrrrr}}
\toprule
Actual & Owners & Real estate & Self-placed & Rank & Too low & Log & Households \\
decile & (\%) & share (\%) & decile & gap & (\%) & ratio & \\
\midrule
{chr(10).join(lines)}
\bottomrule
\end{{tabular}}
\begin{{tablenotes}}\footnotesize
\item \textit{{Notes:}} Panel on Household Finances, waves {waves_text}, households weighted
with the survey weight, means over the five implicates. Actual decile: weighted rank of net
wealth among all households of the same wave. Owners: share of households owning their main
residence. Real estate share: main residence and other real estate in percent of gross
assets, households with positive gross assets. Self-placed decile: answer to ``what section
of Germany's wealth distribution do you think your household is in?'' (1 to 10). Rank gap:
self-placed minus actual decile, negative values mean the household places itself too low.
Too low: share with a negative rank gap. Log ratio: log of the household's own estimate of
its net wealth minus log of its measured net wealth, households with net wealth of at least
{floor_text} EUR, winsorized at the 1st and 99th weighted percentiles. Self-assessments
imputed by the PHF are left out. Households: mean number with a valid self-placement.
Cells with fewer than {min_cell} households are not shown (--).
\end{{tablenotes}}
\end{{threeparttable}}
\end{{adjustbox}}
\end{{table}}
"""
write(S["TABLES_DIR"] / "tab_phf_by_decile.tex", tab1)


# Table 2: the primary models ----------------------------------------------------------
cols = [get("R1a", "s_re"), get("H1a", "s_re"), get("R1b", "s_re"), get("H1b", "s_re")]
coef = " & ".join(f"{num(c['est'])}{T['stars'](c['p'])}" for c in cols)
se = " & ".join(f"({num(c['se'])})" for c in cols)
holm = " & ".join("" if pd.isna(c["p_holm"]) else num(c["p_holm"], 3) for c in cols)
mde = " & ".join(num(c["mde"]) for c in cols)
n = " & ".join(f"{c['n']:,.0f}".replace(",", "{,}") for c in cols)
tab2 = rf"""\begin{{table}}[htbp]
\centering
\caption{{Real estate share and the underestimation of own wealth}}
\label{{tab:phf_housing_gap}}
\begin{{threeparttable}}
\begin{{tabular}}{{lcccc}}
\toprule
 & \multicolumn{{2}}{{c}}{{Rank gap}} & \multicolumn{{2}}{{c}}{{Log ratio}} \\
\cmidrule(lr){{2-3}} \cmidrule(lr){{4-5}}
 & (1) & (2) & (3) & (4) \\
\midrule
Real estate share & {coef} \\
 & {se} \\
Holm-adjusted $p$ & {holm} \\
Minimum detectable effect & {mde} \\
\midrule
Net wealth percentile bin $\times$ wave fixed effects & Yes & Yes & Yes & Yes \\
Controls & No & Yes & No & Yes \\
Households & {n} \\
\bottomrule
\end{{tabular}}
\begin{{tablenotes}}\footnotesize
\item \textit{{Notes:}} Panel on Household Finances, waves {waves_text}. Weighted least squares
with the survey weight, one regression per implicate, combined with Rubin's rules. Standard
errors clustered by sample point in parentheses. Real estate share: main residence and other
real estate as a share of gross assets (0 to 1). Rank gap: self-placed minus actual net
wealth decile (from $-9$ to 9). Log ratio: log of the household's own estimate of its net
wealth minus log of its measured net wealth (households with net wealth of at least
{floor_text} EUR, winsorized at the 1st and 99th weighted percentiles). Controls: income
decile by wave, household size, age group, school degree of the financially knowledgeable
person, and region, each with a category for missing values. Percentile bins: 50 bins of two
percentage points of the weighted net wealth distribution of each wave. Columns (2) and (4) are the
pre-specified primary tests, Holm-adjusted over these two. Minimum detectable effect:
2.8 times the standard error (5 \% two-sided test, 80 \% power).
* $p<0.1$, ** $p<0.05$, *** $p<0.01$ (unadjusted).
\end{{tablenotes}}
\end{{threeparttable}}
\end{{table}}
"""
write(S["TABLES_DIR"] / "tab_phf_housing_gap.tex", tab2)


# Appendix table: secondary, exploratory, robustness ---------------------------------------
OUTCOME_LABEL = {"gap_rank": "Rank gap", "log_ratio": "Log ratio", "gap_level": "Level part",
                 "gap_dist": "Distribution part", "under": "Too low", "over": "Too high",
                 "no_answer_decile": "No decile answer", "no_answer_eur": "No euro answer"}
QUANTITY_LABEL = {"s_re": "Real estate share", "owner": "Owner", "s_hmr": "Main residence share",
                  "s_ore": "Other real estate share", "s_hmr_minus_s_ore": "Main residence minus other",
                  "s_re_x_mortgage": "Share $\\times$ mortgage", "s_re_x_old": "Share $\\times$ age 65+"}


def outcome_label(outcome):
    for key, label in OUTCOME_LABEL.items():
        if outcome == key or outcome.startswith(key + "_"):
            return label
    return outcome


panels = [("A", "Secondary tests (Holm-adjusted within the panel)", "secondary"),
          ("B", "Exploratory analyses (no adjustment)", "exploratory"),
          ("C", "Robustness of the primary tests (Spec 2 unless stated)", "robustness")]
body = []
for letter, title, family in panels:
    body.append(rf"\multicolumn{{7}}{{l}}{{\textit{{Panel {letter}: {title}}}}} \\")
    for _, r in models[models["family"] == family].iterrows():
        label = r["label"].replace("%", r"\%").replace(">=", r"$\geq$").replace(">", "$>$")
        code = r["name"].replace("_", r"\_")   # model codes like E3a_w3 contain underscores
        body.append(" & ".join([
            f"{code}: {label}", QUANTITY_LABEL.get(r["quantity"], r["quantity"]),
            f"{num(r['est'])}{T['stars'](r['p'])}", num(r["se"]), num(r["p"], 3),
            "" if pd.isna(r["p_holm"]) else num(r["p_holm"], 3),
            f"{r['n']:,.0f}".replace(",", "{,}"),
        ]) + r" \\")
    body.append(r"\midrule")
body = body[:-1]
tab3 = rf"""\begin{{table}}[htbp]
\centering
\caption{{Secondary tests, exploratory analyses and robustness}}
\label{{tab:phf_robustness}}
\begin{{adjustbox}}{{max width=\linewidth}}
\begin{{threeparttable}}
\footnotesize
\begin{{tabular}}{{llrrrrr}}
\toprule
Model & Coefficient & Estimate & SE & $p$ & Holm $p$ & Households \\
\midrule
{chr(10).join(body)}
\bottomrule
\end{{tabular}}
\begin{{tablenotes}}\footnotesize
\item \textit{{Notes:}} Panel on Household Finances, waves {waves_text}. Same estimation as in
Table~\ref{{tab:phf_housing_gap}}: weighted least squares per implicate, Rubin's rules,
standard errors clustered by sample point. Model codes follow the analysis plan. Level part:
implied decile of the household's own euro estimate minus actual decile. Distribution part:
self-placed minus implied decile (the two parts add up to the rank gap). Too low, too high,
no decile answer and no euro answer are 0/1 outcomes (linear probability models). Real
estate valued lower: net wealth, deciles and log ratio computed again with real estate
reduced by the stated percentage. * $p<0.1$, ** $p<0.05$, *** $p<0.01$ (unadjusted).
\end{{tablenotes}}
\end{{threeparttable}}
\end{{adjustbox}}
\end{{table}}
"""
write(S["TABLES_DIR"] / "appendix" / "tab_phf_robustness.tex", tab3)
report("Stage 4_1 done.")
