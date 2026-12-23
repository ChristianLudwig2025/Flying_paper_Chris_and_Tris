# Flying Paper: perceived wealth and housing

Code, notes and experiment materials for a survey experiment on how households perceive
their wealth when much of it is housing: a student pilot, then a module in the Bundesbank
Online Panel Households (BOP-HH). The paper and the BOP-HH proposal are on Overleaf.

## Setup (once per machine)

1. Clone into a folder that no cloud service (OneDrive, Dropbox, Nextcloud) syncs:
   `git clone https://github.com/ChristianLudwig2025/Flying_paper_Chris_and_Tris.git`
2. Install uv (https://docs.astral.sh/uv/), then in the repository: `uv sync`
3. Only if you work with the BOP-HH data: write `analysis/study_1/main/config_local.py` with
   your two folders, both OUTSIDE the repository (template in `CLAUDE.md`).
4. Paper: Overleaf project https://www.overleaf.com/project/6b214edad4febe59eb8810ee
   (`main.tex` = paper, `proposal.tex` = BOP-HH proposal, switch with Menu > Main document).

## Layout

| Folder | Holds |
|---|---|
| `analysis/` | the pipeline, one per study phase: `study_1/pilot/`, `study_1/main/`; run all with `uv run python analysis/Data_Analysis_Main_File_OPEN_ME_FIRST.py` |
| `programming/` | questionnaires and survey programming (pilot, BOP-HH module) |
| `literature/` | notes on papers (`.md`); PDFs stay out of git |
| `claude/` | where we stand, open issues, decisions, analysis plan, pipeline map |

## Working rules

- `git pull` before you start. Work on a branch `<initials>/<topic>`, merge into `main`
  through a pull request.
- **No data in this repository**, ever: the SUF agreement forbids passing BOP-HH microdata to
  third parties, and GitHub is one. The `.gitignore` blocks data files, but check
  `git status` before every commit anyway.
- Scripts print and save aggregates only (N, means, regression tables), never single rows.

## Start reading

`claude/next_steps.md` (where we stand), then `claude/besprechung_vermoegenswahrnehmung.md`
(design discussion). `CLAUDE.md` holds the project rules for Claude Code.
