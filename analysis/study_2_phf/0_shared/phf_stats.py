# phf_stats.py: statistical helpers the PHF stages share.
# Weighted ranks and quantiles, weighted least squares with clustered standard
# errors, Rubin's rules over implicates, Holm's correction. No data access here.
# Reads: nothing. Writes: nothing. Used by 2_1, 3_1 and check_pipeline_synthetic.py.

import math

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import linalg, stats


# Weighted ranks ------------------------------------------------------------
def weighted_midrank(values, weights):
    """Share of weight strictly below each value plus half the weight of its tie group.

    Returns a number in (0, 1) per element: the household's position in the
    weighted distribution. Tied values share one position.
    """
    v = np.asarray(values, dtype=float)
    w = np.asarray(weights, dtype=float)
    if np.isnan(v).any() or np.isnan(w).any():
        raise ValueError("weighted_midrank: values and weights must not be missing")
    order = np.argsort(v, kind="mergesort")
    v_sorted, w_sorted = v[order], w[order]
    unique_values, first = np.unique(v_sorted, return_index=True)
    group_weight = np.add.reduceat(w_sorted, first)
    weight_below = np.concatenate([[0.0], np.cumsum(group_weight)[:-1]])
    position = (weight_below + group_weight / 2) / w_sorted.sum()
    return position[np.searchsorted(unique_values, v)]


def position_in(x, ref_values, ref_weights):
    """Position of each x in a weighted reference distribution (same rule as above).

    Missing x stay missing.
    """
    v = np.asarray(ref_values, dtype=float)
    w = np.asarray(ref_weights, dtype=float)
    x = np.asarray(x, dtype=float)
    order = np.argsort(v, kind="mergesort")
    v_sorted, w_sorted = v[order], w[order]
    cum = np.concatenate([[0.0], np.cumsum(w_sorted)])
    low = np.searchsorted(v_sorted, x, side="left")
    high = np.searchsorted(v_sorted, x, side="right")
    position = (cum[low] + (cum[high] - cum[low]) / 2) / cum[-1]
    position[np.isnan(x)] = np.nan
    return position


def decile_of(position):
    """Decile 1 to 10 from a position in (0, 1); missing stays missing."""
    p = np.asarray(position, dtype=float)
    out = np.floor(p * 10) + 1
    return np.clip(out, 1, 10)


def bin_of(position, n_bins):
    """Bin 1 to n_bins from a position in (0, 1)."""
    p = np.asarray(position, dtype=float)
    return np.clip(np.floor(p * n_bins) + 1, 1, n_bins)


def weighted_quantile(values, weights, q):
    """Smallest value at which the cumulative weight share reaches q."""
    v = np.asarray(values, dtype=float)
    w = np.asarray(weights, dtype=float)
    keep = ~np.isnan(v)
    v, w = v[keep], w[keep]
    order = np.argsort(v, kind="mergesort")
    v_sorted = v[order]
    cum_share = np.cumsum(w[order]) / w.sum()
    return float(v_sorted[np.searchsorted(cum_share, q, side="left")])


def weighted_mean(values, weights):
    v = np.asarray(values, dtype=float)
    w = np.asarray(weights, dtype=float)
    keep = ~np.isnan(v)
    return float(np.sum(v[keep] * w[keep]) / np.sum(w[keep]))


# Regression ----------------------------------------------------------------
def fit_wls_cluster(y, X, weights, groups):
    """WLS with standard errors clustered by groups. Returns params, cov, nobs, clusters."""
    if len(y) != len(X) or len(y) != len(weights) or len(y) != len(groups):
        raise ValueError("fit_wls_cluster: y, X, weights and groups differ in length")
    if np.isnan(np.asarray(y, dtype=float)).any():
        raise ValueError("fit_wls_cluster: y has missing values")
    codes, _ = pd.factorize(pd.Series(groups), sort=True)
    model = sm.WLS(np.asarray(y, dtype=float), X.astype(float), weights=np.asarray(weights, dtype=float))
    fit = model.fit(cov_type="cluster", cov_kwds={"groups": codes})
    params = pd.Series(fit.params, index=X.columns)
    cov = pd.DataFrame(fit.cov_params(), index=X.columns, columns=X.columns)
    return params, cov, int(fit.nobs), int(codes.max() + 1)


