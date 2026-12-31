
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

## Scaled control with a near start (written 16:59, before it starts)
- D 5.5 on 96 harmonics, the start scaled by 1.00000001, 1 thread. Forecast: counted (exit 0) within 40 min; with --mutate=ref: exit 1.
- 17:02: the order-8 walk had not been ended when the order-5 one started, so 8 threads ran for about 4 minutes (limit 5). Ended then.

## Walk in smaller steps (written 17:06)
- D 4.649 from 4.7 at order 5 diverged in two steps (start constraint 6.5e-5). Steps of 0.025 to 0.05 from 4.675, order 5, 4 threads. Forecast: each point solves in 10 to 20 min; D 4 reached by 22:00 to 23:00 UTC; Delta(4) = 14.8 (14.2 to 16).

## Walk with a tapered predictor (written 17:53)
- Order 8 with taper 32, steps of 0.05 from 4.65 to 4, 4 threads. Forecast: a point in 8 to 15 min with a top quarter under 1e-8 at D 4; D 4 by 21:00 to 22:00 UTC.
- Scored 17:53, near-start control: the start scaled by 1.00000001 counts (+5.1e-8 from the stored period, exit 0); with --mutate=ref it fails (exit 1). As forecast.
- Scored: "D 4.6 again, order 5" failed (refused); the walk in smaller steps at order 5 gave no point by 17:51 and was ended.

## D 4.65 again (written 18:34)
- The walk's D 4.65 (12.3373372711) is 1.4e-5 from the order 6 to 8 extrapolation of the points above (12.337323 to .337325), and its exact stage moved Delta 1.5e-5. Forecast: a solve from an order 6 start on other nodes gives 12.337323 +- 3e-6, in 20 to 40 min.
- Scored 19:29: failed. The exact last stage left the second stage's 12.3373286 with a step of 1e-2; ended at 12.337341, not converged.
- D 4.65, noise 1e-12,1e-16 with f64 factors only, same start. Forecast: converges in 15 to 30 min to 12.337326 +- 5e-6 with rows below 3e-7.

## D 4.65 to 4 on 96 and 128 harmonics (written 19:42)
- Scored: D 4.65 f64-only converged at 12.3373217 (rows 9.4e-7), inside the forecast 12.337326 +- 5e-6; rows not below 3e-7.
- Forecast: walk on 96, the same points again on 128, 2 threads each. D 4.65 = 12.337323 +- 3e-6 on both; D 4 near 15.2 (+- 0.3) by 23:00 UTC; M 96 and 128 agree to 1e-6 down to D 4.2.

## D 4.5, 4.25, 4, polished states fed back (written 20:28)
- Scored: the 96 solve at D 4.65 did not converge in 42 min (exact stage wandering 12.33733 to .33736). D 4.65 is left out.
- Forecast: with polished inputs D 4.5 converges on 96 in 8 to 20 min, on 128 in 10 min more; D 4 by 23:30 UTC; Delta(4) 15.2 +- 0.3.

## Steps of 0.1 from 4.7 (written 20:31)
- Scored: D 4.5 from 4.7 was refused in 64 s (start |F| 8e-3).
- Start |F| by order 6: 4e-4 at 4.8, 1e-3 at 4.6, 8e-3 at 4.5 (probe/p45). Forecast: D 4.6 converges with f64 factors in 8 to 15 min at Delta 12.51755 +- 1e-4; steps of 0.1 hold to about D 4.3 and halve below; D 4 by 00:00 UTC, about one chance in two.
- Scored 20:43: D 4.6 converged on 96 in 10 min at 12.5175939 (inside the forecast 12.51755 +- 1e-4). The steps after it failed: the f64-only state's noise (top 2e-6) is amplified by the predictor. Every point is now solved again on 128 and handed back; D 4.6 on 128 is forecast at 12.517594 +- 1e-5 in 10 to 15 min.
- Scored 21:13: D 4.6 on 128 took 29 min (forecast 10 to 15), Delta 12.5175966 (inside), but equations alone -2.3e-5. Second solve from that state: forecast consistent to 1e-7 at 12.517590 +- 1e-5 in 15 to 25 min. D 4.5 on 96 from the polished 4.6: converges, Delta 12.8891 +- 5e-4.
- Scored 21:27: D 4.6 second solve 12.5175965923, rows 3e-8, constraint 8e-12 in 12 min (forecast consistent to 1e-7: yes). D 4.5 on 96: 12.889458 (forecast 12.8891 +- 5e-4: inside). D 4 is not expected inside the cap now; forecast lowest counting point 4.5, lowest solved 4.3 or 4.4.
- D 4.6 on 96 harmonics and on other nodes: forecast both within 1e-6 of 12.51759659, 10 to 15 min each.
- Scored 21:41: D 4.6 on 96 12.5175965963 and other nodes 12.5175965927, both within 4e-9 (yes). 
- D 4.5 polished on 96 (written 21:41): 12.88945 +- 3e-5 with rows below 3e-7 after one or two solves, 10 to 20 min each.
- 22:04: stopped the chain and its D 4.5 solve on 128 from the unpolished state (wandering in the exact stage). D 4.5 on 128 from the once-polished 96 state, 4 threads: converges in 10 to 30 min, Delta 12.88941 +- 1e-5, rows below 3e-7.
- Scored 22:14: D 4.5 on 128 took 9 min, Delta 12.889412938 (forecast 12.88941 +- 1e-5: inside), rows 2.7e-8.
- 22:14, chain2 (walk with exact factors on 96, then 128): each of D 4.4, 4.3, 4.25 takes 30 to 45 min; Delta at 4.4 = 13.28 +- 0.03, at 4.25 = 13.90 +- 0.1. D 4.5 on other nodes within 1e-6 of 12.889412938 in 10 min.
- 22:28: chain2's D 4.4 solve with noise 1e-12,1e-19 was refused after 627 s (first stage held to a step of 1e-6 and stalled at 3e-5). I stopped the halved step it began. chain3 adds a 1e-16 stage and starts 4.4 from the refused state: 4.4 on 96 in 15 to 25 min, Delta 13.278 +- 0.01; on 128 in 10 more min, agreeing within 1e-6.
- Scored 22:44: D 4.4 on 96 solved at 13.2771266 (forecast 13.278 +- 0.01: inside) but with rows 2.9e-4, so it does not count; 16 min. 
- 22:44: 128 from it with the 1e-16 stage added, 5 threads: rows below 3e-7 is uncertain; if not, a second solve. 10 to 25 min.
- Scored 22:54: D 4.4 on 128 13.277126554, rows 4.6e-8, 9 min (yes, no second solve needed).
- 22:54, chain4 (4.3, 4.2, 4.1, 4): 25 to 35 min a point, D 4 reached by 01:10 if none is refused. Delta: 4.3 13.69 +- 0.02, 4.2 14.12 +- 0.05, 4 15.0 +- 0.2. D 4.4 on other nodes within 1e-6, 20 min.

