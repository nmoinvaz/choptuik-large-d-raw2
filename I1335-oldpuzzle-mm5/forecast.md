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
