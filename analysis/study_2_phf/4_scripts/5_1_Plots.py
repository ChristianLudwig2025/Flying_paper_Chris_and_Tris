# 5_1_Plots.py: draw the PHF figure from the aggregates.
# Reads:  <work_dir>/7_objects/phf_results.pkl (from 3_1_Analysis.py): cell means
#         of the rank gap by actual decile and ownership, with 95 % CIs; cells
#         under the minimum count are already blank there
# Writes: 6_plots/fig_phf_gap_by_decile.pdf

import runpy
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


# Setup -----------------------------------------------------------------------
SHARED = Path(__file__).resolve().parents[1] / "0_shared"
S = runpy.run_path(str(SHARED / "setup.py"))
report = S["report"]

report("", "=== Stage 5_1: plots")
R = pd.read_pickle(S["require_input"](S["RESULTS_FILE"], "3_1_Analysis.py"))
cells = R["gap_cells"]
assert cells.loc[cells["suppressed"], "est"].isna().all(), "a suppressed cell still has a value"


# Mean rank gap by actual decile, owners and renters ---------------------------------
fig, ax = plt.subplots(figsize=(6.3, 3.6))
styles = {0: ("Renters", "#4C72B0", "o", -0.12), 1: ("Owners of their main residence", "#C44E52", "s", 0.12)}
for owner, (label, color, marker, shift) in styles.items():
    c = cells[(cells["owner"] == owner) & cells["est"].notna()]
    ax.errorbar(c["decile"] + shift, c["est"],
                yerr=[c["est"] - c["ci_lo"], c["ci_hi"] - c["est"]],
                fmt=marker + "-", color=color, label=label, capsize=2, markersize=4, linewidth=1)
ax.axhline(0, color="grey", linewidth=0.8)
ax.set_xticks(range(1, 11))
ax.set_xlabel("Actual net wealth decile")
ax.set_ylabel("Self-placed minus actual decile")
ax.legend(frameon=False, fontsize=8)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()

out = S["ensure_dir"](S["PLOTS_DIR"]) / "fig_phf_gap_by_decile.pdf"
fig.savefig(out)
plt.close(fig)
assert out.stat().st_size > 0, "the figure came out empty"
report(f"Wrote {out.relative_to(S['STUDY']).as_posix()} "
       f"({int(cells['est'].notna().sum())} of {len(cells)} cells drawn)")
report("Stage 5_1 done.")
