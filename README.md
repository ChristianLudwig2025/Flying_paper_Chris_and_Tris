# Flying Paper (BOP-HH RCT)

Code and paper source for a survey RCT in the Bundesbank Online Panel - Households
(Christian Ludwig, Tristan Maier, JLU Giessen).

## Setup (once per machine)

1. Clone: `git clone https://github.com/ChristianLudwig2025/Flying_paper_Chris_and_Tris.git`
2. Python environment: `uv venv && uv pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and enter two folders on your machine, both OUTSIDE the repo:
   your copy of the BOP-HH SUF and a work folder for data derived from it.
4. Paper: Overleaf project https://www.overleaf.com/project/6b214edad4febe59eb8810ee
   (`main.tex` = paper, `proposal.tex` = BOP-HH proposal, switch with Menu > Main document).

## Working rules

- `git pull` before you start, small commits with a clear message, `git push` when done.
- **No data in this repository**, ever: the SUF agreement forbids passing BOP-HH microdata to
  third parties, and GitHub is one. The `.gitignore` blocks data files, but check
  `git status` before every commit anyway.
- Scripts print and save aggregates only (N, means, regression tables), never single rows.
- Run everything: `python Codes/run_all.py`

## Start reading

`claude/next_steps.md` (where we stand), then `claude/ideas_rct_2026-12.md` (topic candidates).
`CLAUDE.md` holds the project rules for Claude Code.
