# Forecasts, each written before its run

## 2026-12-31 07:30 UTC: period and time for D 3.8 to 3.2 (before any solve)

Periods: hp/data/spacing_s4_forecast.csv. "even" = 2 Delta_3 - Delta_2; "shifted" adds solution 4's miss of it, carried on from D 4 and 3.9.
Times are for one point with its second values on 6 threads, scaled as M^3 from the earlier walk's 500 s a solve on 128, times 1.5 for this machine.

| D | even | shifted | harmonics (main, second, other nodes) | hours |
|---|---|---|---|---|
| 3.8 | 15.992 | 16.028 | 160, 128 stored, 128 stored | 0.5 |
| 3.7 | 16.573 | 16.598 | 160, 128, 160 | 1.2 |
| 3.6 | 17.200 | 17.213 | 160, 128, 160 | 1.2 |
| 3.5 | 17.871 | 17.873 | 192, 160, 160 | 2.0 |
| 3.4 | 18.587 | 18.578 | 192, 160, 192 | 2.2 |
| 3.3 | 19.343 | 19.323 | 224, 192, 192 | 3.0 |
| 3.2 | 20.123 | 20.092 | 224, 192, 224 | 3.5 |

Result forecast: D 3.8 counts (160 against 128 within 1e-7). The walk reaches D 3.5 inside the 20 hours; D 3.2 is about an even chance.

## 2026-12-31 08:03 UTC: D 3.8 on 160 harmonics from the stored 128 state, 4 threads
Forecast: SOLVED in 15 to 25 minutes, peak below 8 GB, Delta within 1e-7 of 16.017825619.
Scored before: D 4 control 15.0115190524 (6e-10 from the known value), 736 s on 4 threads.

Scored 08:13: controls. Scale 1.05 not counted, exit 1. Scale 1.00000001 counted, +5.1e-8, exit 0; with --mutate=ref exit 1. Large constraint refused, exit 1; with --mutate=nobar exit 0.

## 2026-12-31 08:13 UTC: D 3.7 on 128 harmonics, predicted, 2 threads (beside D 3.8 on 4)
Forecast: SOLVED in 20 to 35 minutes, Delta 16.59 +- 0.02 (shifted spacing), constraint 4e-7 to 2e-6, top quarter 1e-7 to 3e-7.

Scored 08:38: D 3.8 on 160 SOLVED in 1100 s (forecast 15-25 min: yes), 16.0178256187315, 3.1e-11 from 128 (forecast within 1e-7: yes).
Scored: D 3.7 on 128 SOLVED in 1527 s (20-35 min: yes), 16.567638548623 (16.59 +- 0.02: no, 2e-3 below), constraint 3.8e-7 (4e-7 to 2e-6: no, just below), top 1.4e-7 (1e-7 to 3e-7: yes).

## 2026-12-31 08:38 UTC: D 3.7 on 160 (3 threads) and D 3.6 on 128 (2 threads)
Forecast: D 3.7 on 160 in 18 to 30 min, within 5e-10 of the 128 value, constraint below 1e-8. D 3.6 on 128 in 20 to 40 min,
Delta 17.18 +- 0.02, constraint 1e-6 to 3e-6, top quarter 2e-7 to 4e-7.

Scored 09:02: D 3.7 on 160 SOLVED in 1385 s (18-30 min: yes), 16.567638548537, 8.6e-11 from 128 (within 5e-10: yes), constraint 1.9e-9 (below 1e-8: yes).

## 2026-12-31 09:02 UTC: D 3.7 on other nodes, 160 harmonics, 3 threads
Forecast: SOLVED in 20 to 35 min, within 1e-9 of 16.567638548537, constraint below 1e-8.

Scored 09:10: D 3.6 on 128 SOLVED in 1881 s (20-40 min: yes), 17.1546029189645 (17.18 +- 0.02: no, 5e-3 below), constraint 4.0e-7 (1e-6 to 3e-6: no, lower), top 2.9e-7 (yes).
Predictor test on the solved D 3.6 (scripts/predict_test.py): max |dz| 1.40e-2 for order 6 in 1/D, 1.04e-2 for order 8, 1.66e-2 for order 6 in sqrt(D-3).

