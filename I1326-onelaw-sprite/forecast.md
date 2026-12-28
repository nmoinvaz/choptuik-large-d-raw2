# Forecasts (written before the runs), 2026-12-28

1. `one_law.py solve` (4 procs, ~84 solutions at fixed Q): about 6 min. Result: Phi/pi within 1e-9 of j-1 at each, r^2/n within 3/j of 2x/(1+2x) (x = j/n).
2. `collapse`: echo-free best (a, b) = (1, 1) within one grid step (0.05) for numbers >= 10; echoing k >= 5: valley wide and tilted, best near (1, 1) but not within one step (k <= 11 only, 1/sqrt(k) terms of 5-30%). The echoing approach to F at fixed k/n: deviation against 1/omega roughly linear, intercept within 1% of 0 for k/n <= 0.2, not elsewhere.
3. `center`: c^2 - 1 - Q x^2 falls like 1/n at fixed Q (ratio of deviations at n and 4n close to 4).

## Scores (16:48 UTC)
1. solve: right (residual below 1e-9 at 38 of 42; 4 small-n points not accepted, not forecast); Q/Q_law miss times j/q between -0.89 and -1.22, inside 3.
2. collapse: right for echo-free (best (1.000, 0.987)) and echoing not within a step (a = 0.68). Wrong on the approach: the line through k = 5 and 11 cuts at +0.08 to +0.17, not within 1% of 0; the miss falls as 1/omega^1.3 to 1.7.
3. center: right (ratios 3.98 to 4.00).
