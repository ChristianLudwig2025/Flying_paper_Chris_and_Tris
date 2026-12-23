# run_pilot.py -------------------------------------------------------------
# Entry point of the student pilot (vignette experiment in Tristan's tutorial).
# Runs every stage of this study, in order. Later stages read what earlier
# ones wrote, so after a change, run this file again rather than only the
# script you edited. Called by analysis/Data_Analysis_Main_File_OPEN_ME_FIRST.py,
# or on its own, from the project root:
#   uv run python analysis/study_1/pilot/run_pilot.py

import runpy
from pathlib import Path


# Folders -------------------------------------------------------------------
# The study folder is this file's own folder, wherever Python was started.
STUDY = Path(__file__).resolve().parent
SCRIPTS = STUDY / "4_scripts"


# Study setup ---------------------------------------------------------------
# Every stage runs the setup itself too; running it here first stops the
# study before any stage if the setup has an error.
runpy.run_path(str(STUDY / "0_shared" / "setup.py"))


# The stages, in order ------------------------------------------------------
STAGES = [
    "1_1_Load_Data.py",   # 1_raw_data/            -> 2_interim_data_steps/
    "2_1_Clean_Data.py",  # 2_interim_data_steps/  -> 3_clean_data/
    "3_1_Analysis.py",    # 3_clean_data/          -> 7_objects/
    "4_1_Tables.py",      # 7_objects/             -> 5_tables/
    "5_1_Plots.py",       # 3_clean_data/          -> 6_plots/
]

for stage in STAGES:
    print(f"--- pilot: {stage}")
    runpy.run_path(str(SCRIPTS / stage), run_name="__main__")
print("--- Pilot finished.")
