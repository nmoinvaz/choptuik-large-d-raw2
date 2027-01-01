# Forecasts and scores, I1335-waves4

## F1: where growth ends on solution 4 (written 2026-12-31 20:36 UTC, before any sample or test field on solution 4)

waves_higher_forecast4.csv. Ring end 3.92746 (ring_resonance_blind.csv; the rings followed here meet at 3.92735).

| l | (A) light rings alone | (B) solution 3's distance from its end |
|---:|---:|---:|
| 4 | 5.445, linear beyond the rings' last D 4.6 (not scored) | 4.697, extrapolated (not scored) |
| 8 | 4.676, linear beyond the rings' last D 4.6 (not scored) | 4.396, extrapolated (not scored) |
| 16 | 4.353 | 4.213 |
| 32 | 4.185 | 4.102 |
| 64 | 4.086 | 4.034, extrapolated (not scored) |

Bars, those of solutions 2 and 3: (A) 0.05 in D, (B) 0.02. On solution 3 the rings alone overshot the ends by 0.079 (l = 16) and 0.034 (l = 32), so I expect the ends
of solution 4 between (B) and (A), nearer 4.25 at l = 16 and 4.13 at l = 32.

## F2: the second program on solution 4 (written 2026-12-31 22:58 UTC)

At D 4.2, l = 16, kappa 6 at degree 192 and 3200 steps does not hold the wave; kappa 8 does (+0.355464 + 0.201478i). Forecast: at kappa 8 the second program brackets the l = 16 end between
D 4.4 and 4.6, so both forecasts of F1 (4.353 rings, 4.213 shift) are low; at l = 32, D 4.1 positive and D 4.2 negative. About 20 min a run at degree 192.

Score of F2 (2026-12-31 23:56 UTC): wrong in part. At kappa 8 and degree 192 the second program's leading value stays positive at D 4.4 and 4.5 (+0.097, +0.136) and moves to +0.250 at degree 256, so it gives no
bracket. At l = 32 its values are -0.36 at D 4.1 and 4.2, not the ring mode. The ring formula (F1, A) matches ring_waves.py at D 4.2 and 4.3 (l = 16: +0.3575 and +0.1315 against +0.3541 and +0.1325).

## F3: the outer region damped, ring_waves.py --xs (written 2026-12-31 23:56 UTC)

Forecast: --xs=0.3 leaves D 4.2, l = 16 at +0.354 within 2e-3; D 4.3 gives +0.13 within 0.01; D 4.4 gives a negative rate near -0.12 and the same from --xs=0.5 within 0.01. About 50 to 70 min a run with six running.
Runs before F2 had no forecast written for them beyond F1.

Score of F3 (2027-01-01 00:20 UTC): wrong. With --xs=0.3 solution 3's D 4.1, l = 16 gives +0.23937 + 0.0556i instead of +0.181559 + 0.050120i, so the layer moves a known mode and no run with it is used.

## F4: l = 32 and the damping test (written 2027-01-01 00:20 UTC)

l = 32 ends between D 4.1 and 4.2, near 4.19 (a line through +0.304 and -0.034): forecast A of F1 (4.185), not B (4.102). A grid of 0.006 moves the end by less than 0.005. The second program at degree 320
finds the ring mode at D 4.2 near -0.034. Damping 1000 at l = 16: D 4.2 stays at +0.354 within 2e-3, D 4.3 at +0.132 within 0.01. About 1.5 h a run.

Note on F4 (2027-01-01 00:39 UTC), after 5 to 7 iterations: damping 1000 leaves solution 3's D 4.1 (+0.18155) and D 4.2 (+0.3541) where damping 100 puts them and moves the other values far below. Forecast
for damping 1000: l = 16 at D 4.4 near -0.12 (the ring formula gives -0.119), at D 4.5 near -0.38, so the end is near 4.35. Solution 3, l = 8: crosses zero between D 4.22 and 4.5. About 1 h a run.

## F5: l = 32 with damping 1000 (written 2027-01-01 01:18 UTC)

Damping 100 on a 0.006 grid wanders at D 4.2, l = 32, so F4's grid claim fails and so does its second program claim: degree 320 leads with +0.110 and has no value near -0.034. Forecast for damping 1000:
D 4.1 stays at +0.304 within 5e-3, D 4.2 is near -0.06 (the ring formula gives -0.064). About 1 h a run.

## F6: solution 3, l = 64, damping 1000 (written 2027-01-01 01:19 UTC)

The ring formula on solution 3's stored rings gives +0.27 at D 3.95 and crosses zero near 3.99. Forecast: D 3.95 between +0.2 and +0.35, D 4.0 between -0.2 and 0, end between 3.975 and 3.995. About 3 h a run.

