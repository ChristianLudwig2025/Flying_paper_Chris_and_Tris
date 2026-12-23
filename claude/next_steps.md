# Next steps

## Where we stand (23.12.2026)

- Topic: Tristan's idea on perceived wealth and housing. Design discussion, criticisms and
  open questions: `besprechung_vermoegenswahrnehmung.md`. The earlier evidence was
  exploratory (an owner dummy in an additional analysis of another paper), so it gives no
  effect size. The RCT becomes a paper of its own.
- Authors: Christian, Tristan, F. Gärtner (experiments), possibly Moritz (postdoc, had a
  BOP-HH proposal accepted and published from it, also works at the Bundesbank).
- Bundesbank process: proposal by February 2027. If accepted, the module is worked out with
  the Bundesbank, then a contract. We probably get one wave only.
- Pilot: vignettes with students in Tristan's tutorial, to be designed quickly so the results
  can go into the proposal.
- Repository on the kit's layout since 23.12. (`decision_folder_structure.md`). No data yet.
- Earlier topic candidates A to H: `ideas_rct_2026-12.md`.

## What the last session did

Discussion agenda written and extended, repository restructured on branch
`cl/ordnerstruktur`, literature search on the idea started (notes go to `literature/`).

## What comes next

1. **PHF, observational:** script ready on branch `cl/phf-auswertung`
   (`analysis/study_2_phf/`, plan Part 3, checked on fake data). The PHF asks for the decile
   placement (`dhi0750`) AND the own euro estimate of net wealth (`dhi0700`), in waves 3 and 5
   (codebooks), wave 4 unclear. Next: clarify PHF access at the Bundesbank research data
   centre (ask Moritz) and the usage agreement's rule for small cells; then an author writes
   `analysis/study_2_phf/config_local.py`, runs
   `uv run python analysis/study_2_phf/run_phf.py` and shares
   `analysis/study_2_phf/5_tables/phf_run_report.txt` (aggregates only). If stage 1 stops with
   a list of names, fix them in `0_shared/phf_config.py`. Commit the plan before the first
   real run (it freezes Part 3). Literature: `literature/vermoegenswahrnehmung_immobilien.md`.
2. **Pilot:** first draft done (branch `cl/pilot-entwurf`): questionnaire and consent in
   `programming/pilot_uebung/`, analysis plan Part 1, power simulation. Needed from Tristan:
   tutorial date(s), number of students, minutes, online or paper and which survey tool,
   study programmes, ethics vote needed? Then: align amounts with PHF 2023 deciles, take the
   definition wording from BOP-HH question 712 (wave 7), register on AsPredicted, field.
3. **Meeting** on `besprechung_vermoegenswahrnehmung.md`, starting with the benchmark for
   "underestimation".
4. **Ask Moritz first** (he knows the process), then the Bundesbank (bop-hh@bundesbank.de):
   - exact February deadline, proposal format and length, slot sizes, RCT rules
   - sample size per wave, share of homeowners, panel rotation (re-interviews in t+1?)
   - can forsa draw random continuous amounts, record open euro answers, and stratify on
     answers from earlier waves?
   - where does the module sit relative to the core wealth questions (CQ007A), and who gets
     CQ007A in that wave?
   - can module answers be linked to the same respondents' earlier and later waves?
   - is a real choice inside the questionnaire possible (e.g. a link to request information)?
   - ethics approval, and by when the pre-registration must be done
   - co-authorship by Bundesbank staff, and can a Bundesbank employee be on a proposal?
   - time from fieldwork to data delivery, separate data contract for module data?
   - what may go into a journal replication package?
   - survey weights for module respondents?
   - (from the earlier topics) detailed occupation code, interview date by day in the SUF
5. **Repository:** merge `cl/ordnerstruktur` into `main` (pull request), then Tristan clones
   and runs `uv sync`. Tristan's address and e-mail for the title page are still missing
   (title page is on Overleaf, marked VERIFY).
