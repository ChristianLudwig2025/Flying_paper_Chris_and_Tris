# Decision: folder structure (23.12.2026)

## Question
Which layout should the repository use now that F. Gärtner joins and a pilot comes before the
BOP-HH module?

## Options
1. Keep the 15.12. layout (`Codes/`, `run_all.py`, `Latex-Dateien/` as a copy of the paper,
   paths in `.env`).
2. The kit's layout (`reference/new_project.md`), which F. Gärtner's projects use.

## Choice
Option 2, with one pipeline per study phase (`analysis/study_1/pilot/`,
`analysis/study_1/main/`), because the pilot is already planned.

## Why
The co-authors know this layout. Its rules (one main file, numbered stages, tracking files,
branches and pull requests) are written down in the kit, so nobody has to learn a second
convention.

## Deviations from the kit, and why
- **Main-study data outside the project folder.** The kit copies raw data into
  `analysis/.../1_raw_data/`. For BOP-HH data that is not allowed: the SUF agreement forbids
  passing them on, and Claude works in this folder. So the main study's `1_raw_data/`,
  `2_interim_data_steps/`, `3_clean_data/` and `7_objects/` lie in `work_dir` outside the
  repository, named in `config_local.py` (the kit's place for paths that differ per laptop,
  used here for "data too confidential to copy in"). `setup.py` refuses a data folder inside
  the repository. `.claude/settings.json` also denies Claude reading those folder names inside
  the repository, as a second layer.
- **Data formats blocked by name** in `.gitignore`, in addition to the kit's data-folder lines.
- **No copy of the paper in the repository.** Overleaf is the document of record (kit:
  `reference/overleaf_conventions.md` § 3, one-way flow). `Latex-Dateien/` was identical to
  the Overleaf clone (checked with `diff -r` before removal) and is in the git history.
- **One `next_steps.md`** until a second author works in the repository.

## Old to new
| Old | New |
|---|---|
| `Codes/0_setup/config.py` | `analysis/study_1/main/0_shared/setup.py` (data folders outside the repository) and `analysis/study_1/pilot/0_shared/setup.py` (kit template) |
| `Codes/run_all.py` | `analysis/Data_Analysis_Main_File_OPEN_ME_FIRST.py` plus `run_pilot.py`, `run_main.py` |
| `.env`, `.env.example` (`BOPHH_SUF_DIR`, `BOPHH_WORK_DIR`) | `analysis/study_1/main/config_local.py` (`suf_dir`, `work_dir`), template in `CLAUDE.md` |
| `requirements.txt` | `pyproject.toml`, `uv.lock`, `.python-version` |
| `Latex-Dateien/` | removed, the paper lives in Overleaf (Christian's clone: `overleaf_paper/`) |
| `claude/decisions.md` | `claude/decision_repo_setup.md`; new decisions in `claude/decision_<topic>.md` |
| (none) | `claude/OPEN_ISSUES.md`, `claude/session_log.md`, `claude/analysis_plan.md`, `programming/`, `literature/`, `.claude/settings.json` |
