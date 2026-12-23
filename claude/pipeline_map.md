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
