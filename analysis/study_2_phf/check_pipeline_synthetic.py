# check_pipeline_synthetic.py: known-answer test of the PHF pipeline on FAKE data.
# Not a stage. Copies this study folder (without config_local.py) into a new
# temporary folder outside the repository, writes fake PHF-like Stata files
# there, runs the copy and checks the results. It never reads phf_dir or
# work_dir of config_local.py, so it is safe to run anywhere, also by Claude.
#
# Runs:
#   effect   built-in housing gap: the own estimate falls by 0.30 log points per
#            100 pp real estate share. Expect: H1b within 3 SE of -0.30, wave 4
#            (no answers) dropped, an extra h-file column never loaded.
#   null     the same households and draws without the gap (same seed).
#            Expect: H1a and H1b within 3 SE of 0 (no bias from the design).
#   paired   effect minus null: H1b moves by -0.30 (within 0.03; only rounding and
#            winsorizing differ), H1a moves down (the gap lowers the rank gap).
#   reversed decile answers coded 10 = bottom. Expect: the run stops at K2.
#   missing  the region variable left out. Expect: stage 1 stops with the list.
# Usage, from the project root:
#   uv run python analysis/study_2_phf/check_pipeline_synthetic.py [--keep]
# Reads: this study folder. Writes: only inside the temporary folder (deleted
# after a successful check unless --keep, kept and printed after a failure).

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd


STUDY = Path(__file__).resolve().parent
REPO = STUDY.parents[1]
B_TRUE = -0.30
PUBLISHED_MEDIAN = {3: 70_800, 4: 106_600, 5: 100_000}
N_HOUSEHOLDS = 2500
N_IMPLICATES = 5


# Fake data -------------------------------------------------------------------
def weighted_median(values, weights):
    order = np.argsort(values)
    cum = np.cumsum(weights[order]) / weights.sum()
    return values[order][np.searchsorted(cum, 0.5)]


def round_two_digits(x):
    """Round to two significant digits, as the SUF does (there: randomly)."""
    x = np.asarray(x, dtype=float)
    out = np.zeros_like(x)
    nz = x != 0
    digits = np.floor(np.log10(np.abs(x[nz])))
    scale = 10.0 ** (digits - 1)
    out[nz] = np.round(x[nz] / scale) * scale
    return out


