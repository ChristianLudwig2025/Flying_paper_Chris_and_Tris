# Open issues

One item per heading, with what would close it. A resolved item is deleted, not ticked off.

## Pilot: survey tool and where its export is stored
Which tool runs the pilot in Tristan's tutorial (e.g. the university's survey tool), and
which backed-up place (e.g. the team's Hessenbox folder) holds the export as the original.
Closed when both are named in `CLAUDE.md`, "Where things are".

## Pilot: may Claude read the anonymous pilot data?
Until decided, Claude does not open pilot data files directly and pilot scripts print
aggregates only. Closed when the authors decide and `CLAUDE.md` says so.

## Pilot: consent and ethics for a survey in a tutorial
Voluntary, anonymous, no effect on grades, consent text at the start. Does JLU require an
ethics vote for this? Closed when the consent text is in `programming/pilot_uebung/` and the
ethics question is answered.

## Code owners and per-author handover
Closed when `CLAUDE.md`, "Working together", names who owns which scripts, and each author
who works in the repository has `claude/next_steps_<initials>.md`.

## COAUTHOR_GUIDE.md
A plain-language guide for co-authors (`reference/collaboration.md`). Closed when the author
team is fixed and the guide is in the repository root.

## Copy step to Overleaf
Tables and figures reach Overleaf's `tables/` and `figures/` by a copy helper in setup
(`reference/overleaf_conventions.md` § 4). Closed with the first real table.

## PHF: access, usage agreement, smallest cell
Does an author have the PHF scientific use file (W1-W5 version 1.0, Bundesbank research data
centre)? What does its usage agreement say about publishing results and the smallest cell
(`MIN_CELL = 20` in `analysis/study_2_phf/0_shared/phf_config.py` is a placeholder)? Closed
when the SUF is on an author's laptop, `config_local.py` is written, and `MIN_CELL` follows
the agreement.

## PHF: variable names in the SUF version on the laptop
The names in `phf_config.py` come from the public codebooks of waves 3 and 5 and the list of
derived variables v3.0 (2019); the user guide v5.0 also writes `da3001`. Stage 1 checks every
name and stops with a list. Also to check in the codebook: education codes of `dpa0300` in
wave 5 (the extracted text broke at a page after code 5) and whether `exhoch_hh` is the right
cross-sectional weight for waves 4 and 5. Closed after the first stage-1 run on the SUF.