## 2026-12-31 09:10 UTC: D 3.5 on 128, predicted with order 8 in 1/D, 2 threads
Forecast: SOLVED in 25 to 40 min, Delta 17.80 +- 0.02, constraint 3e-7 to 1e-6, top quarter 4e-7 to 7e-7.

Scored 09:22: D 3.7 other nodes SOLVED in 1233 s (20-35 min: yes), agrees to 1e-13 (within 1e-9: yes), constraint 2.3e-9 (yes).

## 2026-12-31 09:22 UTC: D 3.6 on 160, 3 threads
Forecast: 20 to 30 min, within 2e-9 of 17.154602918965, constraint below 1e-8.

Scored 09:35: D 3.5 on 128 SOLVED in 1484 s (25-40 min: yes), 17.7829836218659 (17.80 +- 0.02: yes), constraint 5.7e-6 (3e-7 to 1e-6: no, much larger), top 5.6e-7 (yes).
Predictor test on D 3.5: max |dz| 1.85e-2 for order 8 in 1/D, 2.62e-2 for order 8 in sqrt(D-3).

## 2026-12-31 09:35 UTC: D 3.4 on 128, order 8 in 1/D, 2 threads
Forecast: 22 to 40 min, Delta 18.45 +- 0.02, constraint 5e-6 to 5e-5, top quarter 8e-7 to 1.5e-6.

Scored 09:43: D 3.6 on 160 SOLVED in 1228 s (20-30 min: yes), 17.1546029189566, 7.9e-12 from 128 (within 2e-9: yes), constraint 1.3e-8 (below 1e-8: no).

## 2026-12-31 09:43 UTC: D 3.6 other nodes and D 3.5 on 160, 2 threads each
Forecast: D 3.6 nodes in 25 to 35 min, within 1e-9, constraint about 1.5e-8. D 3.5 on 160 in 25 to 35 min, within 1e-8 of the
128 value, constraint 5e-8 to 5e-7.

Scored 10:02: D 3.4 on 128 stopped after 26 min, not solved: the f64 stage shrank its step by about 0.9 a Jacobian (1.5e-3, needs 1e-4), the constraint 3e-6 there. The forecast (22 to 40 min to SOLVED) failed.

## 2026-12-31 10:02 UTC: D 3.4 predicted directly on 160, order 8 in 1/D, 2 threads
Forecast: SOLVED in 35 to 55 min, Delta 18.455278 +- 2e-4, constraint below 5e-7.

Scored 10:14: D 3.4 predicted on 160 diverged to NaN on the second Jacobian (forecast failed). D 3.5 on 160 SOLVED in 1824 s (25-35 min: yes), 17.7829836249367, 3.1e-9 from 128 (within 1e-8: yes), constraint 1.2e-7 (5e-8 to 5e-7: yes).
The constraint on 160 is 1.9e-9, 1.3e-8, 1.2e-7 at D 3.7, 3.6, 3.5: about 9 times per 0.1, so 1e-6 near D 3.4.

## 2026-12-31 10:14 UTC: D 3.45 predicted on 160, order 8 in 1/D, a step of 0.05, 4 threads
Forecast: SOLVED in 15 to 30 min, Delta 18.11 +- 0.02, constraint 2e-7 to 6e-7.

Scored 10:14: D 3.6 other nodes SOLVED in 1863 s (25-35 min: yes), agrees to 1.4e-14 (yes), constraint 1.5e-8 (yes).

## 2026-12-31 10:14 UTC: D 3.5 on other nodes, 160, 2 threads
Forecast: 30 to 40 min, within 1e-9 of 17.7829836249367, constraint about 1.4e-7.

Scored 10:34: D 3.45 on 160 SOLVED in 1195 s (15-30 min: yes), 18.1136190621529 (18.11 +- 0.02: yes), constraint 2.1e-7 (2e-7 to 6e-7: yes).

## 2026-12-31 10:34 UTC: D 3.4 predicted on 160 again, now through D 3.45, order 8, 4 threads
Forecast: SOLVED in 20 to 30 min, Delta 18.4553 +- 3e-4, constraint 1e-6 to 3e-6 (over the limit, so 192 follows).

