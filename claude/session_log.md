# Session log

One dated entry per session, never rewritten.

## 07.12.2026
First research on an own RCT for the BOP-HH call: ideas A to D (`ideas_rct_2026-12.md`).

## 15.12.2026
Project set up: GitHub repository, Overleaf project and its local clone, skeleton for paper and
proposal, Python with uv.

## 16.12.2026
Ideas E to H added to `ideas_rct_2026-12.md`.

## 23.12.2026
New candidate topic: Tristan's idea on perceived wealth and housing. Discussion agenda
`besprechung_vermoegenswahrnehmung.md` (design, criticisms, 31 open questions, questions for
the Bundesbank). Answers from Christian: authors now include F. Gärtner and possibly Moritz,
proposal due February 2027, pilot in Tristan's tutorial, the earlier evidence was exploratory
(owner dummy only). Repository restructured to the kit's layout
(`decision_folder_structure.md`). Literature search on the idea started. First draft of the
pilot (questionnaire, consent, analysis plan Part 1, power simulation) on branch
`cl/pilot-entwurf`. Literature notes in `literature/vermoegenswahrnehmung_immobilien.md`: gap
confirmed, PHF 2017 rank self-assessment found (Bundesbank box verified from the PDF text).
Later the same day: PHF analysis written (branch `cl/phf-auswertung`): analysis plan Part 3,
`analysis/study_2_phf/` (five stages, config, guarded setup) and a known-answer check on fake
data. Found in the public codebooks: besides the decile placement (`dhi0750`), waves 3 and 5
ask for the household's own euro estimate of its net wealth (`dhi0700`), before the detailed
balance sheet. The fake-data check showed that decile fixed effects bias the rank-gap
coefficient, so the plan uses 50 percentile bins (decided before any PHF data were seen).
