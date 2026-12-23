# Analysis plan

Written before any outcome data exist, one part per study phase, and registered before data
collection. Changes after registration go into `claude/analysis_plan_deviations.md`.
Design background: `claude/besprechung_vermoegenswahrnehmung.md`.

## Part 1: Pilot (vignettes, students in Tristan's tutorial)

Draft of 23.12.2026, not registered. Questionnaire and randomization:
`programming/pilot_uebung/fragebogen.md`. Purpose: comprehension, duration, and a first
estimate of the housing discount and its noise for the BOP-HH proposal (February 2027).

### Registration
AsPredicted (or OSF), before the first tutorial session, no data collected yet. Embargo
until the paper.

### Design
- Within-subject vignette experiment with one between-subject factor.
- Each participant rates 10 fictitious households in random order: 2 cash only, 4 with an
  owner-occupied flat, 2 with a rented-out flat, 2 with private pension savings locked until
  age 67.
- Amounts drawn uniformly, rounded to 1,000 EUR. Cash only: 130,000 to 600,000 EUR on the
  account. Mixed: account 10,000 to 200,000 EUR, second asset 120,000 to 400,000 EUR, drawn
  independently. To be aligned with the PHF 2023 decile limits before registration.
- Fixed background in every vignette: couple aged 52, children moved out, no debt, the same
  monthly income left after all housing costs (2,400 EUR), so saved rent and rental income
  cannot explain differences.
- Between-subject factor (participant level, 50:50): a definition of wealth shown (D = 1)
  or not (D = 0).
- Units: randomization by vignette (type, amounts, order) and by participant (D);
  observation = vignette.
- Sample: everyone present in Tristan's tutorial session(s) who consents. Expected N: to be
  filled in (Tristan).

### Outcomes
- Y1, primary: perceived wealth decile in Germany, 1 to 10 (F1).
- Y2, secondary: how wealthy the household is, 0 to 10 (F2).
- Further measures (exploratory): comprehension (F3), whether a self-used flat, a rented-out
  flat and locked pension savings count as wealth (F4), perceived threshold of the top 10 %
  (F5), free text (F6), duration.

### Hypotheses
- **H1 (primary).** A euro in an owner-occupied flat raises the perceived decile less than a
  euro on the account: beta_O < beta_C, so lambda_O = beta_O / beta_C < 1.
- **H2 (secondary, own use).** A euro in an owner-occupied flat counts less than a euro in a
  rented-out flat: beta_O < beta_R.
- **H3 (secondary, illiquidity).** A euro of locked pension savings counts less than a euro
  on the account: beta_P < beta_C.
- **Exploratory.** E1 the discount is smaller when the definition is shown (D = 1). E2 the
  same models with Y2. E3 heterogeneity by parents' home ownership (F9) and semester (F8).
  E4 participants who answer "no" or "less than its value" in F4a show a larger individual
  discount. E5 lambda_R compared with 1.
- **What the pilot can and cannot show** (literature: `literature/vermoegenswahrnehmung_immobilien.md`).
  Every component and its market value is shown, so the vignettes test valuation mechanisms
  (illiquidity: H3; own use: H2; mental accounting and labels), not inattention. A null result
  for H1 does not speak against households forgetting their home when estimating their own
  wealth; that is tested by the reminder arms of the BOP-HH module.

### Equations
Primary (H1 to H3), amounts in 100,000 EUR:

    Y1_ij = alpha_i + beta_C C_ij + beta_O A_ij O_ij + beta_R A_ij R_ij + beta_P A_ij P_ij + e_ij

i = participant, j = vignette, C = account, A = second asset, O, R, P = indicators of its
type, alpha_i = participant fixed effects. OLS, standard errors clustered by participant.
H1: Wald test of beta_O - beta_C = 0, two-sided, alpha = 0.05, predicted sign negative.
lambda_O with a delta-method confidence interval. H2 and H3 the same way.
E1: the four slopes interacted with D (the main effect of D is absorbed by alpha_i).

### Multiple testing
Primary family {H1}: no correction. Secondary family {H2, H3}: Holm. Exploratory: no
correction, described as exploratory.

