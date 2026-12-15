"""
run_all.py: runs the whole pipeline, in order, each script in a fresh namespace.

    python Codes/run_all.py            # from the repo root

Each stage is self-contained (reads its inputs from files, writes its outputs to files),
so a single script can also be run on its own.

Scripts that read BOP-HH microdata are run by Christian or Tristan, never by Claude
(see CLAUDE.md).
"""
import runpy
import sys
from pathlib import Path

CODES = Path(__file__).resolve().parent

# Stages in order. A script is added here in the same change that creates it,
# together with its row in claude/pipeline_map.md.
PIPELINE: list[str] = [
]

if not PIPELINE:
    print("No pipeline scripts registered yet (see claude/pipeline_map.md).")
    sys.exit(0)

for rel in PIPELINE:
    print(f"\n===== {rel} =====")
    try:
        runpy.run_path(str(CODES / rel), run_name="__main__")
    except SystemExit as e:          # a script may stop early on purpose (exit code 0)
        if e.code not in (0, None):
            raise
print("\nrun_all.py finished: all", len(PIPELINE), "scripts ran.")
