# Pipeline map

One row per script. A new script's row comes before its code and is approved first. The
Check is decided before the script first runs on real data (from the plan or the data's
documentation, never from a first run) and is tested in the script (`assert`).

The skeleton's rows below come from the kit's template; each Check is set before its stage
first runs on real data. Main-study scripts read BOP-HH microdata outside the repository and
are run by the authors only, never by Claude (CLAUDE.md).

## Pilot (`analysis/study_1/pilot/`, entry point `run_pilot.py`)

| Script | Does | Reads | Writes | Check |
|---|---|---|---|---|
| 4_scripts/1_1_Load_Data.py | loads the survey export unchanged | 1_raw_data/<export>.csv | 2_interim_data_steps/loaded_data.pkl | to set with the data |
| 4_scripts/2_1_Clean_Data.py | cleans column names, drops empty rows (placeholder) | 2_interim_data_steps/loaded_data.pkl | 3_clean_data/clean_data.pkl | to set with the data |
| 4_scripts/3_1_Analysis.py | describes numeric columns (placeholder for the planned models) | 3_clean_data/clean_data.pkl | 7_objects/results.pkl | to set with the data |
| 4_scripts/4_1_Tables.py | writes the descriptives table (placeholder) | 7_objects/results.pkl | 5_tables/tab_descriptives.tex | to set with the data |
| 4_scripts/5_1_Plots.py | draws a distribution (placeholder) | 3_clean_data/clean_data.pkl | 6_plots/fig_distribution.pdf | to set with the data |

## Main study (`analysis/study_1/main/`, entry point `run_main.py`, authors only)

Data folders lie in `<work_dir>` outside the repository (`0_shared/setup.py`).

| Script | Does | Reads | Writes | Check |
|---|---|---|---|---|
| 4_scripts/1_1_Load_Data.py | stub: stops until our module's data exist | (later) `<work_dir>`/1_raw_data/, `<suf_dir>` | (later) `<work_dir>`/2_interim_data_steps/loaded_data.pkl | to set with the data |
| 4_scripts/2_1_Clean_Data.py | cleans column names, drops empty rows (placeholder) | `<work_dir>`/2_interim_data_steps/loaded_data.pkl | `<work_dir>`/3_clean_data/clean_data.pkl | to set with the data |
| 4_scripts/3_1_Analysis.py | describes numeric columns (placeholder) | `<work_dir>`/3_clean_data/clean_data.pkl | `<work_dir>`/7_objects/results.pkl | to set with the data |
| 4_scripts/4_1_Tables.py | descriptives table (placeholder). Before the first real run: drop Min and Max, they are single respondents' values | `<work_dir>`/7_objects/results.pkl | 5_tables/tab_descriptives.tex | to set with the data |
| 4_scripts/5_1_Plots.py | distribution plot (placeholder) | `<work_dir>`/3_clean_data/clean_data.pkl | 6_plots/fig_distribution.pdf | to set with the data |

## PHF, observational (`analysis/study_2_phf/`, entry point `run_phf.py`, authors only)

Reads the PHF scientific use file from `<phf_dir>`. Data folders lie in `<work_dir>`, both
outside the repository (`0_shared/setup.py`, `config_local.py`). Variable names, waves and
thresholds: `0_shared/phf_config.py`. Plan: `claude/analysis_plan.md` Part 3. The Checks
come from the plan and the PHF documentation (user guide v5.0, codebooks waves 3 and 5,
Monthly Reports April 2019 and April 2023), not from a run.

| Script | Does | Reads | Writes | Check |
|---|---|---|---|---|
| 4_scripts/1_1_Load_Data.py | finds every configured variable in the h, d, m and p files of each wave, reads only those columns, keeps the financially knowledgeable person (pid 1) from m and p, merges per household and implicate | `<phf_dir>`/PHF_SUF_W1-W5_{h,d,m,p}_wave{3,4,5}_v1_0.dta | `<work_dir>`/2_interim_data_steps/phf_loaded.pkl | every variable found (else stop with the list); key unique in each file; impid takes the values 1 to 5; merged rows equal d-file rows; at least one wave with valid `dhi0750` |
| 4_scripts/2_1_Build_Variables.py | missing codes and flags, actual deciles and percentiles, real estate shares, rank gap, log ratio, implied decile, control categories, sample flags | `<work_dir>`/2_interim_data_steps/phf_loaded.pkl | `<work_dir>`/3_clean_data/phf_clean.pkl | K3 (each decile 5 to 15 % of weighted households); K4 (a self-assessment flagged as not imputed is equal across implicates); shares in [0, 1]; rank gap = level part + distribution part exactly |
| 4_scripts/3_1_Analysis.py | K1 and K2, descriptives by decile, the models of Part 3 (primary, secondary, exploratory, robustness), Rubin's rules, Holm | `<work_dir>`/3_clean_data/phf_clean.pkl | `<work_dir>`/7_objects/phf_results.pkl, 5_tables/phf_run_report.txt | K1 (median within 10 % of the published value); K2 (deciles 9 and 10 below 5 % in 2017); every model has 5 implicates |
| 4_scripts/4_1_Tables.py | writes the tables from the aggregates | `<work_dir>`/7_objects/phf_results.pkl | 5_tables/tab_phf_by_decile.tex, 5_tables/tab_phf_housing_gap.tex, 5_tables/appendix/tab_phf_robustness.tex | no cell under the minimum count is shown |
| 4_scripts/5_1_Plots.py | draws the figure from the aggregates | `<work_dir>`/7_objects/phf_results.pkl | 6_plots/fig_phf_gap_by_decile.pdf | no cell under the minimum count is drawn |

`check_pipeline_synthetic.py` (not a stage) copies this study folder without `config_local.py`
into a temporary folder, writes fake PHF-like files with a known housing gap there, runs the
copy and checks that the gap is recovered. It never touches `<phf_dir>`; Claude may run it.