Scored 10:46: D 3.5 other nodes SOLVED in 1920 s (30-40 min: yes), agrees to 2.2e-12 (within 1e-9: yes), constraint 1.5e-7 (about 1.4e-7: yes).

## 2026-12-31 10:46 UTC: start-dependence control, D 3.6 on 160 from its own predicted start (states at D 3.7 and above), 2 threads
The chain's D 3.6 on 160 started from its 128 solution, so their agreement could be the solve keeping near its start.
Forecast: SOLVED in 35 to 55 min, within 1e-9 of 17.154602918957.

Scored 10:56: the start-dependence control did not run as written: --old lost its second folder to Git Bash, the start came through D 3.8 to 4.3 (a step of 0.2) and diverged. Rerun with both folders, same forecast.

Scored 10:56: D 3.4 on 160 SOLVED in 1327 s (20-30 min: yes), 18.4552687504449 (18.4553 +- 3e-4: yes), constraint 1.6e-7 (1e-6 to 3e-6: no, lower).

## 2026-12-31 10:56 UTC: D 3.4 on 192 (2 threads) and D 3.35 on 160 (2 threads)
Forecast: D 3.4 on 192 in 40 to 70 min, within 1e-8 of the 160 value, constraint below 1e-8. D 3.35 on 160 in 25 to 45 min,
Delta 18.82 +- 0.02, constraint 3e-7 to 1e-6.

Scored 11:33: D 3.35 on 160 SOLVED in 2184 s on 2 threads (25-45 min: yes), 18.8074426810750 (18.82 +- 0.02: yes), constraint 4.1e-7 (yes).

## 2026-12-31 11:33 UTC: D 3.3 on 160, order 8 in 1/D, 2 threads
Forecast: 30 to 45 min, Delta 19.19 +- 0.03, constraint 5e-7 to 3e-6.

Scored 11:50: the start-dependence control (rerun) SOLVED in 3226 s on 2 threads (35-55 min: yes, at the edge), 17.1546029189597, 3e-12 from the chain's 17.1546029189566 (within 1e-9: yes).

## 2026-12-31 11:50 UTC: D 3.4 on other nodes, 160, 2 threads
Forecast: 30 to 40 min, within 1e-8 of 18.4552687504, constraint about 2e-7.

Scored 11:53: D 3.4 on 192 SOLVED in 3383 s on 2 threads (40-70 min: yes), 18.4552687503602, 8.5e-11 from 160 (within 1e-8: yes), constraint 5.2e-9 (below 1e-8: yes).

## 2026-12-31 11:53 UTC: D 3.35 on other nodes, 160, 2 threads
Forecast: 30 to 45 min, within 1e-8 of 18.8074426811, constraint about 4e-7.

Scored 12:22: D 3.4 other nodes SOLVED in 1827 s (30-40 min: yes), agrees to 8.4e-11 (yes), constraint 2.8e-7 (about 2e-7: yes).

## 2026-12-31 12:22 UTC: independent check rt_indep.py of D 3.4 on 192, 1 process
Forecast: about as long as D 3.8 on 160 times 1.4; segments within 1e-7, constraints within 1e-7; exit 0.

Scored 12:36: D 3.3 on 160 SOLVED in 3740 s on 2 threads (30-45 min: no, 62 min), 19.1688910596674 (19.19 +- 0.03: yes), constraint 1.7e-6 (5e-7 to 3e-6: yes).

## 2026-12-31 12:36 UTC: D 3.3 on 192 (3 threads) and D 3.25 predicted on 192 (2 threads)
Forecast: D 3.3 on 192 in 40 to 60 min, within 1e-8 of 19.16889106, constraint 3e-8 to 1e-7. D 3.25 on 192 in 80 to 130 min,
Delta 19.55 +- 0.03, constraint 1e-7 to 6e-7.

Scored 12:54: D 3.25 predicted on 192 diverged on the first stage's second step (weak step 2.4e-2, then 9e0; forecast failed). Cause taken: the start is too far for the first stage.

