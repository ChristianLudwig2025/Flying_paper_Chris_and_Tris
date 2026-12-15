# Flying Paper (BOP-HH RCT, Ludwig & Maier)

**project-type:** academic-research
**project-context:** work

## What this project is

A randomized information experiment (survey RCT) that Christian Ludwig and Tristan Maier
(JLU Giessen) plan to submit to the Bundesbank's call for proposals for the Bundesbank Online
Panel - Households (BOP-HH). Goal: a causal result on a current topic, published in at least a
B journal. State on 15.12.2026: choosing the topic (four candidates in
`claude/ideas_rct_2026-12.md`) and clarifying deadline and format of the call with the
Bundesbank (bop-hh@bundesbank.de).

## Where things live

| Arm | Location |
|---|---|
| Analysis code | `Codes/` (`0_setup`, then stages as they come, see `claude/pipeline_map.md`). Run everything with `python Codes/run_all.py` |
| Settings and paths | `Codes/0_setup/config.py`. No absolute paths in scripts |
| BOP-HH microdata | OUTSIDE the repo. `.env` names `BOPHH_SUF_DIR` (SUF as received, read only) and `BOPHH_WORK_DIR` (respondent-level data derived from it). Template: `.env.example` |
| Public BOP-HH material | Project folder `Tristan Paper/`: questionnaire PDFs `questionnaire-<wave>-data.pdf`, wave and experiment catalog `00_Archiv/catalog/`, earlier idea notes `04_Ideas/` |
| Generated tables and figures | `Latex-Dateien/tables/`, `Latex-Dateien/figures/` (written by scripts), then synced to the Overleaf clone |
| Manuscript | Overleaf project `6b214edad4febe59eb8810ee` ("Flying_Paper_Chris_and_Tris") is the LIVE channel, cloned as the sibling folder `../overleaf_paper/`. `Latex-Dateien/` is the git-side copy |
| GitHub | `ChristianLudwig2025/Flying_paper_Chris_and_Tris` (private) |

## ⛔ BOP-HH microdata: never in this repository, never in Claude's context

- The SUF usage agreement (`Tristan Paper/Certification_document_BOP-HH_v04.pdf`) forbids
  passing the data to third parties, with a penalty per breach. GitHub and Anthropic are third
  parties. This holds for the existing waves AND for the data of our own module.
- Claude never reads, opens, lists or loads anything in `BOPHH_SUF_DIR` or `BOPHH_WORK_DIR`
  (on Christian's PC the SUF is `Desktop/SUF_Version_202602_v01`), and never runs a script
  that reads them, `run_all.py` included once it lists such a script. Workflow: Claude writes
  the script, Christian or Tristan runs it, only aggregate output (N, means, regression tables)
  comes back.
- Scripts that read microdata print and save aggregates only, never rows or respondent IDs.
- `config.py` refuses a data path inside the repo. The `.gitignore` is deny-all + whitelist
  and also blocks data formats by name. Do not "simplify" either.

## Manuscript rules

- Two documents in one Overleaf project: `main.tex` (paper) and `proposal.tex` (BOP-HH
  proposal). In Overleaf, switch with Menu > Main document.
- Overleaf is reached by git only: `git pull` in `../overleaf_paper/` before editing, never
  force-push. Never link the Overleaf project to GitHub with Overleaf's GitHub sync (ESG
  lesson: the link cannot be removed and it creates a second repo).
- After changing the paper in one place, copy the change to the other in the same session
  (Overleaf clone and `Latex-Dateien/` must stay identical).

## What to read, and when

- Where we stand and what is next: `claude/next_steps.md`.
- Decisions taken and why: `claude/decisions.md`.
- Candidate RCT topics with feasibility and risks: `claude/ideas_rct_2026-12.md`.
- Which script does what: `claude/pipeline_map.md`. Read it before adding or moving a script.
- Which table or figure goes where: `claude/output_spec.md`. Read it before writing output code.

## Conventions

- Python, environment from `requirements.txt` (`uv venv && uv pip install -r requirements.txt`).
- The analysis plan is written before any outcome data exist (`claude/analysis_plan.md`,
  analysis-plan skill) and registered (AEA RCT Registry) before the module is fielded.
- Tables and figures are generated, never typed.
- Paper and proposal prose: no em-dashes and no semicolons.
- Questionnaire wording is German (as fielded), with an English translation for the proposal.
