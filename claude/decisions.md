# Decisions

One entry per decision: date, what, why. Newest at the bottom.

| Date | Decision | Why |
|---|---|---|
| 07.12.2026 | Own RCT module through the BOP-HH call instead of re-using existing waves | Existing-data designs kept failing on identification (interview-date granularity, anticipation) and on the race with Bundesbank-internal teams |
| 15.12.2026 | Python with uv, same layout as the ESG and Barrage Signal repos | Christian works this way with Claude Code in his other projects. Open to change if Tristan prefers R or Stata |
| 15.12.2026 | BOP-HH microdata stay outside the repository, paths in `.env` | SUF agreement forbids passing data to third parties (GitHub, Anthropic). Keeping the data out of the repo tree means no commit and no file tool can touch them by accident |
| 15.12.2026 | Overleaf project is the live manuscript, reached by git only. No Overleaf GitHub sync | ESG lesson: a sync link cannot be removed and creates a second repository |
| 15.12.2026 | Paper (`main.tex`) and proposal (`proposal.tex`) in one Overleaf project, sharing preamble and bibliography | One place for both co-authors, one `.bib` |