## 2026-12-30 23:33 UTC: other nodes at D 4.2

Forecast: about 25 minutes, one thread, value within 1e-6 of the 128 one.

Scored 23:33: D 4.4 on other nodes 13.277126555348, 1.1e-9 from the 128 value (yes), 25 min (forecast 20). D 4.3 13.681786 (forecast 13.69 +- 0.02: inside). D 4.2 on 96 14.104606 (forecast 14.12 +- 0.05: inside).

Scored 00:06: D 4.1 14.547147686 and D 4 15.011519052 on 128 (forecasts: 14.8 for D 4 before the walk, range 14.2 to 16; 15.0 +- 0.2 at 22:54). D 4 was reached at 00:06, forecast 01:10.

## 2026-12-31 00:06 UTC: other nodes at D 4 on 128 harmonics, 5 threads

Forecast: 10 to 20 minutes, within 1e-7 of 15.011519052, peak below 5.5 GB.

Scored 00:14: D 4 on other nodes 15.011519051875, 1.5e-11 from the first (yes), 7 min (forecast 10 to 20), peak 5.2 GB (yes).

## 2026-12-31 00:14 UTC: D 3.9, beyond what is required

Forecast: 15 to 20 minutes for 96 then 128 harmonics. Delta 15.50 +- 0.05. The 96 value will differ from the 128 one by more than 1e-6, so the point will need 144 harmonics and other nodes to count, done by 01:00.

Scored 00:26: D 3.9 on 128 15.500544719 (forecast 15.50 +- 0.05: inside), 12 min. The 96 value differs by 3.4e-7, not by more than 1e-6 as forecast (no). No 144 harmonics needed.

## 2026-12-31 00:26 UTC: other nodes at D 3.9

Forecast: 7 to 10 minutes, within 1e-9 of the first setting.

Scored 00:34: D 3.9 on other nodes agrees to 3.1e-11 (yes), 7 min.

## 2026-12-31 00:34 UTC: D 3.8

Forecast: 96 then 128 in 15 minutes. Delta 16.00 +- 0.05. The 96 value within 3e-6 of the 128 one; above 1e-6 it needs 144 harmonics to count.

Scored 00:49: D 3.8 on 128 16.017825619 (forecast 16.00 +- 0.05: inside), 96 differs by 1.2e-6 (forecast within 3e-6: yes).

## 2026-12-31 00:49 UTC: D 3.8 on 144 harmonics, then other nodes on 128

Forecast: 144 in 11 to 14 minutes, peak below 6 GB, within 1e-8 of the 128 value. Other nodes 8 minutes. Done by 01:15.

Scored 00:50: the 144 run stopped at once, M = 144 is not compiled in rtl10 (16 to 128 in steps, then 192, 256). 192 would peak near 10 GB, the whole budget: not run.

## 2026-12-31 00:50 UTC: other nodes at D 3.8

Forecast: 8 minutes, within 1e-9 of 16.017825619. The point stays out of the table, since its 96 value is 1.2e-6 off.

Scored 00:58: D 3.8 on other nodes agrees to 2.9e-11 (yes), 8 min. Computing ends here.

## 2026-12-31 01:00 UTC: other nodes at D 5.3 on 96 harmonics, 5 threads

D 5.3 is the one point of the table with no second value. Forecast: 5 to 15 minutes, within 1e-7 of 10.281216740, peak below 3 GB.

Scored 01:05: D 5.3 on other nodes 10.281216740788, 5.8e-10 from the first (yes), 5 min, rows 1e-6.