### Sample rules
- Inclusion: consent given and Y1 answered for at least 8 of the 10 vignettes.
- Main specification keeps everyone who meets the inclusion rule. Robustness excludes (a)
  participants who fail the comprehension check F3, (b) participants who take less than 90
  seconds for all ten vignettes together (9 seconds per vignette, too fast to read).
- Missing answers: the vignette is left out (listwise at vignette level).
- Outliers: Y1 and Y2 are bounded, none. F5 is winsorized at the 1st and 99th percentile
  for descriptives.
- Several tutorial groups: reported by group, no group effects needed beside alpha_i.

### Power
Simulated (`programming/pilot_uebung/power_simulation.py`, seed 20261223, 400 runs per cell):
share of pilots in which H1 is rejected at 5 %. The slope and the noise are guesses, so two
scenarios:

| Participants | lambda_O = 0.6 | 0.7 | 0.8 | 1.0 (no effect) |
|---|---|---|---|---|
| **Optimistic** (0.9 deciles per 100,000 EUR, residual SD 1.2) | | | | |
| 30 | 1.00 | 0.98 | 0.75 | 0.08 |
| 60 | 1.00 | 1.00 | 0.98 | 0.06 |
| 100 | 1.00 | 1.00 | 1.00 | 0.07 |
| **Pessimistic** (0.5 deciles per 100,000 EUR, residual SD 1.8) | | | | |
| 30 | 0.50 | 0.35 | 0.18 | 0.08 |
| 60 | 0.78 | 0.54 | 0.31 | 0.06 |
| 100 | 0.94 | 0.80 | 0.47 | 0.07 |

Reading: with low noise, 30 students already detect a discount of 30 %. With high noise,
about 100 are needed. Without an effect the test rejects in 6 to 8 % of runs, slightly
above 5 % with few clusters, hence the wild cluster bootstrap below. The pilot is mainly an
estimation exercise: its lambda_O, slope and residual SD feed the power analysis of the
BOP-HH module. The design identifies beta_O partly from comparing vignette types at equal
total wealth, which relies on the linear form, hence robustness (i) and (ii).

### Criteria (fixed before data)
- **C1 comprehension:** at least 80 % pass F3. If the vignettes are understood, expect
  about 90 % or more.
- **C2 the outcome responds to wealth:** beta_C > 0 with p < 0.05. If participants read the
  amounts at all, expect a clearly positive slope (t well above 2).
- **C3 duration:** median at most 12 minutes.
- If C1 to C3 hold, the design goes into the proposal and lambda_O is reported with its
  confidence interval, whatever its value. If C1 or C2 fails, the wording is revised before
  the BOP-HH module (no second run with the same students).

### Robustness (reported regardless of results)
(i) Share specification: Y1_ij = alpha_i + theta ln W_ij + sum over types of phi_T s_ij T_ij
+ e_ij, with W = total wealth and s = share of the second asset. H1 corresponds to phi_O < 0.
(ii) Wealth-quintile fixed effects instead of ln W. (iii) Ordered logit with participant
random intercepts. (iv) Wild cluster bootstrap p-values. (v) The exclusions (a) and (b) above.

### Deviations
None yet.

## Part 2: Main study (BOP-HH module)

Not written yet. Follows the pilot and the Bundesbank's decision on the proposal.

## Part 3: PHF, observational (motivating evidence)

