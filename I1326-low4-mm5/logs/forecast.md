
## Step 2 solves (written 2026-12-30 09:37 UTC, after the start of the first ones)
M 96 solves of D 6, 5.39, 5.28, 5.18, 5.08, 5: 15 to 30 min each on 2 threads with the machine at load 17; all SOLVED with Delta within 1e-6 of the stored value.

## Step 3 (written 2026-12-30 09:37 UTC, before the walk; numbers from fc/fc.py, output fc/fc.txt)
- Period at D 4: 14.8, anywhere from 14.2 to 16 (the extrapolations give 13.7 to 16.1 and disagree; 14.7 to 14.9 from Delta itself on 3 and 4 points).
- Largest period: near D 3.07, about 19.5 (1.32 times the D 4 value, as for solution 3).
- Harmonics: M 96 to about D 4.4, then 128; 192 at D 4 to 3.5; 256 near D 3, which may not fit the time left.

## Walk to D 4 and second settings at D 5.39 to 5 (written 2026-12-30 13:21 UTC, before they start)
- Walk (D 5.3, 4.8, 4.6, 4.4, 4.2, 4; 3 threads): 1 to 2 hours; every point solves; M 96 holds to about D 4.4, D 4 ends on M 128.
- Second settings (5 solves, 2 at a time on 1 thread): 1 hour; each within 1e-8 of the first setting.

## Scored 13:34 UTC, and the walk restarted
- The walk's D 4.8 from D 5.3 was refused (no solve: singular pivot after a first step that moved Delta by -4.8e-3). The forecast "every point solves" failed there.
- Start residual max|F| (probe/orders.sh, variable 1/D): D 4.9 orders 4, 6, 7, 8: 1.2e-3, 2.1e-4, 1.2e-4, 7.9e-5; D 4.8 orders 4, 6, 8: 7.3e-3, 1.9e-3, 9.4e-4. sqrt(D-3) as variable: the same to 30%.
- Restart with --order=8 and steps of 0.1 from 4.9 to 4. Forecast: every point solves, 10 to 15 min each, 2.5 hours to D 4.

## Factor test at D 4.9 (written 13:42 UTC, before it starts)
- D 4.9 failed after converging to Delta 11.48758: the last stage used f64 factors (sigma of the Jacobian before it 2.3e-14, over --full=1e-14) and blew up.
- Same start with --noise=1e-12,1e-26 --full=1, 3 threads. Forecast: SOLVED, Delta 11.48758 +- 2e-5, 10 to 20 min.
- Result: NOT SOLVED, the same blow-up at 1e-26 with exact factors (weak step 3.8e-3, then 5.1). The forecast failed. Second test: --noise=1e-12,1e-19 --full=1 (written 13:47): SOLVED with error by the rows under 1e-7.
- Result 14:04: not SOLVED within 8 iterations, but converging (weak step 7.7e-7, 2.8e-7; Delta 11.4875859 to 1e-6 over the last three Jacobians). The forecast failed on the word SOLVED.

## Walk with the changed options (written 14:04, before it starts)
- --noise=1e-12,1e-19 --tol=1e-6 --iter=12 --order=8, --full=1. Forecast: D 4.9 to 4 all solve, 10 to 20 min a point, D 4 reached by 17:30 to 18:30 UTC. Delta(4.9) = 11.487586 +- 2e-6.

## Scaled control's passing case (written 14:07, before it starts)
- Scale 1.05 gave FAIL, exit 1 (diverged to NaN), as required. Scale 1.000001: counts, exit 0; the same with --mutate=ref: FAIL, exit 1. 10 to 20 min each.
- D 4.9 solved 14:18: 11.4875859360665, miss +4.1e-6, error by the rows 8.5e-8 (equations alone +2.9e-6, constraint alone -4.8e-6). Forecast period (+- 2e-6) held; the time (under 20 min) held.

## Second setting at D 4.9 (written 14:19, before it starts)
- noise 1e-12,1e-19, tol 1e-7, --full=1, other nodes, 1 thread. Forecast: solves in 30 to 90 min, step from the first setting under 5e-6 (under 1e-6 would pass rule 2).
- Result: 11.4875858609828, step -7.5e-08, 705 s. Passes rule 2. The time forecast (30 to 90 min) was too long.

## Second settings at D 4.8, 5.18, 5, 5.28 (written 14:31, before they start)
- new options, 1 thread. Forecast: all four solve and agree to 1e-6, about 15 min each.
- D 4.8, 5.18, 5, 5.28 queue stopped 14:42, not scored: every setting starts from the first solve, so the prior may hold Delta there.

## Kick test at D 4.9 (written 14:42, before it starts)
- moved 1e-4 along the directions of sigma below 1e-14, noise to 1e-19, 1 thread, about 12 min. Forecast: Delta does NOT come back (stays more than 3e-6 off), so the prior pins it at this noise.
- D 4.6 at M 96: NOT SOLVED, top quarter 1.9e-7 (3e-8 at D 4.7). The walk at M 96 stopped 14:51; the forecast of D 4 at M 96 failed.

## D 4.9 on 128 harmonics (written 14:51, before it starts)
- Forecast: solves in 30 to 60 min, peak memory about 4 GB; Delta differs from the M 96 value 11.48758594 by 1e-6 to 1e-5; error by the rows under 3e-7.
- Result: 11.4875858647128 on 128 harmonics, step -7e-8 from 96, error by the rows 1.9e-9, about 10 min, 4.2 GB. The solve and memory forecasts held; the step is smaller than forecast.

## Walk on 128 harmonics (written 15:01, before it starts)
- 4.9, 4.8, 4.7 again (step from 96 under 1e-6), then 4.6 to 4. Forecast: 10 to 20 min a point, D 4 reached by 17:30 to 18:30 UTC, Delta(4) = 14.8 (14.2 to 16).
- D 4.6 at 128: NOT SOLVED after 10 Jacobians (1532 s), converging (weak step 3e-6, needs under 1e-6). The walk forecast (10 to 20 min a point) failed at D 4.6. Restarted 16:09 with 16 Jacobians. Forecast: D 4.6 in 30 min.

## Scaled control, result
- At D 5.5 on 96 harmonics with these options, the start scaled by 1.000001 SOLVED 6.3e-6 from the reference (constraint 2.2e-10, error by the rows 1.1e-6): FAIL, the passing case was not shown there. It goes to a point with error by the rows near 1e-9 (D 4.9 on 128) once memory allows.

## D 4.6 again, order 5 (written 16:58, before it starts)
- Cause found (probe/top.py): the order-8 start carries 1e-7 in harmonics 72 to 96, from the states regridded from 96 and the extrapolation's weights (sum 835); order 5 (sum 42) starts with 2e-9. Forecast: D 4.6 solves in 20 to 45 min, top quarter under 1e-9, Delta 12.51752 +- 2e-5.