def make_fake_phf(folder, seed, b_true=B_TRUE, reverse_coding=False, drop=None):
    """Write fake PHF-like h-, d- and m-files for waves 3, 4 and 5."""
    folder.mkdir(parents=True)
    rng = np.random.default_rng(seed)
    sig = lambda v: 1 / (1 + np.exp(-v))
    for wave in (3, 4, 5):
        n = N_HOUSEHOLDS
        hhid = wave * 100_000 + np.arange(1, n + 1)
        rich = rng.random(n) < 0.3                          # oversampled stratum
        weight = np.where(rich, 2_000.0, 9_000.0) * rng.uniform(0.8, 1.2, n)
        psu = wave * 1_000 + rng.integers(1, 251, n)
        z = rng.normal(0, 1, n) + 1.0 * rich
        owner = rng.random(n) < sig(-0.3 + 1.2 * z)
        hmr = owner * np.exp(12.3 + 0.35 * z + 0.4 * rng.normal(0, 1, n))
        ore = (rng.random(n) < sig(-2.5 + 1.0 * z)) * np.exp(11.8 + 0.3 * z + 0.5 * rng.normal(0, 1, n))
        fin = np.exp(9.5 + 1.0 * z + 1.0 * rng.normal(0, 1, n))
        mortgage = owner * (rng.random(n) < sig(0.3 - 0.5 * z)) * hmr * rng.uniform(0.1, 0.8, n)
        cdebt = (rng.random(n) < 0.25) * np.exp(8.5 + rng.normal(0, 1, n))
        net = hmr + ore + fin - mortgage - cdebt
        scale = PUBLISHED_MEDIAN[wave] / weighted_median(net, weight)
        hmr, ore, fin, mortgage, cdebt = (v * scale for v in (hmr, ore, fin, mortgage, cdebt))
        income = np.exp(10.5 + 0.3 * z + 0.4 * rng.normal(0, 1, n))
        hh_size = np.minimum(1 + rng.poisson(1.0, n), 7)
        age = rng.integers(25, 91, n)
        school = rng.choice([1, 2, 3, 4, 5, 6, 7, 8], n, p=[.01, .25, .3, .05, .1, .25, .02, .02])
        region = rng.integers(1, 5, n)

        # Implicates: financial assets drawn anew, the rest fixed.
        fin_m = [fin * np.exp(rng.normal(0, 0.05, n)) for _ in range(N_IMPLICATES)]
        gross_m = [hmr + ore + f for f in fin_m]
        net_m = [g - mortgage - cdebt for g in gross_m]
        s_re = (hmr + ore) / gross_m[0]

        # Own euro estimate (not imputed: the same in every implicate).
        base = np.maximum(net_m[0], 2_000)
        self_eur = round_two_digits(np.exp(np.log(base) - 0.1 + b_true * s_re + rng.normal(0, 0.5, n)))
        # Decile placement as in MB19: about right at the bottom, compressed
        # above the middle (under 3 % in deciles 9 and 10).
        order = np.argsort(net_m[0])
        cum = np.cumsum(weight[order]) / weight.sum()
        pos = np.interp(self_eur, net_m[0][order], cum)
        implied = np.clip(np.floor(pos * 10) + 1, 1, 10)
        shifted = np.where(implied <= 5, implied, 5 + 0.4 * (implied - 5))
        self_dec = np.clip(np.round(shifted + rng.normal(0, 0.8, n)), 1, 10)
        if reverse_coding:
            self_dec = 11 - self_dec

        # Item non-response and imputation.
        u_eur, u_dec = rng.random(n), rng.random(n)
        eur_dk, eur_imp = u_eur < 0.10, (u_eur >= 0.10) & (u_eur < 0.14)
        dec_dk, dec_imp = u_dec < 0.06, (u_dec >= 0.06) & (u_dec < 0.09)

        h_rows, d_rows, m_rows = [], [], []
        spelling = "dda" if wave in (3, 4) else "da"
        for m in range(1, N_IMPLICATES + 1):
            e = self_eur.copy()
            e[eur_dk] = -1
            e[eur_imp] = round_two_digits(np.exp(rng.normal(11, 1, eur_imp.sum())))
            d = self_dec.copy()
            d[dec_dk] = -1
            d[dec_imp] = rng.integers(1, 11, dec_imp.sum())
            if wave == 4:                                  # questions not asked
                e[:], d[:] = -3, -3
            h_rows.append(pd.DataFrame({
                "hhid": hhid, "impid": m, "exhoch_hh": weight, "p_nr": psu,
                "dhi0750": d, "dhi0750fl": np.where(dec_imp, 2000, np.where(dec_dk, 1000, 1)),
                "dhi0700": e, "dhi0700fl": np.where(eur_imp, 2000, np.where(eur_dk, 1000, 1)),
                "bland": region, "secret_extra": rng.normal(0, 1, n)}))
            d_rows.append(pd.DataFrame({
                "hhid": hhid, "impid": m, "dn3001": round_two_digits(net_m[m - 1]),
                f"{spelling}3001": round_two_digits(gross_m[m - 1]),
                f"{spelling}1110": round_two_digits(hmr), f"{spelling}1120": round_two_digits(ore),
                f"{spelling[:-1]}l1110": round_two_digits(mortgage),
                f"{spelling[:-1]}i2000": round_two_digits(income),
                f"{spelling[:-1]}h0001": hh_size}))
        for i in range(n):
            for pid in range(1, hh_size[i] + 1):
                m_rows.append((hhid[i], pid, age[i] if pid == 1 else rng.integers(0, 90),
                               school[i] if pid == 1 else rng.choice([1, 2, 3, 6, -3])))
        h = pd.concat(h_rows, ignore_index=True)
        dfile = pd.concat(d_rows, ignore_index=True)
        mfile = pd.DataFrame(m_rows, columns=["hhid", "pid", "ra0300", "dpa0300"])
        if wave in (3, 4):                                 # wave 5's m-file has no impid
            mfile = pd.concat([mfile.assign(impid=m) for m in range(1, N_IMPLICATES + 1)], ignore_index=True)
        if drop:
            h = h.drop(columns=[c for c in [drop] if c in h.columns])
        for kind, frame in (("h", h), ("d", dfile), ("m", mfile)):
            frame.to_stata(folder / f"PHF_SUF_W1-W5_{kind}_wave{wave}_v1_0.dta", write_index=False, version=118)


# Running a copy of the study ---------------------------------------------------
def run_copy(tmp_root, label, **fake):
    root = tmp_root / label
    study_copy = root / "repo" / "analysis" / "study_2_phf"
    shutil.copytree(STUDY, study_copy, ignore=shutil.ignore_patterns(
        "config_local.py", "__pycache__", "*.pdf", "*.tex", "*.txt", "check_pipeline_synthetic.py"))
    make_fake_phf(root / "fake_suf", seed=fake.pop("seed", 20261223), **fake)
    (study_copy / "config_local.py").write_text(
        f'phf_dir = r"{root / "fake_suf"}"\nwork_dir = r"{root / "work"}"\n', encoding="utf-8")
    done = subprocess.run([sys.executable, str(study_copy / "run_phf.py")], capture_output=True,
                          text=True, encoding="utf-8", errors="replace", timeout=1800)
    return done.returncode, done.stdout + done.stderr, root


