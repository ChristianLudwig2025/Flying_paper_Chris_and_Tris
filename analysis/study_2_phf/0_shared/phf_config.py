# phf_config.py: what the PHF stages read and the rules they apply.
# Hand-made input (written from the PHF documentation, read by every stage,
# produced by none). Plan: claude/analysis_plan.md, Part 3. Sources, all public
# and checked on 23.12.2026:
#   UG  = PHF User Guide v5.0 (June 2025)
#   DV  = PHF List of derived variables v3.0 (November 2019)
#   CB3 = PHF codebook wave 3 (English), CB5 = PHF codebook wave 5 (English, preliminary)
#   MB19 = Bundesbank Monthly Report April 2019, MB23 = Monthly Report April 2023
# Stage 1 checks every name against the SUF on the author's laptop and stops
# with a list of what it could not find. If a name differs in your SUF version,
# add the right one to the front of its candidate list here.

import math


# Files -------------------------------------------------------------------
# UG § 3: "PHF_SUF_W1-W5_h_wave1_v1_0.dta" etc.; h, p, m, d, w files per wave.
FILE_PATTERN = "PHF_SUF_W1-W5_{file}_wave{wave}_v1_0.dta"

# Waves to look in, with their survey year. dhi0750 is new in wave 3 (UG table
# 4); CB3 and CB5 document it, and UG lists no deletion in wave 4. Stage 1
# reports which of these waves hold valid answers; only those are used.
WAVES = {3: 2017, 4: 2021, 5: 2023}

N_IMPLICATES = 5   # UG § 5.2: five implicates, variable impid


# Keys --------------------------------------------------------------------
HH_ID = "hhid"        # UG § 6.1: unique household identifier
IMPLICATE = "impid"   # UG § 5.2
PERSON_ID = "pid"     # UG § 6.1: pid 1 is the financially knowledgeable person
FKP_PID = 1


# Variables: concept -> (candidate names, first one found is used; files to look in)
# Person files (m, p): only the row with pid == FKP_PID is kept.
VARIABLES = {
    # Weight and design (UG § 8.1 weight exhoch_hh in the h-file; § 6.4 sample point p_nr)
    "weight":         (["exhoch_hh"], ["h", "d"]),
    "psu":            (["p_nr"], ["h", "d"]),
    # Self-assessments (CB3/CB5 questions 2.12 and 2.12A)
    "self_decile":    (["dhi0750"], ["h"]),     # 1 = bottom 10 %, 10 = top 10 %
    "self_eur":       (["dhi0700"], ["h"]),     # own estimate of net wealth, EUR
    # Flags (UG § 7: name + "fl"; imputed if >= 2000). Optional, see OPTIONAL.
    "self_decile_fl": (["dhi0750fl"], ["h"]),
    "self_eur_fl":    (["dhi0700fl"], ["h"]),
    # Derived wealth and income (DV; UG v5.0 also writes da3001, so both spellings)
    "net_wealth":     (["dn3001"], ["d"]),
    "gross_assets":   (["dda3001", "da3001"], ["d"]),
    "hmr_value":      (["dda1110", "da1110"], ["d"]),
    "other_re_value": (["dda1120", "da1120"], ["d"]),
    "hmr_mortgage":   (["ddl1110", "dl1110"], ["d"]),
    "income":         (["ddi2000", "di2000"], ["d"]),
    "hh_size":        (["ddh0001", "dh0001"], ["d"]),
    # Controls (UG § 6.5 region bland, four groups; CB3 ra0300 age from the
    # household matrix; CB3/CB5 dpa0300 highest school degree)
    "region":         (["bland"], ["h", "d"]),
    "age_fkp":        (["ra0300"], ["m", "p"]),
    "school_fkp":     (["dpa0300"], ["m", "p"]),
}

# Concepts the run can do without. Without a flag variable, a self-assessment
# counts as imputed when it differs across the five implicates (imputed values
# are drawn anew in each implicate, UG § 5.2); the run report says so.
OPTIONAL = {"self_decile_fl", "self_eur_fl"}

# Survey answers whose negative values are missing codes (UG § 6.2: -1 don't
# know, -2 no answer, -3 filtered, -4 to -7 special codes). Derived amounts in
# the d-file are NOT in this list: net wealth can be truly negative.
MISSING_CODES = [-1, -2, -3, -4, -5, -6, -7]
APPLY_MISSING_CODES = ["self_decile", "self_eur", "region", "age_fkp", "school_fkp"]

IMPUTED_FLAG_FROM = 2000   # UG § 7.2: imputed values have flags >= 2000


# Published benchmarks for the checks (analysis plan Part 3, K1 and K2) -----
# K1: weighted median of net wealth, EUR, by wave.
BENCHMARK_MEDIAN_NET_WEALTH = {
    3: (70_800, "MB19: median net wealth 2017"),
    4: (106_600, "MB23: median net wealth 2021"),
}
K1_TOLERANCE = 0.10        # relative deviation that stops the run
# K2: in 2017 under 3 % placed themselves in deciles 9 or 10 (MB19, box).
K2_WAVE = 3
K2_TOP2_MAX = 0.05
# K3: weighted share of households in each actual decile.
K3_DECILE_SHARE_RANGE = (0.05, 0.15)


# Rules of the analysis plan ------------------------------------------------
LEVEL_FLOOR_EUR = 5_000             # level sample: dn3001 >= this
ROBUST_FLOORS_EUR = [0, 25_000]     # robustness (iv); 0 means dn3001 > 0
WINSOR_QUANTILES = (0.01, 0.99)     # log ratio, within wave and implicate
HAIRCUTS = [0.10, 0.20]             # robustness (iii)
PERCENTILE_BINS = 50                # robustness (ii)
MIN_CELL = 20   # smallest cell shown; to be checked against the PHF usage agreement

# Criteria (plan Part 3): smallest housing gap we would care about, per 100
# percentage points of real estate share. Both CIs above these = "no gap".
SMALLEST_GAP = {"gap_rank": -0.25, "log_ratio": -0.10}

# Control categories (plan Part 3, Spec 2)
AGE_EDGES = [-math.inf, 35, 45, 55, 65, 75, math.inf]
AGE_LABELS = ["<35", "35-44", "45-54", "55-64", "65-74", "75+"]
SCHOOL_GROUPS = {1: "low", 2: "low", 8: "low", 3: "middle", 4: "middle",
                 5: "high", 6: "high", 7: "other"}   # CB3 dpa0300 codes
HH_SIZE_CAP = 5                     # 5 means 5 or more