Draft of 23.12.2026, written before anyone in the project has seen PHF microdata on these
questions. Code: `analysis/study_2_phf/` (authors' machines only, CLAUDE.md). Purpose: a
motivating fact for the BOP-HH proposal and the paper. Does the share of real estate in a
household's assets predict how far the household underestimates its own wealth, at equal
actual wealth? Descriptive and conditional, not causal: the RCT is the causal test.

### Registration
Not registered on a platform (observational data that exist already). This part is frozen by
its git commit before the first run on the data. Every later change goes into
`claude/analysis_plan_deviations.md` with its date.

### Data and questions (sources checked 23.12.2026)
- PHF scientific use file, waves with the two self-assessment questions. Both are documented
  in the codebooks of wave 3 (2017) and wave 5 (2023), questions 2.12 and 2.12A. The user
  guide v5.0 lists no deletion in wave 4 (2021). Stage 1 reports in which waves they hold
  answers, and only those waves are used.
  - `dhi0700`, own net wealth in EUR ("How high would you say the net wealth of your
    household is?"). Asked in section 2, before the detailed balance sheet of sections 3 to 5.
    The question shows list 2.5 (real estate, vehicles, businesses, financial assets,
    insurance, less debts).
  - `dhi0750`, decile placement ("Looking at this net worth, what section of Germany's wealth
    distribution do you think your household is in?", 1 = bottom 10 %, 10 = top 10 %).
- Actual wealth from the derived variables (list of derived variables v3.0): net wealth
  `dn3001`, gross assets `dda3001`, main residence `dda1110`, other real estate `dda1120`,
  liabilities `ddl1000`, main-residence mortgages `ddl1110`, gross income `ddi2000`, household
  size `ddh0001`. The user guide v5.0 also writes `da3001` and `dl...`, so stage 1 accepts both
  spellings and reports which one it found.
- Five implicates per household (`impid`), household weight `exhoch_hh`, sample point `p_nr`,
  flag variables `<name>fl` (imputed if the flag is 2000 or more, user guide § 7).
- Why it matters for the RCT: the PHF question lists real estate before asking. So a housing
  gap that survives this reminder is a conservative estimate of what the BOP-HH module can
  find without one.

### Unit, sample rules
- Unit: household in a wave (the financially knowledgeable person answers). All implicates.
- Waves: those in which `dhi0750` has valid answers (stage 1 reports this). Pooled, with wave
  fixed effects.
- Rank sample: `dhi0750` in 1 to 10 and not imputed (flag below 2000), gross assets above 0.
- Level sample: `dhi0700` above 0 and not imputed, gross assets above 0, `dn3001` at least
  5,000 EUR (the log ratio needs a positive base, and both values are randomly rounded to two
  digits in the SUF, so small values are mostly rounding).
- Real estate share above 1 (possible because business wealth enters gross assets as a net
  value) is set to 1. The number of such households is reported.
- Missing controls get their own category, so Specs 1 and 2 use the same households.
- Waves without the questions, and households answering "don't know" or "no answer": left out
  of the models. How often this happens, by real estate share, is reported (E5).

### Variables
- Actual position F: weighted rank of `dn3001` among all households of the same wave and
  implicate (weight `exhoch_hh`, ties share a mid rank). Decile = floor(10 F) + 1. Percentile
  bin = floor(50 F) + 1 (50 bins of 2 percentage points).
- s_RE = (`dda1110` + `dda1120`) / `dda3001`. s_HMR and s_ORE the two parts. Owner = `dda1110` > 0.
- Rank gap = `dhi0750` minus actual decile (from -9 to +9; negative = places itself too low).
- Log ratio = ln(`dhi0700`) minus ln(`dn3001`), winsorized at the weighted 1st and 99th
  percentiles within wave and implicate (negative = underestimates its net wealth).
- Implied decile of the own estimate: the weighted rank of `dhi0700` in the same wave's
  `dn3001` distribution. It splits the rank gap exactly into a level part (implied minus actual
  decile: misjudging one's own wealth) and a distribution part (`dhi0750` minus implied decile:
  misplacing one's own estimate in the distribution).

### Hypotheses
- **H1a (primary).** At equal actual wealth position, a higher real estate share goes with a lower rank
  gap: beta_RE < 0 in the rank equation.
- **H1b (primary).** At equal actual wealth position, a higher real estate share goes with a lower log
  ratio: beta_RE < 0 in the level equation.
- **S1 (secondary, replication of the exploratory dummy result).** Owner instead of s_RE: a
  negative coefficient, (a) rank gap, (b) log ratio.
- **S2 (secondary, own use).** In the level equation with s_HMR and s_ORE separately:
  beta_HMR < beta_ORE (the own home is neglected more than rented-out property; pilot H2).
- **S3 (secondary, channel).** s_RE lowers the level part of the rank gap: beta_RE < 0 with the
  level part as outcome.
- **Exploratory.** E1 the distribution part of the rank gap. E2 s_RE interacted with having a
  mortgage on the main residence. E3 each wave on its own. E4 shares placing themselves too low
  and too high. E5 item non-response of `dhi0700` and `dhi0750` by real estate share (a
  selection check). E6 interaction with the age of the financially knowledgeable person.

### Equations
For household i in wave t, one regression per implicate:

    Y_it = beta_RE s_RE_it + sum_b delta_bt 1[percentile bin_it = b] + gamma X_it + e_it

- Spec 2 (primary): percentile-bin-by-wave fixed effects plus X = income decile by wave (`ddi2000`),
  household size (1, 2, 3, 4, 5+), age of the financially knowledgeable person (`ra0300`: under
  35, 35-44, 45-54, 55-64, 65-74, 75+), their school degree (`dpa0300`: low = 1, 2, 8, middle =
  3, 4, high = 5, 6, other = 7), region (`bland`, four groups).
- Spec 1: percentile-bin-by-wave fixed effects only.
- Why bins and not deciles: on fake data without any housing gap
  (`analysis/study_2_phf/check_pipeline_synthetic.py`, 23.12.2026), decile fixed effects gave
  beta_RE = +0.12 (SE 0.08) for the rank gap, because households with more real estate sat
  higher within their decile and the self-placement rises with that position. With 50 bins it
  was +0.03. Decided before any PHF data were seen. Decile fixed effects stay as robustness (ii).
- Estimation: weighted least squares with `exhoch_hh`. Standard errors clustered by sample point
  (`p_nr`). This follows the multistage design and also covers panel households observed in
  several waves. Combined over the five implicates with Rubin's rules (average estimate,
  within plus (1 + 1/M) times between variance, Rubin degrees of freedom).
- Tests two-sided, alpha = 0.05, predicted signs as above. S2 tests beta_HMR - beta_ORE = 0.
- No power calculation: the data are given. Each estimate is reported with its 95 % CI and its
  minimum detectable effect (2.8 times its standard error).

### Multiple testing
Primary family {H1a, H1b}: Holm. Secondary family {S1a, S1b, S2, S3}: Holm. Exploratory: no
correction, described as exploratory.

### Checks before any model (the script stops if one fails)
- K1 weights and implicates: the weighted median of `dn3001`, averaged over implicates, lies
  within 10 % of the published value: 70,800 EUR for 2017 (Monthly Report April 2019) and
  106,600 EUR for 2021 (Monthly Report April 2023). The SUF rounds values randomly and its
  weights were recalibrated later, so a small difference is expected and a large one means a
  wrong weight, implicate handling or missing code.
- K2 coding of `dhi0750`: in 2017, the weighted share placing itself in deciles 9 or 10 is below
  5 %. The Bundesbank reports under 3 % (Monthly Report April 2019, box). A higher share points
  to reversed coding.
- K3 deciles: every actual decile holds between 5 % and 15 % of the weighted households in each
  wave and implicate (ties at zero wealth can shift a boundary).
- K4 flags: a self-assessment flagged as not imputed is identical across the five implicates.

### Criteria (fixed before data)
- H1 counts as supported if beta_RE < 0 with a Holm-adjusted p below 0.05 in Spec 2 for at
  least one of H1a and H1b, and the other has the same sign. Under the null of no housing gap,
  beta_RE is 0 in both equations, and each test rejects in 5 % of samples.
- If beta_RE >= 0 in both, or both 95 % CIs exclude the smallest gap we would care about
  (rank: -0.25 deciles, level: -0.10 log points, each per 100 percentage points of real
  estate share), the proposal reports that the PHF shows no housing gap even
  though the question lists real estate. The RCT then tests inattention without a reminder,
  and the motivation rests on the literature.

### Robustness (reported regardless of results)
(i) Spec 1. (ii) Decile-by-wave fixed effects instead of percentile bins. (iii) Real estate
valued 10 % and 20 % lower (owners may overvalue their homes), with net wealth, deciles,
percentile bins and the log ratio computed again. (iv) Level sample with `dn3001` above 0 and above 25,000 EUR. (v)
Imputed self-assessments included. (vi) Unweighted. (vii) Later, once the structure of the
w-file is checked against its documentation: bootstrap replicate weights instead of
clustering by sample point.

### Disclosure
Output: coefficients, standard errors, weighted means and shares, and household counts per
cell. Cells with fewer than 20 households (setting in `0_shared/phf_config.py`, to be checked
against the PHF usage agreement) are not shown. No single household's values, no minimum or
maximum.

### Deviations
None yet.
