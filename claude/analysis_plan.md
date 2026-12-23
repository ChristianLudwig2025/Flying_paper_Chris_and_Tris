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
