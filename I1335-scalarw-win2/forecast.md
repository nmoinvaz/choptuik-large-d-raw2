# Forecasts (#1335 scalar type), written before any run

## 2026-12-29 21:35 UTC: the physics, before any solver exists
- l = 2: Re lambda rises as D falls and crosses 0 between D = 3.8 and 4.0, best guess D = 3.9. It is positive at D = 3.6.
  Reason: at D = 4 the published -0.020 is far above the test field's -0.646 and the vector type's -0.678.
- l = 3: crosses 0 between 3.55 and 3.8, best guess 3.65.
- l = 4, 6, 8: the light ring takes over; each crosses between 3.50 and 3.65, l = 8 nearest 3.52.
- At D = 3.4 every l grows with Re lambda between 0.2 and 0.7; at large l it tends to n/2.
- So at least l = 2 grows above D = 3.55. No l grows at D = 4.

## 2026-12-29 21:40 UTC: bars for the planted truths, set before any run of the solver
- flat: exact polynomial solutions of the stored equations (all of them), rate -l - k, return as e^(lambda T) times
  themselves over half an echo to 1e-5 of the initial state.
- mms: the solver's right-hand side on a manufactured background and field: error below 1e-6, order above 3.
- l = 1 translation on the real background: an eigenvalue within 1e-3 of 1.
- stored grid rates: l = 2 at D 6 and 5 within 5e-3; l = 3 within 1e-2 (the grid's own changes reach 9e-3).
- D 4, l = 2 against Martin-Garcia and Gundlach (kappa Delta = -0.07, omega Delta / 2 pi = 0.3): within 0.02 and 0.05.
- a quoted mode breaks neither constraint by more than 1e-3 of its terms (norm over the grid).
- every control exits 1.
Run time: derivation 3 s, one (D, l) half-echo iteration 1 to 5 minutes.

## 2026-12-29 22:12 UTC: runs r1 (D 6, D 5, D 4 at l = 2; l = 1 at D 5)
Forecast: 10 to 30 min each, three or four at once.  D 6 l = 2 two real rates within 5e-3 of -0.41249 and -0.51209; D 5 l = 2 -0.36975 +- 1.1406i within 5e-3;
l = 1 at D 5 has rate 1 within 1e-3; D 4 l = 2 within 0.02 and 0.05 of -0.0203 + 0.547i.  Least sure: that the two D 6 rates appear (they are the odd class) and pass the constraint bar.

## 2026-12-29 22:54 UTC: the scan (r3)
Forecast: about 90 min on 5 processes, D 3.4 the slowest.  Planted: l = 3 at D 6 -1.3561 +- 0.7223i and at D 5 -1.1333 +- 0.5366i within 1e-2; at D 4 -0.479, Im folded 0.73, within 0.03 and 0.05.
Result: l = 2 crosses 0 just below D 4 (Re -0.017 at 4 is already measured), near 3.9 to 4.0, not below; l = 3 and higher cross lower (my first forecast stands).

## 2026-12-29 23:17 UTC: scan restarted (r4) with x_min 0.003 at l = 2, 0.006 at l = 3; r3 is void (x_min 0.01)
Why: at D 3.8 the growing l = 2 mode breaks the constraints by 1e-2 at x_min 0.01 and by 7e-6 at 0.003 (rate the same).
Forecast: finished by 01:45 UTC.  l = 2 kept leading rate +0.13 at D 3.8 (measured), crossing near D 3.98.

## 2026-12-30 00:35 UTC: background at D 3.55 resampled on 400 nodes
Why: the l = 4 growing mode keeps a constraint residual of 1.2e-3 (bar 1e-3) on both states and three grids; the sampled background's equation residual is 1.3e-6 (both states), near the center.
Forecast: on 400 nodes the background residual falls below 1e-8 and the mode's constraint residual below 1e-4, rate unchanged to 1e-5.  Sampling takes 10 to 30 min.

## 2026-12-30 00:58 UTC: scored: background on 400 nodes: equation residual 2.8e-9 and mode residual about 1e-4 (forecast below 1e-8 and 1e-4), rate unchanged
All cases at D <= 3.65, m1 at D 4 and m2 at D 3.8 are rerun on the finer samples; their earlier parts are in r4_void.  Forecast: scan finished by 02:30 UTC.

## 2026-12-30 01:41 UTC: scan 35 of 65 parts done; the forecast of 02:30 is now 02:45 (refined low-D and high-l cases are slower)

## 2026-12-30 02:27 UTC: scored: the scan is not finished (forecast 02:45).  Refined low-D cases take 30 to 50 min each, checks included.
Revised: workers done near 03:30, final controls and l = 8 near 04:20.  Not run, for time: m2 at l = 8, m2 l = 6 at D 3.5 and 3.6, l = 6 and 8 at D 4 and 3.65 (l = 6 at D 4 ran).

## 2026-12-30 02:41 UTC: forecast of l = 2 at D 3.95, 3.90, 3.85, before the states exist (forecast39.py)
D 3.95: parabola +0.0146, line 3.8 to 4 +0.0192
D 3.9: parabola +0.0496, line 3.8 to 4 +0.0557
D 3.85: parabola +0.0877, line 3.8 to 4 +0.0923
My call: the parabola, each within 0.003 (D 3.95 and 3.90) and 0.004 (3.85); crossing 3.970 to 3.976.  Kept with M below 1e-4 where the
background equations are solved to 1e-6 or better.

## 2026-12-30 02:52 UTC: the states d39b (D 3.95, 3.9, 3.85, M 64 and 48) are here; the forecast of 02:41 stands.  M 64 is set m1, M 48 set m2, both on 400 nodes.

## 2026-12-30 03:43 UTC: second session takes over; forecast for what is still running or queued
Written after seeing the M 96 iteration rate at D 3.95 (+0.01520), before its constraint sizes and before D 3.9 and 3.85 with M 96.
M 96 gives the M 64 rates to 1e-4 at D 3.9 and 3.85; its constraint residual at D 3.95 and 3.9 is below 1e-4.
The ten parts the queue still lacks (l = 3 at D 6 and 5, l = 4, l = 8, l = 2 at D 3.4) are done by 05:30 UTC.
l = 2 at D 3.4 grows with Re lambda between 0.5 and 0.6; l = 4 at D 3.7 is between -0.35 and -0.25.

## 2026-12-30 03:59 UTC: scored the forecasts of l = 2 at D = 3.95, 3.90, 3.85
Measured with M = 96 (r4, r6): +0.01520, +0.05027, +0.08808.  Forecast +0.0146, +0.0496, +0.0877: each within 0.0008 (inside the 0.003 and 0.004 given).
M = 64 gives the same rates.  Constraint residual with M = 96: 4.4e-6, 6.4e-6, 1.2e-5 (forecast below 1e-4 at 3.95 and 3.90: met).  With M = 64 at D = 3.85
it is 1.2e-3, over the bar.  The premise "background equations solved to 1e-6" held for no walked state (6.4e-6, 9.3e-6, 1.4e-5 with M = 96).

## 2026-12-30 04:57 UTC: l = 8 on a finer grid from the start (dxi 0.01, x_min as before, one level: --refine=0)
Why: at D = 3.55 the leading mode that nearly keeps the constraints (-0.086) breaks them by 2.6e-2 at dxi 0.02 and 6.9e-3 at dxi 0.015: the spacing, not x_min,
sets it, and the queue's rule would end near 1.5e-3, over the bar, after more than an hour.  The bar does not move.
Forecast: 30 to 45 min a case.  D = 3.55: -0.086, kept (residual below 1e-3).  D = 3.5: +0.20 +- 0.08, kept.  D = 3.6: between -0.45 and -0.25, kept.

## 2026-12-30 06:25 UTC: scored l = 8 on the grid of spacing 0.01
D = 3.5: +0.2010, kept (forecast +0.20 +- 0.08, kept: met).  D = 3.55: -0.0862 but M_r = 1.1e-3, over the bar (forecast kept: missed).
D = 3.6: -0.378, M_r 8.9e-3, dropped (forecast -0.45..-0.25, kept: rate met, kept missed).
D = 3.55 again at spacing 0.0085, --checks=0 --refine=0.  Forecast: 20 to 30 min, rate -0.0862, M_r about 4e-4, kept.