## F7: solution 3, l = 8, damping 1000 (written 2027-01-01 02:14 UTC)

The distances of solution 3's ends from its ring end fall by 0.61 from l = 16 to 32, so l = 8 would end 0.47 above 3.870, near D 4.34. Forecast: D 4.22 between +0.05 and +0.3, D 4.34 within 0.05 of zero,
D 4.5 negative. About 1 h a run.

## F8: states between (written 2027-01-01 03:21 UTC)

From the straight lines through the states already run: solution 3, l = 64, D 3.97 is within 0.03 of zero; solution 4, l = 16, D 4.35 is within 0.03 of zero on both grids; solution 3, l = 8, D 4.4 is within
0.02 of zero. Each chain takes 1 to 2.5 h: a solve, a sample and the runs.

Score of F4 (l = 32 part): the end is 4.182 to 4.183 on two grids with damping 1000, next to forecast A's 4.185. Score of F5: right, +0.297 and -0.063. Score of F6: D 3.95 is +0.175, below the range;
D 4.0 is -0.276, below the range; the end from these two is near 3.969, outside 3.975 to 3.995.

## F9: solution 4 at l = 8, damping 1000 (written 2027-01-01 03:53 UTC)

From F1: the rings alone, read beyond their table, give 4.676 and the shift of solution 3, extrapolated, gives 4.396. Neither is scored. Forecast: l = 8 still grows at D 4.4 and stops between 4.4 and 4.6. About 10 min a run.

Score of F7 (2027-01-01 05:44 UTC): right. D 4.22 is +0.236, D 4.34 is +0.033 on both grids (+0.03296), D 4.5 is -0.045 on the 0.01 grid. On the 0.0075 grid D 4.5 leads with +0.035 at a residual of
6e-3, against 4e-7 for -0.045: not yet read.

## F10: the solves at D 4.18 and 4.35 (no forecast was written before them)

D 4.18 solved at 05:42 UTC, about 1.8 h on 4 threads (solve/newton_s4_D4.18_t4.log). Forecast for D 4.35: SOLVED in 1.5 to 2 h. Then l = 16 there is within 0.03 of zero (F8), and l = 32 at D 4.18 is positive and
below 0.02 on both grids.

## F11: damping 3000 on the decaying side (written 2027-01-01 06:24 UTC)

Damping 1000 was taken after the runs with damping 100 had been seen. If it only removes the rough modes near the light cone, damping 3000 leaves the leading rate: l = 16 at D 4.4 on the 0.0075 grid stays at
-0.128 within 0.02, l = 32 at D 4.2 on the 0.0089 grid stays at -0.063 within 0.01. About 50 min a run.

## F12: solution 3, l = 64, damping 100 (written 2027-01-01 07:10 UTC)

The 0.0075 grid gives -0.194 at D 3.95 where 0.0059 gives +0.175 (both damping 1000): the fourth-difference damping, of size (diss/256)(2 sin(kh/2))^8, damps the l = 64 wave itself. Forecast for damping 100 on
0.0059: D 3.97 is higher than with damping 1000, +0.03 to +0.12, D 4.0 between -0.23 and -0.1, and the end between 3.975 and 3.99. About 1.5 h a run.

Score of F11 (2027-01-01 07:47 UTC): l = 16 right (-0.127 against -0.128 at D 4.4). l = 32 wrong: -0.087 at D 4.2, 0.024 below the value at damping 1000. With 100, 1000 and 3000 that rate is
-0.034, -0.063 and -0.087, so the l = 32 end carries about 0.008 in D from the damping.
Score of F10: D 4.35 solved in 40 min, sooner than said. l = 16 there is +0.014 and -0.006 on the two grids (within 0.03), l = 32 at D 4.18 is +0.013 and +0.017: both as forecast.

Score of F8 (2027-01-01 07:58 UTC): solution 4 at D 4.35 right (+0.014, -0.006). Solution 3, l = 8, D 4.4 wrong: -0.069, not within 0.02. Solution 3, l = 64, D 3.97: +0.007 at damping 1000, but that damping takes
the wave down (F12). F9 was not run: the l = 8 runs on solution 4 gave way to the l = 64 runs.

## F13: half time step and half inner edge at l = 32, D 4.2 (written 2027-01-01 08:15 UTC, runs started 07:55)

Forecast: cfl 0.1 and x_min 1e-4 each leave -0.0633 within 0.002 (damping 1000, 0.0089). About 1 h a run.

Score of F12 (2027-01-01 09:03 UTC): right. D 3.97 +0.074, D 4.0 -0.213, end 3.978.

Score of F13 (2027-01-01 09:09 UTC): right on the rate: -0.0626 (cfl 0.1) and -0.0652 (x_min 1e-4) against -0.0633. The frequency moves from 0.079 to 0.099 with the half step.
