# run_main.py --------------------------------------------------------------
# Entry point of the main study (our BOP-HH module). Runs every stage of this
# study, in order. Called by analysis/Data_Analysis_Main_File_OPEN_ME_FIRST.py,
# or on its own, from the project root:
#   uv run python analysis/study_1/main/run_main.py
# It reads BOP-HH microdata from folders outside the repository
# (config_local.py). Only the authors run it, on their own machines; Claude
# never does (CLAUDE.md). Scripts print and save aggregates only.

import runpy
from pathlib import Path


# Folders -------------------------------------------------------------------
STUDY = Path(__file__).resolve().parent
SCRIPTS = STUDY / "4_scripts"


# Study setup ---------------------------------------------------------------
# Stops at once if config_local.py is missing or names a folder inside the
# repository.
runpy.run_path(str(STUDY / "0_shared" / "setup.py"))


# The stages, in order ------------------------------------------------------
STAGES = [
    "1_1_Load_Data.py",   # <work_dir>/1_raw_data/, <suf_dir> -> <work_dir>/2_interim_data_steps/
    "2_1_Clean_Data.py",  # <work_dir>/2_interim_data_steps/  -> <work_dir>/3_clean_data/
    "3_1_Analysis.py",    # <work_dir>/3_clean_data/          -> <work_dir>/7_objects/
    "4_1_Tables.py",      # <work_dir>/7_objects/             -> 5_tables/
    "5_1_Plots.py",       # <work_dir>/3_clean_data/          -> 6_plots/
]

for stage in STAGES:
    print(f"--- main: {stage}")
    runpy.run_path(str(SCRIPTS / stage), run_name="__main__")
print("--- Main study finished.")