## 2026-12-31 12:54 UTC: D 3.25 on 160 again, one change: noise stages 1e-10, 1e-12, 1e-16, 1e-19, 3 threads
Forecast: SOLVED in 40 to 70 min, Delta 19.54 +- 0.01, constraint 3e-6 to 1e-5 (over the limit: a raise to 192 follows).

Scored 13:14: D 3.3 on 192 SOLVED in 2286 s on 3 threads (40-60 min: yes, 38 min), 19.1688910599368, 2.7e-10 from 160 (within 1e-8: yes), constraint 3.3e-8 (3e-8 to 1e-7: yes).

## 2026-12-31 13:14 UTC: D 3.3 on other nodes, 192, 2 threads
Forecast: 45 to 70 min, within 1e-8 of 19.1688910599368, constraint 3e-8 to 1e-7.

Scored 13:25: D 3.25 on 160 with a first stage of 1e-10 SOLVED in 1820 s on 3 threads (40-70 min: no, 30 min), 19.5370563131189 (19.54 +- 0.01: yes), constraint 3.1e-6 (3e-6 to 1e-5: yes). The gentler first stage was enough, so the start was the cause.

## 2026-12-31 13:25 UTC: D 3.25 on 192, 2 threads
Forecast: 45 to 70 min, within 1e-7 of 19.537056313, constraint 1e-7 to 3e-7.

Scored 13:47: rt_indep.py of D 3.4 exit 0; segments within 2.0e-10, constraints within 8.5e-10 (both within 1e-7: yes).

## 2026-12-31 13:47 UTC: D 3.2 predicted on 160 with a first stage of 1e-10, 2 threads
Forecast: SOLVED in 45 to 80 min, Delta 19.92 +- 0.02, constraint 8e-6 to 2e-5 (a raise to 192 follows).

Scored 14:08: D 3.3 other nodes on 192 SOLVED in 3208 s on 2 threads (45-70 min: yes), agrees to 8.6e-13 (yes), constraint 5.7e-8 (yes).

## 2026-12-31 14:08 UTC: D 3.25 on other nodes, 192, from its 160 state, 2 threads
Forecast: 45 to 70 min, within 1e-9 of the 192 solve's value, constraint 2e-7 to 5e-7.

Scored 14:27: D 3.25 on 192 SOLVED in 3215 s on 2 threads (45-70 min: yes), 19.5370563059145, 7.2e-9 from 160 (within 1e-7: yes), constraint 7.3e-8 (1e-7 to 3e-7: no, lower).

Note 14:37: D 3.2 on 160 with a 1e-10 first stage converges slowly (weak step shrinks 0.9 a Jacobian, 4.6e-4 after 47 min); left running.

## 2026-12-31 14:37 UTC: D 3.2 predicted on 192, first stage 1e-11, 2 threads
Forecast: SOLVED in 60 to 110 min, Delta 19.907 +- 0.001, constraint 2e-7 to 8e-7.

Scored 14:56: D 3.2 on 192 with a 1e-11 first stage failed at the first weak step (4.6e0; forecast failed). 1e-10 is needed at this step.

## 2026-12-31 14:56 UTC: D 3.225 predicted on 160, first stage 1e-10, 2 threads (a half step, closer to D 3.2)
Forecast: SOLVED in 40 to 80 min, Delta 19.72 +- 0.01, constraint 6e-6 to 1.5e-5.

Scored 15:05: D 3.25 other nodes on 192 SOLVED in 3441 s (45-70 min: yes), 6e-13 from the 192 solve (within 1e-9: yes), constraint 1.3e-7 (2e-7 to 5e-7: no, lower).

## 2026-12-31 15:05 UTC: D 3.45 on other nodes, 160, 2 threads
Forecast: 30 to 40 min, within 1e-9 of 18.1136190621529, constraint about 3e-7.

Scored 15:33: D 3.225 on 160 SOLVED in 2036 s (40-80 min: no, 34 min), 19.7222537629122 (19.72 +- 0.01: yes), constraint 1.8e-6 (6e-6 to 1.5e-5: no, lower).

Scored 15:43: D 3.45 other nodes SOLVED in 1775 s (30-40 min: yes), 1.1e-11 from 160 (within 1e-9: yes), constraint 2.9e-7 (about 3e-7: yes).

