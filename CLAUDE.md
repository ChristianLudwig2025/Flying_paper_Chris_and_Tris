# Flying Paper: perceived wealth and housing (BOP-HH survey experiment)

**project-type:** academic-research
**project-context:** work

## What this project is

A survey experiment on whether households underestimate their wealth when much of it is
housing (Tristan's idea). Main study: our own module in the Bundesbank Online Panel
Households (BOP-HH), proposal due February 2027; if accepted, the module is worked out with
the Bundesbank and a contract follows. Before that: a vignette pilot with students in
Tristan's tutorial. Authors: Christian Ludwig, Tristan Maier (JLU Giessen), F. Gärtner
(experiments), possibly a fourth (Moritz, postdoc with an accepted BOP-HH proposal). Goal: a
causal result, at least a B journal. Current design discussion:
`claude/besprechung_vermoegenswahrnehmung.md`. Earlier topic candidates:
`claude/ideas_rct_2026-12.md`.

## Where things are

- **Pipeline:** `analysis/`, one pipeline per study phase: `analysis/study_1/pilot/` (student
  pilot), `analysis/study_1/main/` (BOP-HH module) and `analysis/study_2_phf/` (observational
  evidence from the PHF, analysis plan Part 3). Run everything with
  `uv run python analysis/Data_Analysis_Main_File_OPEN_ME_FIRST.py`; it calls each study's
  `run_*.py`.
- **Pilot raw data:** `analysis/study_1/pilot/1_raw_data/` holds the copy the scripts read,
  read-only (locked in `.claude/settings.json`). The original: none yet. It will be the survey
  tool's export, stored in a backed-up place still to be chosen (`claude/OPEN_ISSUES.md`).
- **Main-study data: never in the project folder.** The original is the BOP-HH SUF as
  delivered by the Bundesbank's research data centre (later also our module's data). Each
  author names two folders outside the repository in `analysis/study_1/main/config_local.py`
  (gitignored), which `0_shared/setup.py` requires and checks:

  ```python
  # analysis/study_1/main/config_local.py: this laptop only, never committed
  suf_dir = "C:/path/to/SUF_Version_202602_v01"   # the SUF as received, read only
  work_dir = "C:/path/to/bophh_work"              # holds 1_raw_data/, 2_interim_data_steps/, 3_clean_data/, 7_objects/
  ```
- **PHF data: never in the project folder either.** The original is the PHF scientific use
  file (Stata files `PHF_SUF_W1-W5_<file>_wave<n>_v1_0.dta`) as delivered by the Bundesbank.
  Each author names two folders outside the repository in
  `analysis/study_2_phf/config_local.py` (gitignored), checked by its `0_shared/setup.py`:

  ```python
  # analysis/study_2_phf/config_local.py: this laptop only, never committed
  phf_dir = "C:/path/to/PHF_SUF"     # the PHF SUF as received, read only
  work_dir = "C:/path/to/phf_work"   # holds 2_interim_data_steps/, 3_clean_data/, 7_objects/
  ```

  Variable names, waves and thresholds: `analysis/study_2_phf/0_shared/phf_config.py`. A run
  collects every printed number in `analysis/study_2_phf/5_tables/phf_run_report.txt`, the
  file an author shares back.
- **Experiment materials:** questionnaires and survey programming in `programming/pilot_uebung/`
  and `programming/bophh_modul/` (what they produce goes to the raw-data places above).
- **Literature:** notes as `.md` in `literature/`; PDFs stay out of git.
- **Public BOP-HH material:** on Christian's PC in the folder that holds this repository
  (`Tristan Paper/`): questionnaire PDFs `questionnaire-<wave>-data.pdf`, wave and experiment
  catalog `00_Archiv/catalog/`, earlier idea notes `04_Ideas/`.
- **Paper:** the Overleaf project `6b214edad4febe59eb8810ee` ("Flying_Paper_Chris_and_Tris")
  is the document of record: `main.tex` (paper) and `proposal.tex` (BOP-HH proposal). Christian
  has a git clone of it in the sibling folder `overleaf_paper/`. Tables and figures are
  generated in `analysis/study_1/*/5_tables/` and `6_plots/` and copied into Overleaf's
  `tables/` and `figures/`; never edit them there. The copy step is added with the first table
  (`reference/overleaf_conventions.md` § 4).
- **GitHub:** `ChristianLudwig2025/Flying_paper_Chris_and_Tris` (private).

## ⛔ BOP-HH and PHF microdata: never in this repository, never in Claude's context

