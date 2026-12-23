# 1_1_Load_Data.py (main study) ---------------------------------------------
# Stage 1, load: will read our BOP-HH module's data (and, for the baseline,
# earlier waves of the SUF) once the module has been fielded.
# Reads:  <work_dir>/1_raw_data/<module file>; <suf_dir> (both outside the repository)
# Writes: <work_dir>/2_interim_data_steps/loaded_data.pkl
# Runs only on the authors' machines. Claude never runs it (CLAUDE.md).
# Until the data exist it touches no data folder and stops with a message.

import runpy
from pathlib import Path


# Setup ---------------------------------------------------------------------
ANALYSIS = Path(__file__).resolve().parents[1]
setup = runpy.run_path(str(ANALYSIS / "0_shared" / "setup.py"))


# Nothing to load yet -------------------------------------------------------
raise SystemExit(
    "Main study: our BOP-HH module has not been fielded yet, so there is nothing "
    "to load. This script is written when the module data are delivered "
    "(claude/next_steps.md)."
)
