"""
config.py
=========
Central paths and settings for the Flying Paper pipeline. All scripts import from here.
No absolute paths anywhere else.

BOP-HH microdata (the SUF and anything derived from it at respondent level) live OUTSIDE the
repository, in the folders named in .env. The data rules are in CLAUDE.md.
"""
import os
from pathlib import Path

from dotenv import load_dotenv

# ---- Directory layout -------------------------------------------------------
CODES        = Path(__file__).resolve().parent.parent      # .../flying_paper_repo/Codes
REPO         = CODES.parent
OUTPUT       = CODES / "7_output"                          # aggregate outputs and logs (untracked)
LATEX_DIR    = REPO / "Latex-Dateien"                      # git-side copy of the paper
TABLES_DIR   = LATEX_DIR / "tables"
FIGURES_DIR  = LATEX_DIR / "figures"
# Local clone of the Overleaf project (sibling folder). Absent on a co-author's machine:
# a sync step then does nothing.
OVERLEAF_DIR = REPO.parent / "overleaf_paper"

load_dotenv(REPO / ".env")


def _dir_from_env(name: str) -> Path:
    """Folder named in .env. Refuses a missing entry and any path inside the repository."""
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(f"{name} is not set. Copy .env.example to .env and enter the folder.")
    path = Path(value).resolve()
    if path.is_relative_to(REPO.resolve()):
        raise RuntimeError(f"{name} points inside the repository ({path}). "
                           "Microdata must stay outside it (see CLAUDE.md).")
    return path


def suf_dir() -> Path:
    """Folder of the BOP-HH SUF as received. Read only."""
    path = _dir_from_env("BOPHH_SUF_DIR")
    if not path.is_dir():
        raise RuntimeError(f"BOPHH_SUF_DIR does not exist: {path}")
    return path


def work_dir() -> Path:
    """Folder for respondent-level data derived from the SUF. Created if missing."""
    path = _dir_from_env("BOPHH_WORK_DIR")
    path.mkdir(parents=True, exist_ok=True)
    return path
