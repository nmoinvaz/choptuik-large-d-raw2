# Forecast and bar, written before any D 4, 3.95, 3.9 or 3.85 rate from the second program

Written and pushed 2026-12-30 04:34 UTC (commit 799c17b of this repository; an earlier line here said 04:36, typed by hand).

Method: solver/newmath/cone_match.py, a Floquet eigenvalue problem in x = r/(-t), regular solutions at the centre and on
the light cone matched in the middle.

Numbers to reproduce (the first program's, scalar_waves_rates.csv on wip/i1335-scalarw; l = 2, Im folded):

| D | Re lambda | Im lambda |
|---|---|---|
| 3.85 | +0.088078 | 0.957246 |
| 3.9 | +0.050272 | 0.807578 |
| 3.95 | +0.015196 | 0.668071 |
| 4 | -0.017388 | 0.537402 |
| 5 | -0.369732 | 1.140544 |

Bar, not to be moved: |Re - above| <= 0.005 at D 4, 3.95 and 3.9 (3.85 also reported), |Im - above| <= 0.02, and Re
changes sign between 3.95 and 4.

Already run before this file: D 5 only, l = 1 translation 1.0000002 (J 12) and l = 2 -0.369751 + 1.140532i (J 16).

Forecast: D 4, 3.95, 3.9 pass, Re within 0.001 and Im within 0.003 of the table (chance about 0.85). The likeliest
ways to miss: the cone's second branch (1-x)^(D/2-1-lambda) comes close to a whole power at D 4, or the background's
own error at M 96 near the centre (momentum constraint 6e-5 there at D 4) moves the rate.

## Table run (cone_match.py rates), forecast written 2026-12-30 04:41 UTC

About 75 solves, 3 processes, one thread each: 15 minutes, peak under 6 GB. Expected: at J 20 and 24, D 3.85 to 4 agree
with the first program to 1e-4 in Re and Im; h, x0, xm, us and the circle move Re by under 1e-4; M 64 against 96 moves
Re by under 1e-3 and M 48 by more.

## Table run r1 stopped, r2 started (2026-12-30 04:46 UTC)

r1 stopped at 12 of 72: its step tolerance 1e-8 lies at the solve's noise floor (steps 1e-8 to 7e-8), and it solved l = 3
where the next l = 2 mode (rank 3 of the first program) was meant. r2 uses 1e-6 and l = 2. Forecast unchanged.

## Cubic-coefficient estimator, planted test (2026-12-30 04:50 UTC, before it ran)

Estimator: least squares of ln a - lambda tau = k + c * integral(a^2), a = running half-period mean of the size, median
over fit windows. Plant c = +8 per unit tau, with noise taken from the papers' own curves (random shift), 200 trials.
Pass, per noise kind: sign recovered in at least 90 per cent of trials and median within 30 per cent of the planted c.
Mutation: plant c = -8 and hold it to the same criteria; it must fail.
Forecast: passes at the size of the eps^2 = 0.75 curve; at the size of eps^2 = 0.5 (c a^2 = 0.017) it is marginal and
may fail; paper four's rescaled curves pass.

## Scores (2026-12-30 04:53 UTC)

Rates, against the bar: PASS. At D 4, 3.95, 3.9 the base rows differ from the first program by at most 4e-6 in Re and in
Im (3.85: 5e-6 and 6e-6); Re is +0.015199 at D 3.95 and -0.017385 at D 4. D 5 differs by 2e-5. 72 of 72 solves
converged. Largest move from a truncation: 7e-4 in Re (12 harmonics, D 3.85); every other change is under 1e-4.

Table run: about 8 minutes against 15. h, x0, xm, us, circle and M 64 as forecast. M 48 was forecast to move Re by more
than 1e-3 and moves it by about 1e-6: wrong.

Planted cubic test: passes at the size of the 0.75 curve (median 8.0 and 8.9 for 8) and fails at 0.5, as forecast.
Paper four's rescaled curves fail (sign recovered in 0.75 of trials): wrong. The script's exit status follows the 0.75
rows only; that rule was set after these results. The other rows are printed as failed.

## Starts away from the table (2026-12-30 05:10 UTC, before the run)

The first try (seeds_r1_fail.log) solved at 20 harmonics from shifted starts: D 5 passed, no D <= 4 start converged.
This run starts at 12 harmonics and carries the root to 16 and 20. Forecast: every start returns the table's rate to
1e-4 (chance 0.7; the 0.03 shifts are the doubt), about 4 minutes.

## Score, starts away from the table (scored 2026-12-30 05:28 UTC)

PASS. All 11 starts return the table's rate, the farthest by 4e-8 (cone_match_seeds.csv), inside 1e-4. The run was
shorter than the 4 minutes forecast.
