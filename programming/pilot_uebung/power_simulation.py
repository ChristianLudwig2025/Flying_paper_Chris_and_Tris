# power_simulation.py --------------------------------------------------------
# Power of the pilot design (claude/analysis_plan.md, Part 1) by simulation.
# Each simulated participant rates 10 vignettes: 2 cash only, 4 with an
# owner-occupied flat, 2 with a rented-out flat, 2 with locked pension savings.
# Outcome: perceived wealth decile, modelled as linear in euros with a
# participant intercept. The owner-occupied flat counts lambda times a euro on
# the account. Test of H1: beta_owner - beta_cash = 0, OLS with participant
# fixed effects, standard errors clustered by participant, two-sided 5 %.
# Reads: nothing. Writes: nothing (prints a table).
# The assumed slope and residual SD are guesses; the pilot replaces them.
# Run from the project root: uv run python programming/pilot_uebung/power_simulation.py
# Pessimistic scenario:      uv run python programming/pilot_uebung/power_simulation.py 0.5 1.8

import sys

import numpy as np
import pandas as pd
import statsmodels.api as sm

# Design (amounts in 100,000 EUR; must match programming/pilot_uebung/fragebogen.md)
CASH_ONLY_RANGE = (1.3, 6.0)   # cash-only vignettes: total wealth on the account
MIXED_CASH_RANGE = (0.1, 2.0)  # mixed vignettes: account part
ASSET_RANGE = (1.2, 4.0)       # mixed vignettes: flat or pension part
VIGNETTE_TYPES = ["cash"] * 2 + ["owner"] * 4 + ["rented"] * 2 + ["pension"] * 2

# Assumptions (guesses, to be replaced by the pilot's estimates). A scenario can
# be given on the command line: power_simulation.py <slope> <residual SD>
SLOPE_CASH = float(sys.argv[1]) if len(sys.argv) > 1 else 0.9   # deciles per 100,000 EUR on the account
RESIDUAL_SD = float(sys.argv[2]) if len(sys.argv) > 2 else 1.2  # within-person residual SD, in deciles
PERSON_SD = 1.0           # SD of participant intercepts, in deciles
N_PARTICIPANTS = [30, 60, 100]
LAMBDAS = [0.6, 0.7, 0.8, 1.0]   # 1.0 = no discount: the rejection rate must be about 5 %
N_REPLICATIONS = 400
SEED = 20261223


def simulate_once(rng, n_participants, owner_lambda):
    """One simulated pilot: returns the p-value of H1."""
    rows = []
    for person in range(n_participants):
        intercept = rng.normal(0, PERSON_SD)
        for vignette_type in VIGNETTE_TYPES:
            if vignette_type == "cash":
                cash, asset = rng.uniform(*CASH_ONLY_RANGE), 0.0
            else:
                cash, asset = rng.uniform(*MIXED_CASH_RANGE), rng.uniform(*ASSET_RANGE)
            weight = owner_lambda if vignette_type == "owner" else 1.0
            decile = intercept + SLOPE_CASH * (cash + weight * asset) + rng.normal(0, RESIDUAL_SD)
            rows.append({
                "person": person, "cash": cash,
                "a_owner": asset * (vignette_type == "owner"),
                "a_rented": asset * (vignette_type == "rented"),
                "a_pension": asset * (vignette_type == "pension"),
                "decile": decile,
            })
    data = pd.DataFrame(rows)
    assert len(data) == n_participants * len(VIGNETTE_TYPES), "wrong number of simulated rows"
    # Participant fixed effects by demeaning within participant (same slopes as dummies, faster).
    columns = ["decile", "cash", "a_owner", "a_rented", "a_pension"]
    demeaned = data[columns] - data.groupby("person")[columns].transform("mean")
    regressors = demeaned[["cash", "a_owner", "a_rented", "a_pension"]]
    fit = sm.OLS(demeaned["decile"], regressors).fit(
        cov_type="cluster", cov_kwds={"groups": data["person"]})
    return float(fit.t_test("a_owner - cash = 0").pvalue)


rng = np.random.default_rng(SEED)
results = []
for n_participants in N_PARTICIPANTS:
    for owner_lambda in LAMBDAS:
        p_values = [simulate_once(rng, n_participants, owner_lambda) for _ in range(N_REPLICATIONS)]
        results.append({
            "participants": n_participants,
            "lambda_owner": owner_lambda,
            "rejection_rate": np.mean(np.array(p_values) < 0.05),
        })

table = pd.DataFrame(results).pivot(index="participants", columns="lambda_owner", values="rejection_rate")

# Report what this run did --------------------------------------------------
print(f"Power of the H1 test (share of {N_REPLICATIONS} simulated pilots with p < 0.05)")
print(f"Assumed: slope {SLOPE_CASH} deciles per 100,000 EUR, residual SD {RESIDUAL_SD}, "
      f"person SD {PERSON_SD}, 10 vignettes per participant, seed {SEED}")
print("Columns: lambda of the owner-occupied flat (1.0 = no discount, should be near 0.05)")
print(table.round(2).to_string())
size_check = table[1.0]
assert (size_check < 0.10).all(), "rejection rate without an effect is far above 5 %: the test is miscalibrated"