def estimate(results, name):
    row = results["models"].query("name == @name and quantity == 's_re'").iloc[0]
    return row["est"], row["se"], row["p"]


tmp_root = Path(tempfile.mkdtemp(prefix="phf_synthetic_check_"))
assert not tmp_root.resolve().is_relative_to(REPO.resolve()), "temporary folder inside the repository"
print(f"Temporary folder (fake data only): {tmp_root}")
outcomes = []

# effect
code, out, root = run_copy(tmp_root, "effect")
ok = code == 0 and "PHF study finished" in out
if ok:
    res = pd.read_pickle(root / "work" / "7_objects" / "phf_results.pkl")
    loaded = pd.read_pickle(root / "work" / "2_interim_data_steps" / "phf_loaded.pkl")
    res_effect = res
    b, se, _ = estimate(res, "H1b")
    out_dir = root / "repo" / "analysis" / "study_2_phf" / "5_tables"
    tables = [out_dir / "tab_phf_by_decile.tex", out_dir / "tab_phf_housing_gap.tex",
              out_dir / "appendix" / "tab_phf_robustness.tex"]
    tables = [t for t in tables if t.exists() and t.stat().st_size > 0]
    checks = {
        f"H1b {b:+.3f} (SE {se:.3f}) within 3 SE of {B_TRUE}": abs(b - B_TRUE) < 3 * se,
        f"waves used {res['waves']} = [3, 5]": res["waves"] == [3, 5],
        "extra h-file column not loaded": "secret_extra" not in loaded.columns,
        "every estimate combines 5 implicates": bool((res["models"]["m"] == 5).all()),
        f"3 tables written ({len(tables)})": len(tables) == 3,
        "figure written": (root / "repo" / "analysis" / "study_2_phf" / "6_plots" / "fig_phf_gap_by_decile.pdf").exists(),
        "K1, K2, K3, K4 reported as passed": all(k in out for k in ("K1 wave 3", "K2 wave 3", "K3 passed", "K4 passed")),
    }
    for text, passed in checks.items():
        print(f"  effect: {'ok  ' if passed else 'FAIL'} {text}")
    ok = all(checks.values())
else:
    print(out[-3000:])
outcomes.append(("effect run", ok))

# null, same seed as the effect run
code, out, root = run_copy(tmp_root, "null", b_true=0.0)
ok = code == 0
if ok:
    res = pd.read_pickle(root / "work" / "7_objects" / "phf_results.pkl")
    for name in ("H1a", "H1b"):
        b, se, _ = estimate(res, name)
        passed = abs(b) < 3 * se
        print(f"  null:   {'ok  ' if passed else 'FAIL'} {name} {b:+.3f} (SE {se:.3f}) within 3 SE of 0")
        ok = ok and passed
    if outcomes[0][1]:
        d_level = estimate(res_effect, "H1b")[0] - estimate(res, "H1b")[0]
        d_rank = estimate(res_effect, "H1a")[0] - estimate(res, "H1a")[0]
        paired = {f"H1b effect minus null {d_level:+.3f} within 0.03 of {B_TRUE}": abs(d_level - B_TRUE) < 0.03,
                  f"H1a effect minus null {d_rank:+.3f} below 0": d_rank < 0}
        for text, passed in paired.items():
            print(f"  paired: {'ok  ' if passed else 'FAIL'} {text}")
        outcomes.append(("paired comparison", all(paired.values())))
else:
    print(out[-3000:])
outcomes.append(("null run", ok))

# planted defects
code, out, _ = run_copy(tmp_root, "reversed", reverse_coding=True)
outcomes.append(("reversed coding stops at K2", code != 0 and "K2 failed" in out))
code, out, _ = run_copy(tmp_root, "missing", drop="bland")
outcomes.append(("missing variable stops stage 1", code != 0 and "were not found" in out and "region" in out))

print("")
for text, passed in outcomes:
    print(f"{'ok  ' if passed else 'FAIL'} {text}")
if all(p for _, p in outcomes) and "--keep" in sys.argv:
    print(f"All checks passed. Temporary folder kept (--keep): {tmp_root}")
elif all(p for _, p in outcomes):
    shutil.rmtree(tmp_root)
    print("All checks passed. Temporary folder deleted.")
else:
    raise SystemExit(f"Some checks failed. Fake data and outputs kept in {tmp_root}")