Scored 15:48: D 3.2 on 160 with a 1e-10 first stage ran out of 30 Jacobians in the 1e-16 stage (7225 s; forecast of 45-80 min failed): Delta 19.9069829773 (19.92 +- 0.02: yes), constraint 1.4e-6, weak step 4.6e-5. State kept as walk/M160/3.2_unfinished.rts.

## 2026-12-31 15:48 UTC: D 3.2 on 192 (3 threads) and on other nodes of 192 (2 threads), both from the unfinished 160 state; rt_indep.py of D 3.25 (1 thread)
Forecast: each solve in 50 to 90 min, both at 19.906983 +- 2e-6 and within 1e-8 of each other, constraint 3e-7 to 8e-7.
The independent check in 80 to 130 min, exit 0, segments and constraints within 5e-9.

Scored 16:24: D 3.2 on 192 SOLVED in 2124 s on 3 threads (50-90 min: no, 35 min), 19.9069829771016 (19.906983 +- 2e-6: yes), constraint 2.9e-7 (3e-7 to 8e-7: no, just under).

## 2026-12-31 16:24 UTC: beyond the task's D 3.2, for the largest period: D 3.175 predicted on 160 (half step), first stage 1e-10, 3 threads
Forecast: SOLVED in 35 to 70 min, Delta 20.09 +- 0.01, constraint 3e-6 to 8e-6 (a base for D 3.15, not a point).

Scored 16:44: D 3.2 other nodes on 192 SOLVED in 3362 s (50-90 min: yes), 1.5e-11 from the main 192 solve (within 1e-8: yes), constraint 6.6e-7 (3e-7 to 8e-7: yes).

Scored 16:49: D 3.175 on 160 SOLVED in 1482 s on 3 threads (35-70 min: no, 25 min), 20.0898546180844 (20.09 +- 0.01: yes), constraint 1.0e-5 (3e-6 to 8e-6: no, higher).

## 2026-12-31 16:49 UTC: D 3.15 predicted on 160, first stage 1e-10, 3 threads
Forecast: SOLVED in 20 to 45 min, Delta 20.270 +- 0.005, constraint 2e-5 to 6e-5 (a base for 224, not a point).

Scored 17:10: rt_indep.py of D 3.25 exit 0 in 80 min (80-130 min: yes); segments within 1.5e-8, constraints within 5.2e-8 (both within 5e-9: no).

## 2026-12-31 17:10 UTC: rt_indep.py of D 3.2 on 192, 1 thread
Forecast: 80 to 130 min, exit 0, segments within 5e-8, constraints within 2e-7.

## 2026-12-31 17:28 UTC: D 3.15 again on 160 with --pass=1e-3 (first run left going: its weak step shrinks 0.97 a Jacobian), 2 threads
Forecast: SOLVED in 30 to 60 min, Delta 20.2688 +- 1e-4, constraint 2e-5 to 6e-5.

Scored 18:06: the first D 3.15 run on 160 stopped after 70 min: its 1e-10 stage shrank the weak step by 0.97 a Jacobian, 2.5e-4 where 1e-4 is needed (forecast of 20-45 min failed).

Scored 18:23: rt_indep.py of D 3.2 exit 0; segments within 5.6e-8 and 1.2e-7 at the centre (5e-8: no), constraints within 4.1e-7 (2e-7: no).

Scored 18:25: D 3.15 on 160 with --pass=1e-3 SOLVED in 3380 s (30-60 min: yes), 20.2688436921352 (20.2688 +- 1e-4: yes), constraint 1.7e-5 (no, just under 2e-5).

## 2026-12-31 18:25 UTC: D 3.15 on 224 (3 threads) and on other nodes of 224 (3 threads), from the 160 state, --pass=1e-3
Forecast: each in 60 to 150 min, both at 20.268844 +- 1e-5 and within 1e-8 of each other, constraint 1e-7 to 9e-7.

Scored 19:29: D 3.15 on 224 SOLVED in 3818 s on 3 threads (60-150 min: yes, 64 min), 20.2688437846991 (20.268844 +- 1e-5: yes), constraint 1.6e-8 (1e-7 to 9e-7: no, lower).
