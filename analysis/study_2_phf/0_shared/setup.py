# setup.py (PHF study: observational evidence from the Panel on Household Finances)
# Runs first, from run_phf.py or from any stage script run on its own (each
# script calls runpy.run_path on this file and reads the dictionary it
# returns). Names every folder of this study's pipeline and holds the helper
# functions its stages use.
# Reads: config_local.py (required in this study). Writes: nothing.
#
# Same rule as the BOP-HH main study (claude/decision_folder_structure.md):
# PHF microdata are Bundesbank scientific use files and must not be copied into
# the project folder. Their data folders lie OUTSIDE the repository, in the
# folders named in config_local.py, and this file refuses any data folder
# inside the repository. Tables, plots and the run report (aggregates only)
# stay in 5_tables/ and 6_plots/.

import runpy
from pathlib import Path


# Folders of the pipeline that stay in the project -------------------------
# Found from this file's own place, so every path is the same on every laptop
# and wherever Python was started.
STUDY = Path(__file__).resolve().parents[1]   # analysis/study_2_phf/
REPO = STUDY.parents[1]                       # the repository's root
SHARED_DIR = STUDY / "0_shared"
TABLES_DIR = STUDY / "5_tables"
PLOTS_DIR = STUDY / "6_plots"


# This laptop's paths: required here ---------------------------------------
# Read by its path, never by import; an error in the file stops the run.
CONFIG_LOCAL_FILE = STUDY / "config_local.py"
if not CONFIG_LOCAL_FILE.exists():
    raise SystemExit(
        "analysis/study_2_phf/config_local.py is missing. Write it with the two "
        "folders phf_dir and work_dir, both outside the repository (template in "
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
            f"{name} points inside the repository ({path}). PHF microdata "
            "must stay outside it (CLAUDE.md)."
        )
    return path


# Data folders, all outside the repository ----------------------------------
PHF_DIR = folder_outside_repo("phf_dir")     # the PHF SUF as received, read only
WORK_DIR = folder_outside_repo("work_dir")   # everything derived at household level
INTERIM_DATA_DIR = WORK_DIR / "2_interim_data_steps"
CLEAN_DATA_DIR = WORK_DIR / "3_clean_data"
OBJECTS_DIR = WORK_DIR / "7_objects"


# Files the stages hand on to each other -----------------------------------
LOADED_DATA_FILE = INTERIM_DATA_DIR / "phf_loaded.pkl"
CLEAN_DATA_FILE = CLEAN_DATA_DIR / "phf_clean.pkl"
RESULTS_FILE = OBJECTS_DIR / "phf_results.pkl"
RUN_REPORT_FILE = TABLES_DIR / "phf_run_report.txt"   # aggregates only, for sharing


# Helper functions ---------------------------------------------------------
def require_input(path, made_by):
    """Stop with a message naming the script to run first."""
    if not Path(path).exists():
        raise SystemExit(
            f"{Path(path).name} is missing. Run {made_by} first "
            "(or run_phf.py, which runs every stage in order)."
        )
    return Path(path)


def ensure_dir(path):
    """Make sure an output folder exists before a stage writes to it."""
    Path(path).mkdir(parents=True, exist_ok=True)
    return Path(path)


def report(*lines):
    """Print aggregate lines and append them to the run report (for sharing).

    Only counts, shares, means and estimates go through here, never a single
    household's values. run_phf.py empties the report at the start of a run.
    """
    ensure_dir(TABLES_DIR)
    with open(RUN_REPORT_FILE, "a", encoding="utf-8") as handle:
        for line in lines:
            print(line)
            handle.write(f"{line}\n")
