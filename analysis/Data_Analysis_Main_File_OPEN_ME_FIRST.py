# Data_Analysis_Main_File_OPEN_ME_FIRST.py ---------------------------------
#
# Project: Flying Paper (perceived wealth and housing, survey experiment)
# Does housing make households underestimate their wealth? A student pilot,
# then a module in the Bundesbank Online Panel Households (BOP-HH).
#
# This file runs every study's pipeline, in order. Each study has its own
# folder with its own setup, stages and entry point (run_*.py). Which script
# does what: claude/pipeline_map.md. Conventions for Claude Code: CLAUDE.md.
#
# How to get started (first-time setup):
#   1. Install the project's packages, from the project root: uv sync
#   2. Pilot: copy the survey export into analysis/study_1/pilot/1_raw_data/
#      (CLAUDE.md, "Where things are", says where the original is).
#   3. Main study: write analysis/study_1/main/config_local.py with your two
#      folders outside the repository (template in CLAUDE.md). Git leaves it out.
#      PHF study: the same in analysis/study_2_phf/config_local.py.
#   4. Run this file, from the project root:
#        uv run python analysis/Data_Analysis_Main_File_OPEN_ME_FIRST.py
#
# The main study reads BOP-HH microdata, the PHF study PHF microdata. Only the
# authors run them, on their own machines; Claude runs the pilot alone
# (analysis/study_1/pilot/run_pilot.py) and the PHF pipeline only on fake data
# (analysis/study_2_phf/check_pipeline_synthetic.py).

import runpy
from pathlib import Path


# Folders -------------------------------------------------------------------
# analysis/ is this file's own folder, wherever Python was started.
ANALYSIS = Path(__file__).resolve().parent


# The studies, in order -----------------------------------------------------
STUDIES = [
    ANALYSIS / "study_1" / "pilot" / "run_pilot.py",  # student pilot (vignettes)
    ANALYSIS / "study_1" / "main" / "run_main.py",    # BOP-HH module (authors' machines only)
    ANALYSIS / "study_2_phf" / "run_phf.py",          # PHF, observational (authors' machines only)
]

for entry_point in STUDIES:
    print(f"=== {entry_point.relative_to(ANALYSIS).as_posix()}")
    runpy.run_path(str(entry_point), run_name="__main__")
print("=== All studies finished.")