def design_matrix(df, continuous, categorical):
    """Constant, continuous regressors and dummies (first level dropped) per categorical."""
    parts = [pd.Series(1.0, index=df.index, name="const")]
    for name in continuous:
        parts.append(df[name].astype(float).rename(name))
    for name in categorical:
        dummies = pd.get_dummies(df[name].astype(str), prefix=name, drop_first=True, dtype=float)
        parts.append(dummies)
    X = pd.concat(parts, axis=1)
    # Drop dummy columns that are all zero in this sample (empty cells).
    keep = [c for c in X.columns if c == "const" or c in continuous or X[c].abs().sum() > 0]
    X = X[keep]
    # Drop dummy columns that are linear combinations of others. Two sets of
    # wave-specific fixed effects (decile by wave, income decile by wave) both
    # contain the wave dummies, so one column per wave is redundant. Pivoted QR
    # keeps a full-rank set. A regressor of interest must never be the one dropped.
    _, r, pivot = linalg.qr(X.to_numpy(dtype=float), mode="economic", pivoting=True)
    diag = np.abs(np.diag(r))
    rank = int((diag > diag.max() * 1e-10).sum())
    kept = sorted(pivot[:rank])
    dropped = [X.columns[i] for i in pivot[rank:]]
    lost = [c for c in dropped if c in continuous or c == "const"]
    if lost:
        raise ValueError(f"design_matrix: {lost} are collinear with the fixed effects")
    return X.iloc[:, kept]


# Combining implicates --------------------------------------------------------
def rubin(estimates, variances):
    """Rubin's rules for one scalar quantity over M implicates."""
    q = np.asarray(estimates, dtype=float)
    u = np.asarray(variances, dtype=float)
    if (u < 0).any() or np.isnan(u).any() or np.isnan(q).any():
        raise ValueError("rubin: a variance is negative or an estimate missing (singular model?)")
    m = len(q)
    q_bar = float(q.mean())
    u_bar = float(u.mean())
    b = float(q.var(ddof=1)) if m > 1 else 0.0
    total = u_bar + (1 + 1 / m) * b
    se = math.sqrt(total)
    if b > 0 and u_bar > 0:
        r = (1 + 1 / m) * b / u_bar
        df = (m - 1) * (1 + 1 / r) ** 2
        t_stat = q_bar / se
        p = float(2 * stats.t.sf(abs(t_stat), df))
        crit = float(stats.t.ppf(0.975, df))
        fmi = (r + 2 / (df + 3)) / (r + 1)
    else:
        df = math.inf
        t_stat = q_bar / se if se > 0 else math.nan
        p = float(2 * stats.norm.sf(abs(t_stat)))
        crit = float(stats.norm.ppf(0.975))
        fmi = 0.0
    return {"est": q_bar, "se": se, "df": df, "t": t_stat, "p": p,
            "ci_lo": q_bar - crit * se, "ci_hi": q_bar + crit * se,
            "mde": 2.8 * se, "fmi": fmi, "m": m}


def holm(p_values):
    """Holm-adjusted p-values for a dict name -> p."""
    items = sorted(p_values.items(), key=lambda kv: kv[1])
    m = len(items)
    adjusted, running = {}, 0.0
    for i, (name, p) in enumerate(items):
        running = max(running, min(1.0, (m - i) * p))
        adjusted[name] = running
    return adjusted


def stars(p):
    if p < 0.01:
        return "***"
    if p < 0.05:
        return "**"
    if p < 0.1:
        return "*"
    return ""
