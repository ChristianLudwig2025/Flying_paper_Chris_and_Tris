# setup.py (main study: our BOP-HH module) ---------------------------------
# Runs first, from run_main.py or from any stage script run on its own (each
# script calls runpy.run_path on this file and reads the dictionary it
# returns). Names every folder of this study's pipeline and holds the helper
# functions its stages use.
# Reads: config_local.py (required in this study). Writes: nothing.
#
# Deviation from the kit's template (claude/decision_folder_structure.md):
# BOP-HH microdata (the SUF and our module's data) must not be copied into the
# project folder. The SUF agreement forbids passing them on, and Claude works
# in this folder. So this study's data folders (1_raw_data, 2_interim_data_steps,
# 3_clean_data, 7_objects) lie OUTSIDE the repository, in the work folder named
# in config_local.py, and this file refuses any data folder inside the
# repository. Tables and plots (aggregates only) stay in 5_tables/ and 6_plots/.

import runpy
from pathlib import Path


# Folders of the pipeline that stay in the project -------------------------
# The study folder is found from this file's own place, so every path is the
# same on every laptop and wherever Python was started.
ANALYSIS = Path(__file__).resolve().parents[1]   # analysis/study_1/main/
REPO = ANALYSIS.parents[2]                       # the repository's root
TABLES_DIR = ANALYSIS / "5_tables"
PLOTS_DIR = ANALYSIS / "6_plots"


# This laptop's paths: required here ---------------------------------------
# Read by its path, never by import; an error in the file stops the run.
CONFIG_LOCAL_FILE = ANALYSIS / "config_local.py"
if not CONFIG_LOCAL_FILE.exists():
    raise SystemExit(
        "analysis/study_1/main/config_local.py is missing. Write it with the two "
        "folders suf_dir and work_dir, both outside the repository (template in "
        "CLAUDE.md, section 'Where things are')."
    )
config_local = runpy.run_path(str(CONFIG_LOCAL_FILE))


def folder_outside_repo(name):
    """Folder named in config_local.py; stops if unset or inside the repository."""
    value = config_local.get(name)
    if not value:
        raise SystemExit(f"config_local.py does not set {name}.")
    path = Path(value).resolve()
    if path.is_relative_to(REPO.resolve()):
        raise SystemExit(
            f"{name} points inside the repository ({path}). BOP-HH microdata "
            "must stay outside it (CLAUDE.md)."
        )
    return path


# Data folders, all outside the repository ----------------------------------
SUF_DIR = folder_outside_repo("suf_dir")     # the SUF as received, read only
WORK_DIR = folder_outside_repo("work_dir")   # everything derived at respondent level
RAW_DATA_DIR = WORK_DIR / "1_raw_data"       # copy of our module's data as delivered
INTERIM_DATA_DIR = WORK_DIR / "2_interim_data_steps"
CLEAN_DATA_DIR = WORK_DIR / "3_clean_data"
OBJECTS_DIR = WORK_DIR / "7_objects"


# Files the stages hand on to each other -----------------------------------
LOADED_DATA_FILE = INTERIM_DATA_DIR / "loaded_data.pkl"
CLEAN_DATA_FILE = CLEAN_DATA_DIR / "clean_data.pkl"
RESULTS_FILE = OBJECTS_DIR / "results.pkl"


# Helper functions ---------------------------------------------------------
def require_input(path, made_by):
    """Stop with a message naming the script to run first."""
    if not Path(path).exists():
        raise SystemExit(
            f"{Path(path).name} is missing. Run {made_by} first "
            "(or run_main.py, which runs every stage in order)."
        )
    return Path(path)


def ensure_dir(path):
    """Make sure an output folder exists before a stage writes to it."""
    Path(path).mkdir(parents=True, exist_ok=True)
    return Path(path)