- The SUF usage agreement (`Tristan Paper/Certification_document_BOP-HH_v04.pdf`) forbids
  passing the data to third parties, with a penalty per breach. GitHub and Anthropic are third
  parties. This holds for the existing waves AND for the data of our own module. The PHF
  scientific use file is Bundesbank microdata under its own usage agreement: the same rules.
- Claude never reads, opens, lists or loads anything in `suf_dir`, `phf_dir` or either
  `work_dir` (on Christian's PC the BOP-HH SUF is `Desktop/SUF_Version_202602_v01`), and never
  runs a script that reads them: nothing in `analysis/study_1/main/` or
  `analysis/study_2_phf/` (not `run_main.py`, not `run_phf.py`, no stage), and not the main
  file, which calls both. Claude runs the pilot alone with
  `uv run python analysis/study_1/pilot/run_pilot.py`, and the PHF pipeline only through
  `uv run python analysis/study_2_phf/check_pipeline_synthetic.py`, which runs a copy of it on
  fake data in a temporary folder and never reads `config_local.py`. Workflow for the main
  study and the PHF: Claude writes the script, an author runs it, only aggregate output (N,
  means, regression tables, the run report) comes back.
- Scripts that read microdata print and save aggregates only, never rows, respondent IDs, or
  single respondents' values (no Min/Max columns).
- `analysis/study_1/main/0_shared/setup.py` and `analysis/study_2_phf/0_shared/setup.py`
  refuse a data folder inside the repository. The
  `.gitignore` leaves everything out, lets in only hand-written kinds of file, and also blocks
  data formats by name. Do not "simplify" either.
- **Pilot data (students):** until the authors decide otherwise (`claude/OPEN_ISSUES.md`),
  Claude does not open pilot data files directly. Pilot scripts print aggregates only. The
  survey collects no names or student ID numbers.

## Manuscript rules

- Two documents in one Overleaf project: `main.tex` (paper) and `proposal.tex` (BOP-HH
  proposal). In Overleaf, switch with Menu > Main document.
- Overleaf is reached by git only: `git pull` in `overleaf_paper/` before editing, never
  force-push. Never link the Overleaf project to GitHub with Overleaf's GitHub sync (ESG
  lesson: the link cannot be removed and it creates a second repository). No copy of the paper
  in this repository.
- Paper and proposal prose: no em-dashes and no semicolons.

## What to read, and when

- Where we stand: `claude/next_steps.md`.
- What is open: `claude/OPEN_ISSUES.md`. Read it when asked what is open, or before work on an
  item in it.
- What happened, and when: `claude/session_log.md`. Read it only when asked.
- Why we decided something: `claude/decision_<topic>.md`. Read one when its topic comes up.
- The analysis plan: `claude/analysis_plan.md`, and what we changed from it,
  `claude/analysis_plan_deviations.md` (created with the first deviation). Read both before
  analysis work.
- Which script does what: `claude/pipeline_map.md`. Read it before adding or moving a script.
- Which table or figure goes where in the paper: `claude/output_spec.md`. Read it before
  writing output code.
- The current design discussion: `claude/besprechung_vermoegenswahrnehmung.md`.

## Working together

- Code owners: not assigned yet; until then Christian owns all code. Claude edits only the
  current user's code (the user is whoever `git config user.email` names). Changes to another
  author's script go into `analysis/Claude_suggestions_<user's initials>.py` with target,
  place and reason, for the owner to apply.
- Branches: work on `<initials>/<topic>`; merge into `main` only through a pull request.
- Packages: `uv add <package>`, then commit `pyproject.toml` and `uv.lock`. After pulling a
  changed lock file: `uv sync`. One author updates packages at a time.
- Handover: one `claude/next_steps.md` for now; once a second author works in the repository,
  each author gets `claude/next_steps_<initials>.md`.
- Decisions: `claude/decision_<topic>.md` (question, options, choice, why) for any choice
  another author would need the reason for.
- Say so at once when someone is about to install a package without updating the lock file,
  commit directly to `main`, or edit another author's script or staging file.

## Conventions for this project

- Python 3.13 with uv (`pyproject.toml`, `uv.lock`).
- The analysis plan is written before any outcome data exist (analysis-plan skill) and
  registered before data collection: the pilot before it runs, the module (AEA RCT Registry)
  before it is fielded.
- Tables and figures are generated, never typed.
- Questionnaire wording is German (as fielded), with an English translation for the proposal.
