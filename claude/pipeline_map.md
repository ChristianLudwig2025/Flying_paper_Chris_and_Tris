# Pipeline map

One row per script. A new script's row comes before its code. The Check is decided before the
script first runs and is tested in the script (`assert`).

Planned stages (folders are created with their first script):

| Folder | Does | Reads microdata? |
|---|---|---|
| `Codes/0_setup/` | paths and settings (`config.py`), shared helpers | no |
| `Codes/1_design/` | power simulation, randomization checks for the proposal | only if calibrated on existing waves |
| `Codes/2_build/` | load SUF waves, build the analysis data in `BOPHH_WORK_DIR` | yes |
| `Codes/3_main/` | pre-registered main estimates | yes |
| `Codes/4_robustness/` | robustness and heterogeneity from the analysis plan | yes |
| `Codes/5_output/` | tables and figures into `Latex-Dateien/` | no (reads saved aggregates) |
| `Codes/9_checks/` | one-off checks | depends |

Scripts that read microdata are run by Christian or Tristan, never by Claude (CLAUDE.md).

| Script | Does | Reads | Writes | Check |
|---|---|---|---|---|
| | | | | |
