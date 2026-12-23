# 1_1_Load_Data.py: find and read the PHF variables the analysis needs.
# Reads:  <phf_dir>/PHF_SUF_W1-W5_{h,d,m,p}_wave{3,4,5}_v1_0.dta, only the columns
#         named in 0_shared/phf_config.py (file names and variables: phf_config.py)
# Writes: <work_dir>/2_interim_data_steps/phf_loaded.pkl, one row per household,
#         wave and implicate, columns named by concept (net_wealth, self_decile, ...)
# Prints and reports counts only, never a household's values.

import runpy
from pathlib import Path

import pandas as pd


# Setup -----------------------------------------------------------------------
SHARED = Path(__file__).resolve().parents[1] / "0_shared"
S = runpy.run_path(str(SHARED / "setup.py"))
C = runpy.run_path(str(SHARED / "phf_config.py"))
report = S["report"]

HH, IMP, PID = C["HH_ID"], C["IMPLICATE"], C["PERSON_ID"]
PERSON_FILES = {"m", "p"}


def stata_columns(path):
    """Variable names of a Stata file, read from its header only."""
    with pd.read_stata(path, iterator=True) as reader:
        return list(reader.variable_labels().keys())


def file_path(kind, wave):
    return S["PHF_DIR"] / C["FILE_PATTERN"].format(file=kind, wave=wave)


report("", "=== Stage 1_1: load PHF variables")


# Find every variable in every wave --------------------------------------------
# For each wave: which file holds which concept under which name. Nothing is
# read but the files' headers here.
plan, not_found, waves_present = {}, [], []
for wave in C["WAVES"]:
    needed_kinds = sorted({k for _, kinds in C["VARIABLES"].values() for k in kinds})
    headers = {}
    for kind in needed_kinds:
        path = file_path(kind, wave)
        if path.exists():
            headers[kind] = set(stata_columns(path))
    if "h" not in headers or "d" not in headers:
        report(f"wave {wave}: h- or d-file not found under the configured name, wave skipped")
        continue
    waves_present.append(wave)
    plan[wave] = {}
    for concept, (candidates, kinds) in C["VARIABLES"].items():
        found = None
        for kind in kinds:
            for name in candidates:
                if kind in headers and name in headers[kind]:
                    found = (kind, name)
                    break
            if found:
                break
        if found:
            plan[wave][concept] = found
        elif concept not in C["OPTIONAL"]:
            not_found.append(f"wave {wave}: {concept} (tried {candidates} in files {kinds})")
    for kind in headers:
        keys = [HH] + ([PID] if kind in PERSON_FILES else [])
        missing_keys = [k for k in keys if k not in headers[kind]]
        if missing_keys and any(f[0] == kind for f in plan[wave].values()):
            not_found.append(f"wave {wave}: key {missing_keys} in the {kind}-file")

if not waves_present:
    raise SystemExit("No wave found. Check phf_dir in config_local.py and FILE_PATTERN in phf_config.py.")
if not_found:
    raise SystemExit(
        "These variables were not found. Look them up in the codebook of your SUF version "
        "and add the right name to VARIABLES in 0_shared/phf_config.py:\n  "
        + "\n  ".join(not_found)
    )
for wave in waves_present:
    used = ", ".join(f"{c}={k}:{n}" for c, (k, n) in sorted(plan[wave].items()))
    report(f"wave {wave}: variables used: {used}")
    absent = sorted(set(C["OPTIONAL"]) - set(plan[wave]))
    if absent:
        report(f"wave {wave}: optional variables not in the SUF: {absent}")


# Read and merge, wave by wave ------------------------------------------------
waves = []
for wave in waves_present:
    by_kind = {}
    for concept, (kind, name) in plan[wave].items():
        by_kind.setdefault(kind, {})[name] = concept

    # The d-file is the base: one row per household and implicate.
    frames = {}
    for kind, names in by_kind.items():
        header = set(stata_columns(file_path(kind, wave)))
        keys = [HH] + ([IMP] if IMP in header else []) + ([PID] if kind in PERSON_FILES else [])
        frame = pd.read_stata(file_path(kind, wave), columns=keys + sorted(names),
                              convert_categoricals=False)
        rows_read = len(frame)
        if kind in PERSON_FILES:
            frame = frame[frame[PID] == C["FKP_PID"]].drop(columns=PID)
        frame = frame.rename(columns=names)
        key = [k for k in (HH, IMP) if k in frame.columns]
        assert not frame.duplicated(key).any(), f"wave {wave}, {kind}-file: key {key} is not unique"
        report(f"wave {wave}: {kind}-file read, {rows_read} rows, {len(frame)} kept, key {key}")
        frames[kind] = frame

    base = frames.pop("d")
    assert IMP in base.columns, f"wave {wave}: the d-file has no {IMP} column"
    implicates = sorted(base[IMP].unique())
    assert implicates == list(range(1, C["N_IMPLICATES"] + 1)), (
        f"wave {wave}: impid takes the values {implicates}, expected 1 to {C['N_IMPLICATES']}")
    per_household = base.groupby(HH)[IMP].nunique()
    assert (per_household == C["N_IMPLICATES"]).all(), (
        f"wave {wave}: {int((per_household != C['N_IMPLICATES']).sum())} households lack an implicate")

    merged = base
    for kind, frame in frames.items():
        key = [k for k in (HH, IMP) if k in frame.columns]
        rows_before = len(merged)
        merged = merged.merge(frame, on=key, how="left",
                              validate="1:1" if IMP in key else "m:1", indicator=True)
        unmatched = int((merged["_merge"] == "left_only").sum())
        merged = merged.drop(columns="_merge")
        assert len(merged) == rows_before, f"wave {wave}: merging the {kind}-file changed the rows"
        if kind == "h":
            assert unmatched == 0, f"wave {wave}: {unmatched} d-file rows have no h-file row"
        report(f"wave {wave}: merged {kind}-file, rows without a match: {unmatched}")

    merged.insert(0, "wave", wave)
    n_households = merged[HH].nunique()
    valid = merged.loc[merged[IMP] == 1, "self_decile"].between(1, 10).sum()
    report(f"wave {wave}: {n_households} households, {len(merged)} rows; "
           f"valid answers to the decile question (implicate 1): {int(valid)}")
    if valid == 0:
        report(f"wave {wave}: no valid answers to the decile question, wave not used")
        continue
    waves.append(merged)

assert waves, "No wave holds valid answers to the decile question (dhi0750)."
loaded = pd.concat(waves, ignore_index=True)


# Save ----------------------------------------------------------------------
S["ensure_dir"](S["INTERIM_DATA_DIR"])
loaded.to_pickle(S["LOADED_DATA_FILE"])
report(f"Stage 1_1 done: waves used {sorted(loaded['wave'].unique().tolist())}, "
       f"{len(loaded)} rows, {loaded.shape[1]} columns. Wrote {S['LOADED_DATA_FILE'].name} "
       "to the work folder.")
