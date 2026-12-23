# run_phf.py ---------------------------------------------------------------
# Entry point of the PHF study (observational evidence, analysis plan Part 3).
# Runs every stage, in order. Called by analysis/Data_Analysis_Main_File_OPEN_ME_FIRST.py,
# or on its own, from the project root:
#   uv run python analysis/study_2_phf/run_phf.py
# It reads the PHF scientific use file from a folder outside the repository
# (config_local.py). Only the authors run it, on their own machines; Claude
# never does (CLAUDE.md). Scripts print and save aggregates only. Everything
# they print is also collected in 5_tables/phf_run_report.txt, the file to share.

import runpy
from pathlib import Path


# Folders -------------------------------------------------------------------
STUDY = Path(__file__).resolve().parent
SCRIPTS = STUDY / "4_scripts"


# Study setup ---------------------------------------------------------------
# Stops at once if config_local.py is missing or names a folder inside the
# repository. Then starts a fresh run report.
setup = runpy.run_path(str(STUDY / "0_shared" / "setup.py"))
setup["RUN_REPORT_FILE"].unlink(missing_ok=True)


# The stages, in order ------------------------------------------------------
STAGES = [
    "1_1_Load_Data.py",       # <phf_dir>                        -> <work_dir>/2_interim_data_steps/
    "2_1_Build_Variables.py", # <work_dir>/2_interim_data_steps/ -> <work_dir>/3_clean_data/
    "3_1_Analysis.py",        # <work_dir>/3_clean_data/         -> <work_dir>/7_objects/, run report
    "4_1_Tables.py",          # <work_dir>/7_objects/            -> 5_tables/
    "5_1_Plots.py",           # <work_dir>/7_objects/            -> 6_plots/
]

for stage in STAGES:
    print(f"--- phf: {stage}")
    runpy.run_path(str(SCRIPTS / stage), run_name="__main__")
setup["report"]("", "--- PHF study finished.")
